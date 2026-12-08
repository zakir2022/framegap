"""QuantumATK bundle (through reticore) and its parser."""

import json
from pathlib import Path

import pytest

pytest.importorskip("reticore.calc", reason="needs reticore>=0.3")

ROOT = Path(__file__).resolve().parents[1] / "reproducibility"
pytestmark = pytest.mark.skipif(not (ROOT / "hse_validation").exists(),
                                reason="needs the repository's reproducibility/ folder (not in the sdist)")


def test_atk_bundle_from_vasp(tmp_path):
    from framegap.atk import atk_bundle_from_vasp

    out = atk_bundle_from_vasp(ROOT / "hse_validation", tmp_path / "atk")
    m = json.loads((out / "manifest.json").read_text())
    assert len(m["jobs"]) == 12
    tiers = {j["name"]: j["tier"] for j in m["jobs"]}
    assert tiers["12000N2"] == 1 and tiers["12060N2"] == 2
    hse = (out / "12000N2" / "atk_hse" / "atk.py").read_text()
    assert "'functional': 'HSE06'" in hse and "'band_gap': True" in hse
    assert (out / "smoke" / "smoke_lcao_hse" / "atk.py").exists()


@pytest.mark.skipif(not (ROOT / "atk_validation").exists(), reason="no committed ATK bundle")
def test_committed_atk_bundle_is_reproducible(tmp_path):
    from framegap.atk import atk_bundle_from_vasp

    out = atk_bundle_from_vasp(ROOT / "hse_validation", tmp_path / "atk")
    com = sorted(p.relative_to(ROOT / "atk_validation")
                 for p in (ROOT / "atk_validation").rglob("*")
                 if p.name in ("atk.py", "run.sh") and "smoke" not in p.parts)
    assert com
    for rel in com:
        assert (out / rel).read_text() == (ROOT / "atk_validation" / rel).read_text(), rel


def test_parse_atk_job(tmp_path):
    from framegap.parse import parse_job

    d = tmp_path / "job"
    for step, gap in (("atk_pbe", 0.9), ("atk_hse", 1.6)):
        (d / step).mkdir(parents=True)
        (d / step / "atk_result.json").write_text(json.dumps(
            {"converged": True, "energy_ev": -1.0, "band_gap_ev": gap, "vbm_ev": -0.7,
             "cbm_ev": 0.9}))
    r = parse_job(d)
    assert r["status"] == "done" and r["hse_gap"] == 1.6 and r["pbe_gap"] == 0.9
    assert r["engine"] == "atk-lcao"
