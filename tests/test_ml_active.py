import numpy as np
import pytest

pytest.importorskip("reticore.ml", reason="needs reticore>=0.4")

from framegap.embeddings import embedding, train_embedding_model  # noqa: E402
from framegap.features import FEATURE_NAMES  # noqa: E402
from framegap.model import GapModel  # noqa: E402
from framegap.rank import rank, select_for_hse  # noqa: E402


def _toy(n=300, seed=1):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, len(FEATURE_NAMES)))
    y = np.clip(2.0 + 0.8 * X[:, 0] - 0.5 * X[:, 1] + 0.3 * rng.normal(size=n), 0, None)
    return X, y


def test_calibrate_scales_spread_and_survives_save(tmp_path):
    X, y = _toy(400)
    m = GapModel(n_members=4, max_iter=100).fit(X[:250], y[:250])
    raw = m.predict(X[250:])[1]
    res = m.calibrate(X[250:], y[250:])
    assert res["scale"] > 0 and m.calibration_scale == pytest.approx(res["scale"])
    assert np.allclose(m.predict(X[250:])[1], raw * res["scale"])
    m2 = GapModel.load(m.save(tmp_path / "m.joblib"))
    assert m2.calibration_scale == pytest.approx(res["scale"])
    assert m.history[-1]["step"] == "calibrate"


def _rows(n=40, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        r = {k: float(v) for k, v in zip(FEATURE_NAMES, rng.normal(size=len(FEATURE_NAMES)),
                                         strict=True)}
        r |= {"name": f"s{i:02d}", "ml_gap": float(rng.uniform(0, 3)),
              "ml_gap_std": float(0.05 + 0.01 * i), "through_bond_dim": 2, "overall_dim": 2}
        rows.append(r)
    return rank(rows)


def test_select_for_hse_default_unchanged_and_explore():
    rows = _rows()
    plain = select_for_hse(rows, 10)
    assert len(plain) == 10 and all(r["selected_for"] != "model" for r in plain)
    mixed = select_for_hse(_rows(), 10, explore_fraction=0.3)
    explore = [r for r in mixed if r["selected_for"] == "model"]
    assert len(mixed) == 10 and len(explore) == 3
    assert len({r["name"] for r in mixed}) == 10
    # exploration favours uncertain structures (std grows with the index here)
    assert np.mean([int(r["name"][1:]) for r in explore]) > 20


class _FakeMace:
    def get_descriptors(self, atoms, invariants_only=True):
        return np.column_stack([atoms.numbers, atoms.positions[:, 0]])


def test_embedding_and_model():
    from ase.build import bulk

    e = embedding(bulk("Cu").repeat(2), _FakeMace())
    assert e.shape == (4,) and e[0] == 29 and e[2] == 0  # mean and std of Z
    X, y = _toy(120)
    emb = np.random.default_rng(0).normal(size=(120, 4))
    m = train_embedding_model(X, emb, y, n_members=3, max_iter=50)
    mean, std = m.predict(np.hstack([X, emb])[:5])
    assert mean.shape == (5,) and (mean >= 0).all() and (std >= 0).all()
    assert len(m.feature_names) == len(FEATURE_NAMES) + 4


def test_cli_calibrate(tmp_path, capsys):
    import json

    from framegap.cli import main
    from framegap.parse import write_csv

    X, y = _toy(200)
    model = GapModel(n_members=3, max_iter=50).fit(X[:150], y[:150]).save(tmp_path / "m.joblib")
    screen = [dict(zip(FEATURE_NAMES, map(float, x), strict=True)) | {"name": f"s{i}"}
              for i, x in enumerate(X[150:])]
    hse = [{"name": f"s{i}", "hse_gap": float(v)} for i, v in enumerate(y[150:])]
    write_csv(screen, tmp_path / "screen.csv")
    write_csv(hse, tmp_path / "hse.csv")
    assert main(["calibrate", str(model), str(tmp_path / "screen.csv"), str(tmp_path / "hse.csv"),
                 "-o", str(tmp_path / "cal.joblib")]) == 0
    res = json.loads(capsys.readouterr().out)
    assert GapModel.load(tmp_path / "cal.joblib").calibration_scale == pytest.approx(res["scale"])
