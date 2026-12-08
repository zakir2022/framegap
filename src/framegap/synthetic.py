"""Synthetic VASP outputs with known answers, for tests and laptop tutorials.

:func:`write_synthetic_job` fills a job folder written by
:func:`framegap.bundle.write_job` with fake ``EIGENVAL``, ``LOCPOT`` and
``OUTCAR`` files from a parabolic two-band model, so that ``framegap parse``
can be exercised without a cluster. The numbers are a model, not a
calculation: never mix them with real results.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from ase import Atoms
from ase.io import read, write

from .bands import HBAR2_OVER_2ME, cartesian


def model_bands(kfrac, cell, gap=2.0, vbm=-1.0, m_h=1.2, m_e=0.5, nb_v=4, nb_c=4, spacing=0.8):
    """Parabolic bands about Gamma: (nk, nb) energies and occupations (2 per filled band)."""
    k2 = (cartesian(kfrac, cell) ** 2).sum(axis=1)
    ev = [vbm - n * spacing - HBAR2_OVER_2ME * k2 / m_h for n in range(nb_v)][::-1]
    ec = [vbm + gap + n * spacing + HBAR2_OVER_2ME * k2 / m_e for n in range(nb_c)]
    E = np.array(ev + ec).T
    occ = np.zeros_like(E)
    occ[:, :nb_v] = 2.0
    return E, occ


def write_eigenval(path, kfrac, weights, E, occ, nelect):
    nk, nb = E.shape
    out = ["    1    1    1    1", "  0.1E+02  0.1E-08  0.1E-08  0.1E-08  0.5E-15", "  1.0E-004",
           "  CAR", " synthetic", f"  {int(nelect)}  {nk}  {nb}"]
    for k in range(nk):
        out += ["", f"  {kfrac[k][0]: .7E}  {kfrac[k][1]: .7E}  {kfrac[k][2]: .7E}  {weights[k]: .7E}"]
        out += [f"  {b + 1:4d}  {E[k, b]: .6f}  {occ[k, b]: .6f}" for b in range(nb)]
    Path(path).write_text("\n".join(out) + "\n")


def write_locpot(path, atoms: Atoms, shape=(24, 24, 24), plateau=3.0, depth=15.0, width=1.0):
    """Potential = plateau minus Gaussians on every atom (minimum image)."""
    nx, ny, nz = shape
    g = np.stack(np.meshgrid(np.arange(nx) / nx, np.arange(ny) / ny, np.arange(nz) / nz, indexing="ij"), -1)
    V = np.full(shape, plateau)
    sp = atoms.get_scaled_positions()
    for s in sp:
        d = g - s
        d -= np.round(d)
        r = np.linalg.norm(d @ atoms.cell.array, axis=-1)
        V -= depth * np.exp(-((r / width) ** 2))
    write(path, atoms, format="vasp", direct=True)
    flat = V.transpose(2, 1, 0).reshape(-1)
    lines = [Path(path).read_text().rstrip("\n"), "", f"{nx} {ny} {nz}"]
    lines += [" ".join(f"{v:.6E}" for v in flat[i : i + 5]) for i in range(0, len(flat), 5)]
    Path(path).write_text("\n".join(lines) + "\n")


def write_synthetic_job(job: str | Path, gap=2.3, vbm=-1.0, m_h=1.2, m_e=0.5, plateau=4.9) -> dict:
    """Fill ``01_pbe``, ``02_hse`` and ``03_pbe_bands`` with model outputs; returns the true values."""
    job = Path(job)
    atoms = read(job / "structure.cif")
    finished = " General timing and accounting informations for this job:\n"
    # PBE: Gamma-only mesh, gap shrunk by 30 % as PBE would
    pbe = job / "01_pbe"
    k0 = np.zeros((1, 3))
    E, occ = model_bands(k0, atoms.cell.array, gap * 0.7, vbm, m_h, m_e)
    write_eigenval(pbe / "EIGENVAL", k0, [1.0], E, occ, 8)
    (pbe / "OUTCAR").write_text(f" E-fermi :  {vbm + 0.1:.4f}\n{finished}")
    (pbe / "IBZKPT").write_text("Automatically generated mesh\n1\nReciprocal lattice\n0 0 0 1\n")
    # hybrid: Gamma (weight 1), plus the zero-weight path when the bundle asked for it
    hse = job / "02_hse"
    meta = json.loads((job / "meta.json").read_text())
    path = np.loadtxt(job / "KPOINTS.path", ndmin=2) if (job / "KPOINTS.path").exists() else np.zeros((0, 3))
    hpath = path if meta.get("hse_band_path") else np.zeros((0, 3))
    kf = np.vstack([k0, hpath])
    w = np.concatenate([[1.0], np.zeros(len(hpath))])
    E, occ = model_bands(kf, atoms.cell.array, gap, vbm, m_h, m_e)
    write_eigenval(hse / "EIGENVAL", kf, w, E, occ, 8)
    write(hse / "POSCAR", atoms, format="vasp", direct=True)
    write_locpot(hse / "LOCPOT", atoms, plateau=plateau)
    (hse / "OUTCAR").write_text(f" E-fermi :  {vbm + 0.1:.4f}\n{finished}")
    if (job / "03_pbe_bands").exists() and len(path):
        E, occ = model_bands(path, atoms.cell.array, gap * 0.7, vbm, m_h, m_e)
        write_eigenval(job / "03_pbe_bands" / "EIGENVAL", path, np.ones(len(path)), E, occ, 8)
        (job / "03_pbe_bands" / "OUTCAR").write_text(finished)
    truth = {"gap": gap, "vbm": vbm, "cbm": vbm + gap, "m_h": m_h, "m_e": m_e, "vacuum": plateau,
             "vbm_vs_vacuum": vbm - plateau, "cbm_vs_vacuum": vbm + gap - plateau}
    (job / "SYNTHETIC_DATA_NOT_A_CALCULATION.json").write_text(json.dumps(truth, indent=1))
    return truth
