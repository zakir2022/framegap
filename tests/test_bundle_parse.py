import json
import os
import shutil
import stat
import subprocess

import pytest
from ase import Atoms

from framegap.bundle import ClusterConfig, write_bundle
from framegap.parse import collect, compare, parse_job
from framegap.synthetic import write_synthetic_job


@pytest.fixture
def demo():
    return Atoms("C2", positions=[[0, 0, 0], [1.4, 0, 0]], cell=[14, 14, 14], pbc=True)


def _incar(path):
    out = {}
    for ln in path.read_text().splitlines():
        if "=" in ln and not ln.startswith("#"):
            k, v = ln.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def test_bundle_layout(tmp_path, structures, demo):
    out = write_bundle(
        [("demo", demo, {"ml_gap": 1.0}), ("ni_sheet", structures["ni_sheet"], {})],
        tmp_path / "b", functional="hse06*", relax=True,
        cluster=ClusterConfig(partition="normal", account="abc", walltime="12:00:00"),
    )
    man = json.loads((out / "manifest.json").read_text())
    assert [j["name"] for j in man["jobs"]] == ["demo", "ni_sheet"]
    assert man["jobs"][0]["ml_gap"] == 1.0
    hse = _incar(out / "demo" / "02_hse" / "INCAR")
    assert hse["LHFCALC"] == ".TRUE." and float(hse["AEXX"]) == 0.10 and hse["LVHAR"] == ".TRUE."
    assert hse["HFRCUT"] == "-1" and hse["ISPIN"] == "1"
    ni = _incar(out / "ni_sheet" / "02_hse" / "INCAR")
    assert ni["ISPIN"] == "2" and "MAGMOM" in ni
    assert (out / "ni_sheet" / "POTCAR.spec").read_text().split() == ["Ni", "N", "C", "H"]
    run = (out / "demo" / "run.sh").read_text()
    assert "#SBATCH --partition=normal" in run and "#SBATCH --account=abc" in run
    assert "00_relax" in run
    assert (out / "submit_all.sh").stat().st_mode & stat.S_IXUSR


@pytest.mark.skipif(shutil.which("bash") is None or shutil.which("awk") is None, reason="needs bash and awk")
def test_run_script_with_fake_vasp(tmp_path, demo):
    """Run run.sh end to end with a fake VASP that only writes what the script needs."""
    out = write_bundle([("demo", demo, {})], tmp_path / "b")
    pp = tmp_path / "pp" / "potpaw_PBE" / "C"
    pp.mkdir(parents=True)
    (pp / "POTCAR").write_text("fake C POTCAR\n")
    fake = tmp_path / "fakevasp"
    fake.write_text(
        "#!/bin/bash\n"
        "printf 'Automatic\\n2\\nReciprocal lattice\\n0 0 0 1\\n0.5 0 0 7\\n' > IBZKPT\n"
        "echo WAVE > WAVECAR\n"
        "echo CHG > CHGCAR\n"
        "echo ' General timing and accounting informations for this job:' > OUTCAR\n"
    )
    fake.chmod(0o755)
    env = {**os.environ, "VASP_PP_PATH": str(tmp_path / "pp"), "VASP_CMD": str(fake)}
    subprocess.run(["bash", str(out / "demo" / "run.sh")], check=True, env=env, capture_output=True)
    k = (out / "demo" / "02_hse" / "KPOINTS").read_text().splitlines()
    npath = len((out / "demo" / "KPOINTS.path").read_text().split("\n")) - 1
    assert int(k[1]) == 2 + npath
    assert k[3].split() == ["0", "0", "0", "1"] and k[4].split()[-1] == "7"
    assert all(ln.split()[-1] == "0" for ln in k[5:])
    assert (out / "demo" / "01_pbe" / "POTCAR").read_text() == "fake C POTCAR\n"
    assert (out / "demo" / "FINISHED").exists()
    assert not (out / "demo" / "01_pbe" / "WAVECAR").exists()
    assert not (out / "demo" / "01_pbe" / "CHGCAR").exists()
    assert (out / "demo" / "03_pbe_bands" / "POTCAR").exists()


def test_parse_synthetic_job(tmp_path, demo):
    out = write_bundle([("demo", demo, {"ml_gap": 2.0})], tmp_path / "b")
    truth = write_synthetic_job(out / "demo", gap=2.3, m_h=1.1, m_e=0.4, plateau=4.9)
    r = parse_job(out / "demo")
    assert r["status"] == "done"
    assert r["hse_gap"] == pytest.approx(truth["gap"])
    assert r["pbe_gap"] == pytest.approx(0.7 * truth["gap"])
    assert r["vbm_vs_vacuum"] == pytest.approx(truth["vbm_vs_vacuum"], abs=1e-3)
    assert r["hole_mass"] == pytest.approx(1.1, rel=1e-3)
    assert r["electron_mass_avg"] == pytest.approx(0.4, rel=1e-3)
    assert r["align_water_splitting"] > 0
    rows = collect(out, tmp_path / "hse.csv")
    assert rows[0]["ml_gap"] == 2.0
    cmp = compare([{"name": "demo", "ml_gap": 2.0}], rows)
    assert cmp["n"] == 1 and cmp["mae"] == pytest.approx(0.3, abs=1e-6)


def test_parse_missing_outputs(tmp_path, demo):
    out = write_bundle([("demo", demo, {})], tmp_path / "b")
    assert parse_job(out / "demo")["status"] == "missing"


def test_large_cell_uses_pbe_bands_for_masses(tmp_path, demo):
    out = write_bundle([("demo", demo, {})], tmp_path / "b", hse_bands=False)
    meta = json.loads((out / "demo" / "meta.json").read_text())
    assert meta["hse_band_path"] is False and "03_pbe_bands" in meta["steps"]
    assert "zero-weight" not in (out / "demo" / "run.sh").read_text()
    write_synthetic_job(out / "demo", gap=2.0, m_h=1.5, m_e=0.7)
    r = parse_job(out / "demo")
    assert r["mass_source"] == "pbe"
    assert r["hole_mass"] == pytest.approx(1.5, rel=1e-3) and r["electron_mass"] == pytest.approx(0.7, rel=1e-3)
    assert r["hse_gap"] == pytest.approx(2.0)


def test_cost_estimate_scales(structures, demo, tmp_path):
    from framegap.bundle import estimate_core_hours

    small = estimate_core_hours(demo, 1)
    assert estimate_core_hours(demo, 1, 40) == pytest.approx(41 * small)
    big = structures["graphite"].repeat((6, 6, 2))
    assert estimate_core_hours(big, 1) > estimate_core_hours(structures["graphite"], 1)


def test_primitive_reduces_doubled_cell(tmp_path, structures):
    pytest.importorskip("spglib")
    from framegap.bundle import primitive_cell

    g = structures["graphite"]
    big = g.repeat((1, 1, 2))
    assert len(primitive_cell(big)) == len(g)
    out = write_bundle([("g2", big, {})], tmp_path / "b", primitive=True)
    meta = json.loads((out / "g2" / "meta.json").read_text())
    assert meta["natoms"] == 4 and meta["natoms_input"] == 8


def test_read_csv_gzip(tmp_path):
    import gzip

    from framegap.parse import read_csv

    p = tmp_path / "t.csv.gz"
    with gzip.open(p, "wt", newline="") as fh:
        fh.write("name,x\na,1\n")
    assert read_csv(p) == [{"name": "a", "x": "1"}]
