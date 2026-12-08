import numpy as np
import pytest
from ase import Atoms

from framegap.bands import band_edges, effective_masses
from framegap.bundle import band_path
from framegap.synthetic import model_bands, write_eigenval, write_locpot
from framegap.vasp import read_eigenval, read_ibzkpt, read_locpot, vacuum_level, write_zero_weight_kpoints


@pytest.fixture
def cubic():
    return Atoms("C2", positions=[[0, 0, 0], [1.4, 0, 0]], cell=[12, 12, 12], pbc=True)


def test_edges_and_masses_from_parabolic_model(cubic):
    k, segs = band_path(cubic)
    E, occ = model_bands(k, cubic.cell.array, gap=1.7, vbm=-0.5, m_h=0.9, m_e=0.3)
    e = band_edges(E, occ)
    assert e.gap == pytest.approx(1.7)
    assert e.direct
    m = effective_masses(k, cubic.cell.array, E, e, segs)
    assert m["hole"].lightest == pytest.approx(0.9, rel=1e-3)
    assert m["electron"].harmonic_mean == pytest.approx(0.3, rel=1e-3)
    assert len(m["electron"].directions) >= 3


def test_metal_has_zero_gap():
    E = np.array([[-1.0, 0.0, 1.0]])
    occ = np.array([[2.0, 1.0, 0.0]])
    assert band_edges(E, occ).gap == 0.0


def test_eigenval_roundtrip(tmp_path, cubic):
    k, _ = band_path(cubic)
    E, occ = model_bands(k, cubic.cell.array)
    w = np.zeros(len(k))
    w[0] = 1
    write_eigenval(tmp_path / "EIGENVAL", k, w, E, occ, 8)
    ev = read_eigenval(tmp_path / "EIGENVAL")
    assert ev.eigs.shape == (1, len(k), E.shape[1])
    assert np.allclose(ev.eigs[0], E, atol=1e-5)
    assert np.allclose(ev.kpts, k, atol=1e-6)
    assert ev.weights[0] == 1 and ev.weights[1:].sum() == 0


def test_zero_weight_kpoints(tmp_path):
    (tmp_path / "IBZKPT").write_text("Automatic\n2\nReciprocal lattice\n0 0 0 1\n0.5 0 0 1\n")
    kp, w = read_ibzkpt(tmp_path / "IBZKPT")
    p = write_zero_weight_kpoints(tmp_path / "KPOINTS", kp, w, np.array([[0.25, 0, 0]]))
    lines = p.read_text().splitlines()
    assert lines[1] == "3" and lines[-1].split()[-1] == "0"


def test_locpot_and_vacuum_level(tmp_path, cubic):
    write_locpot(tmp_path / "LOCPOT", cubic, shape=(20, 20, 20), plateau=2.5)
    atoms, grid = read_locpot(tmp_path / "LOCPOT")
    assert grid.shape == (20, 20, 20)
    assert len(atoms) == 2 and np.allclose(atoms.cell.lengths(), 12)
    vac = vacuum_level(atoms, grid)
    assert vac.energy == pytest.approx(2.5, abs=1e-3)
    assert vac.reliable and vac.pore_radius > 4


def test_vacuum_level_flags_narrow_pores(tmp_path):
    dense = Atoms("C8", scaled_positions=np.random.default_rng(0).random((8, 3)), cell=[5, 5, 5], pbc=True)
    write_locpot(tmp_path / "LOCPOT", dense, shape=(12, 12, 12))
    atoms, grid = read_locpot(tmp_path / "LOCPOT")
    assert not vacuum_level(atoms, grid).reliable
