"""Small, dependency-free readers for the VASP files FrameGap needs.

* ``EIGENVAL``: k-points, weights, band energies and occupations;
* ``IBZKPT``: the irreducible mesh, for zero-weight hybrid band paths;
* ``LOCPOT``: the electrostatic potential, for the vacuum level in pores;
* ``OUTCAR``: Fermi energy and the exchange settings actually used.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from ase import Atoms
from scipy.spatial import cKDTree


@dataclass
class Eigenval:
    kpts: np.ndarray  # (nk, 3) fractional
    weights: np.ndarray  # (nk,)
    eigs: np.ndarray  # (nspin, nk, nb)
    occ: np.ndarray  # (nspin, nk, nb)
    nelect: float


def read_eigenval(path: str | Path) -> Eigenval:
    lines = Path(path).read_text().splitlines()
    nspin = int(lines[0].split()[3])
    nelect, nk, nb = (float(x) for x in lines[5].split()[:3])
    nk, nb = int(nk), int(nb)
    kpts = np.zeros((nk, 3))
    w = np.zeros(nk)
    eigs = np.zeros((nspin, nk, nb))
    occ = np.zeros((nspin, nk, nb))
    pos = 6
    for k in range(nk):
        while not lines[pos].strip():
            pos += 1
        vals = [float(x) for x in lines[pos].split()]
        kpts[k], w[k] = vals[:3], vals[3]
        pos += 1
        for b in range(nb):
            v = [float(x) for x in lines[pos].split()]
            pos += 1
            if nspin == 1:
                eigs[0, k, b] = v[1]
                occ[0, k, b] = v[2] if len(v) > 2 else np.nan
            else:
                eigs[0, k, b], eigs[1, k, b] = v[1], v[2]
                if len(v) > 4:
                    occ[0, k, b], occ[1, k, b] = v[3], v[4]
                else:
                    occ[:, k, b] = np.nan
    return Eigenval(kpts, w, eigs, occ, nelect)


def read_ibzkpt(path: str | Path) -> tuple[np.ndarray, np.ndarray]:
    """Irreducible k-points (fractional) and integer weights from IBZKPT."""
    lines = Path(path).read_text().splitlines()
    n = int(lines[1].split()[0])
    if not lines[2].strip().lower().startswith("r"):
        raise ValueError("IBZKPT must be in reciprocal coordinates")
    data = np.array([[float(x) for x in ln.split()[:4]] for ln in lines[3 : 3 + n]])
    return data[:, :3], data[:, 3]


def write_zero_weight_kpoints(
    path: str | Path, mesh_kpts: np.ndarray, mesh_weights: np.ndarray, path_kpts: np.ndarray
) -> Path:
    """Explicit KPOINTS: weighted irreducible mesh followed by zero-weight path points."""
    p = Path(path)
    n = len(mesh_kpts) + len(path_kpts)
    out = ["Hybrid band structure: IBZ mesh + zero-weight path", str(n), "Reciprocal lattice"]
    out += [f"{k[0]:.10f} {k[1]:.10f} {k[2]:.10f} {w:g}" for k, w in zip(mesh_kpts, mesh_weights)]
    out += [f"{k[0]:.10f} {k[1]:.10f} {k[2]:.10f} 0" for k in path_kpts]
    p.write_text("\n".join(out) + "\n")
    return p


def read_fermi(outcar: str | Path) -> float | None:
    val = None
    for ln in Path(outcar).read_text(errors="replace").splitlines():
        if "E-fermi" in ln:
            m = re.search(r"E-fermi\s*:\s*(-?\d+\.\d+)", ln)
            if m:
                val = float(m.group(1))
    return val


def read_locpot(path: str | Path) -> tuple[Atoms, np.ndarray]:
    """Atoms and the first potential block (eV) of a LOCPOT, shape ``(nx, ny, nz)``.

    The file is parsed directly: ASE's CHGCAR reader divides by the cell
    volume, which is wrong for a potential, and its POSCAR reader stops at the
    grid line. VASP 5+ headers (with an element line) are expected.
    """
    with open(path) as fh:
        lines = fh.readlines()
    scale = float(lines[1].split()[0])
    cell = np.array([[float(x) for x in lines[k].split()[:3]] for k in (2, 3, 4)])
    cell = cell * scale if scale > 0 else cell * (abs(scale) / abs(np.linalg.det(cell))) ** (1 / 3)
    species = lines[5].split()
    counts = [int(x) for x in lines[6].split()]
    k = 7
    if lines[k].strip()[:1].lower() == "s":
        k += 1
    direct = lines[k].strip()[:1].lower() == "d"
    k += 1
    n = sum(counts)
    pos = np.array([[float(x) for x in lines[k + a].split()[:3]] for a in range(n)])
    symbols = [s for s, c in zip(species, counts) for _ in range(c)]
    atoms = Atoms(symbols, cell=cell, pbc=True)
    if direct:
        atoms.set_scaled_positions(pos)
    else:
        atoms.positions = pos * scale
    k += n
    while not lines[k].strip():
        k += 1
    nx, ny, nz = (int(x) for x in lines[k].split())
    need = nx * ny * nz
    vals: list[float] = []
    k += 1
    while len(vals) < need:
        vals.extend(float(x) for x in lines[k].split())
        k += 1
    grid = np.array(vals[:need]).reshape((nz, ny, nx)).transpose(2, 1, 0)
    return atoms, grid


@dataclass
class VacuumLevel:
    energy: float
    """Average potential in the probe sphere (eV): the vacuum reference."""
    spread: float
    """Standard deviation of the potential in the sphere (eV); small means a flat plateau."""
    pore_radius: float
    """Distance from the probe centre to the nearest nucleus (A)."""
    center: np.ndarray
    reliable: bool


def vacuum_level(
    atoms: Atoms, grid: np.ndarray, probe_radius: float = 1.5, max_spread: float = 0.05,
    min_pore_radius: float = 3.5, max_candidates: int = 200_000,
) -> VacuumLevel:
    """Vacuum level of a porous solid from the potential at its largest pore centre.

    Follows Butler, Hendon & Walsh, J. Am. Chem. Soc. 136, 2703 (2014): in a
    pore wide enough, the electrostatic potential at the centre reaches a plateau
    that serves as the vacuum reference for band edges. The point farthest from
    any nucleus is found on (a subsample of) the FFT grid, and the potential is
    averaged over a sphere of ``probe_radius`` around it. ``reliable`` is False
    when the pore is narrow or the plateau is not flat.
    """
    shape = np.array(grid.shape)
    cell = atoms.cell.array
    stride = max(1, int(np.ceil((np.prod(shape) / max_candidates) ** (1 / 3))))
    idx = np.stack(np.meshgrid(*[np.arange(0, n, stride) for n in shape], indexing="ij"), -1).reshape(-1, 3)
    frac = idx / shape
    cart = frac @ cell
    shifts = np.array([[i, j, k] for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]) @ cell
    images = (atoms.positions[None, :, :] + shifts[:, None, :]).reshape(-1, 3)
    tree = cKDTree(images)
    dist, _ = tree.query(cart)
    best = int(np.argmax(dist))
    center_frac = frac[best]
    # all grid points within probe_radius of the centre (minimum image)
    full = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1).reshape(-1, 3) / shape
    d = full - center_frac
    d -= np.round(d)
    r = np.linalg.norm(d @ cell, axis=1)
    sel = r <= probe_radius
    vals = grid.reshape(-1)[sel] if sel.any() else grid.reshape(-1)[[np.argmin(r)]]
    spread = float(vals.std())
    pore = float(dist[best])
    return VacuumLevel(
        energy=float(vals.mean()), spread=spread, pore_radius=pore, center=center_frac @ cell,
        reliable=bool(pore >= min_pore_radius and spread <= max_spread),
    )
