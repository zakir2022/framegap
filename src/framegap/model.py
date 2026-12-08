"""Band-gap model with uncertainty.

:class:`GapModel` is a bootstrap ensemble of gradient-boosted trees on the
descriptors from :mod:`framegap.features`. The ensemble mean is the
prediction and the ensemble spread is the uncertainty, which the ranking uses
to pick HSE06 checks (optimistic or pessimistic bounds).

Typical use: train on QMOF (PBE or HSE06 gaps of ~20,000 MOFs), then fine-tune
on a COF set computed here, with the COF points up-weighted. Fine-tuning
refits on the union of both sets, so the stored training data travel with the
model.

A descriptor model is fast enough to train on a laptop CPU and to screen tens
of thousands of frameworks in minutes. A graph neural network (ALIGNN, MACE
readout) can replace it later behind the same ``fit/predict`` interface.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import joblib
import numpy as np
from scipy.stats import kendalltau, spearmanr
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import KFold

from .features import FEATURE_NAMES


def regression_metrics(y_true, y_pred) -> dict[str, float]:
    """MAE, RMSE, R^2 and rank correlations (Spearman, Kendall)."""
    y, p = np.asarray(y_true, float), np.asarray(y_pred, float)
    ok = ~(np.isnan(y) | np.isnan(p))
    y, p = y[ok], p[ok]
    nan = float("nan")
    if len(y) == 0:
        return {"n": 0, "mae": nan, "rmse": nan, "r2": nan, "spearman": nan, "kendall": nan}
    ss = ((y - y.mean()) ** 2).sum()
    many = len(y) >= 3
    return {
        "n": int(len(y)),
        "mae": float(np.abs(y - p).mean()),
        "rmse": float(np.sqrt(((y - p) ** 2).mean())),
        "r2": float(1 - ((y - p) ** 2).sum() / ss) if ss > 0 else nan,
        "spearman": float(spearmanr(y, p).statistic) if many else nan,
        "kendall": float(kendalltau(y, p).statistic) if many else nan,
    }


@dataclass
class GapModel:
    """Bootstrap ensemble of gradient-boosted regressors for band gaps (eV)."""

    n_members: int = 10
    max_iter: int = 400
    learning_rate: float = 0.05
    max_leaf_nodes: int = 31
    seed: int = 0
    target: str = "band_gap"
    feature_names: tuple[str, ...] = FEATURE_NAMES
    members: list = field(default_factory=list, repr=False)
    X_train: np.ndarray | None = field(default=None, repr=False)
    y_train: np.ndarray | None = field(default=None, repr=False)
    w_train: np.ndarray | None = field(default=None, repr=False)
    history: list[dict] = field(default_factory=list)
    calibration_scale: float = 1.0
    """Multiplies the ensemble spread so it is a calibrated standard deviation (see :meth:`calibrate`)."""

    def _member(self, k: int) -> HistGradientBoostingRegressor:
        return HistGradientBoostingRegressor(
            max_iter=self.max_iter,
            learning_rate=self.learning_rate,
            max_leaf_nodes=self.max_leaf_nodes,
            l2_regularization=1e-3,
            random_state=self.seed + k,
        )

    def fit(self, X, y, sample_weight=None, label: str = "fit") -> GapModel:
        X = np.asarray(X, float)
        y = np.asarray(y, float)
        w = np.ones(len(y)) if sample_weight is None else np.asarray(sample_weight, float)
        ok = ~np.isnan(y)
        X, y, w = X[ok], y[ok], w[ok]
        if X.shape[1] != len(self.feature_names):
            raise ValueError(f"expected {len(self.feature_names)} features, got {X.shape[1]}")
        rng = np.random.default_rng(self.seed)
        self.members = []
        for k in range(self.n_members):
            idx = rng.choice(len(y), size=len(y), replace=True, p=w / w.sum())
            self.members.append(self._member(k).fit(X[idx], y[idx]))
        self.X_train, self.y_train, self.w_train = X, y, w
        self.history.append({"step": label, "n": len(y)})
        return self

    def finetune(self, X_new, y_new, weight: float = 5.0) -> GapModel:
        """Refit on the stored training set plus new data, up-weighting the new points."""
        if self.X_train is None:
            raise RuntimeError("fit the model before fine-tuning")
        X_new, y_new = np.asarray(X_new, float), np.asarray(y_new, float)
        X = np.vstack([self.X_train, X_new])
        y = np.concatenate([self.y_train, y_new])
        w = np.concatenate([self.w_train, np.full(len(y_new), weight)])
        return self.fit(X, y, w, label=f"finetune(n_new={len(y_new)}, weight={weight})")

    def predict(self, X) -> tuple[np.ndarray, np.ndarray]:
        """Mean gap and ensemble standard deviation (both eV, gap clipped at 0)."""
        if not self.members:
            raise RuntimeError("model is not trained")
        X = np.asarray(X, float)
        preds = np.array([m.predict(X) for m in self.members])
        preds = np.clip(preds, 0.0, None)
        return preds.mean(axis=0), preds.std(axis=0) * getattr(self, "calibration_scale", 1.0)

    def calibrate(self, X, y) -> dict:
        """Fit :attr:`calibration_scale` on held-out reference gaps (e.g. new HSE06 results).

        The raw ensemble spread of bagged trees usually underestimates the error;
        the scale makes ``mean ± std`` cover about 68 % of new points. Returns the
        calibration statistics (needs reticore 0.4 or later).
        """
        from reticore.ml import calibrate

        self.calibration_scale = 1.0
        mean, std = self.predict(X)
        cal = calibrate(y, mean, std)
        self.calibration_scale = cal.scale
        self.history.append({"step": "calibrate", "n": int(len(np.asarray(y))),
                             "scale": cal.scale})
        return cal.to_dict()

    def cross_validate(self, X, y, n_splits: int = 5, groups=None) -> dict:
        """K-fold cross-validation; returns pooled metrics and per-sample predictions."""
        X, y = np.asarray(X, float), np.asarray(y, float)
        ok = ~np.isnan(y)
        X, y = X[ok], y[ok]
        pred = np.zeros_like(y)
        std = np.zeros_like(y)
        kf = KFold(n_splits=n_splits, shuffle=True, random_state=self.seed)
        for tr, te in kf.split(X):
            m = GapModel(self.n_members, self.max_iter, self.learning_rate, self.max_leaf_nodes, self.seed)
            m.fit(X[tr], y[tr])
            pred[te], std[te] = m.predict(X[te])
        res = regression_metrics(y, pred)
        err = np.abs(y - pred)
        res["uncertainty_error_spearman"] = float(spearmanr(std, err).statistic) if len(y) > 2 else float("nan")
        res["y_true"], res["y_pred"], res["y_std"] = y.tolist(), pred.tolist(), std.tolist()
        return res

    def save(self, path: str | Path) -> Path:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self, p, compress=3)
        return p

    @staticmethod
    def load(path: str | Path) -> GapModel:
        m = joblib.load(path)
        if not isinstance(m, GapModel):
            raise TypeError(f"{path} does not hold a GapModel")
        if tuple(m.feature_names) != FEATURE_NAMES:
            raise ValueError("model was trained with a different feature set; retrain it")
        return m
