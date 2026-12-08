import math

import numpy as np
import pytest

from framegap.features import FEATURE_NAMES, feature_matrix, featurize
from framegap.model import GapModel, regression_metrics


def test_featurize_is_complete_and_finite(structures):
    for at in structures.values():
        f = featurize(at)
        assert tuple(f) == FEATURE_NAMES
        vals = np.array(list(f.values()), float)
        # electron affinity is undefined for some elements (e.g. N, Zn) -> NaN allowed there only
        bad = [k for k, v in f.items() if not math.isfinite(v) and not k.startswith("electron_affinity")]
        assert not bad, bad
        assert vals.size == len(FEATURE_NAMES)


def test_featurize_distinguishes_conjugation(structures):
    g = featurize(structures["graphene"])
    d = featurize(structures["diamond"])
    assert g["conjugated_fraction"] == 1.0 and d["conjugated_fraction"] == 0.0
    assert g["through_bond_dim"] == 2 and d["through_bond_dim"] == 0
    assert d["frac_sp3_carbon"] == 1.0


def _toy(n=300, seed=1):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, len(FEATURE_NAMES)))
    y = np.clip(2.0 + 0.8 * X[:, 0] - 0.5 * X[:, 1] + 0.1 * rng.normal(size=n), 0, None)
    return X, y


def test_model_fit_predict_uncertainty(tmp_path):
    X, y = _toy()
    m = GapModel(n_members=4, max_iter=150).fit(X[:250], y[:250])
    mu, sd = m.predict(X[250:])
    assert mu.shape == sd.shape == (50,)
    assert (mu >= 0).all() and (sd >= 0).all() and sd.mean() > 0
    assert regression_metrics(y[250:], mu)["mae"] < 0.35
    p = m.save(tmp_path / "m.joblib")
    m2 = GapModel.load(p)
    assert np.allclose(m2.predict(X[250:])[0], mu)


def test_finetune_moves_towards_new_data():
    X, y = _toy()
    m = GapModel(n_members=3, max_iter=100).fit(X, y)
    Xn = X[:40]
    yn = y[:40] + 1.5  # a shifted "COF" set
    before = m.predict(Xn)[0]
    m.finetune(Xn, yn, weight=10.0)
    after = m.predict(Xn)[0]
    assert np.abs(after - yn).mean() < np.abs(before - yn).mean()
    assert m.history[-1]["step"].startswith("finetune")


def test_cross_validate_reports_rank_metrics():
    X, y = _toy(150)
    res = GapModel(n_members=2, max_iter=80).cross_validate(X, y, n_splits=3)
    for k in ("mae", "rmse", "r2", "spearman", "kendall", "uncertainty_error_spearman"):
        assert k in res
    assert res["spearman"] > 0.7


def test_wrong_feature_count_raises():
    with pytest.raises(ValueError):
        GapModel(n_members=1).fit(np.zeros((5, 3)), np.ones(5))


def test_feature_matrix_order(structures):
    rows = [featurize(structures["graphene"]), featurize(structures["diamond"])]
    X = feature_matrix(rows)
    assert X.shape == (2, len(FEATURE_NAMES))
