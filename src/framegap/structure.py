"""Reading and checking framework structures.

Reading, hashing and validation come from the shared core library
(:mod:`reticore.io`); FrameGap adds the checks that matter for band-gap
screening (ordered cell, 3D periodicity, possibly missing hydrogens).
"""

from __future__ import annotations

import warnings
from dataclasses import dataclass, field
from pathlib import Path

from ase import Atoms
from reticore.io import read_structure as _rc_read
from reticore.io import validate

STRUCTURE_SUFFIXES = (".cif", ".vasp", ".xyz", ".extxyz", ".json", ".traj", ".pdb")


def read_structure(path: str | Path, index: int = -1) -> Atoms:
    """Read a periodic structure (CIF symmetry expanded to P1) with provenance.

    Partial occupancies are rejected because band-gap screening needs an ordered cell.
    ``atoms.info`` gets ``name`` (file stem), ``source`` and ``sha256``.
    """
    p = Path(path)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        atoms = _rc_read(p, index=index, check=False)
    occ = atoms.info.get("occupancy")
    if occ and any(any(abs(v - 1.0) > 1e-3 for v in o.values()) for o in occ.values()):
        raise ValueError(f"{p.name}: partial occupancies; resolve disorder before screening")
    atoms.info.setdefault("name", p.stem)
    return atoms


def iter_structure_files(folder: str | Path) -> list[Path]:
    """All structure files in ``folder`` (non-recursive), sorted by name."""
    f = Path(folder)
    return sorted(p for p in f.iterdir() if p.suffix.lower() in STRUCTURE_SUFFIXES)


@dataclass
class StructureCheck:
    """Result of :func:`check_structure`. ``ok`` is False when screening would be unreliable."""

    name: str
    natoms: int
    formula: str
    ok: bool = True
    problems: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def check_structure(atoms: Atoms, min_distance: float = 0.6) -> StructureCheck:
    """:func:`reticore.io.validate` plus screening-specific checks.

    A structure with carbon but no hydrogen gets a warning rather than a failure:
    it is the usual sign of a CIF with H atoms stripped, but carbon nitrides and
    graphdiyne-type frameworks are legitimately H-free.
    """
    res = StructureCheck(
        name=str(atoms.info.get("name", "")), natoms=len(atoms), formula=atoms.get_chemical_formula()
    )
    if not atoms.pbc.all() or atoms.cell.rank < 3:
        res.ok = False
        res.problems.append("not a 3D periodic cell")
        return res
    rep = validate(atoms, overlap=min_distance)
    res.problems += rep.errors
    res.warnings += rep.warnings
    res.ok = not rep.errors
    syms = set(atoms.get_chemical_symbols())
    if "C" in syms and "H" not in syms:
        res.warnings.append("contains carbon but no hydrogen: hydrogens may be missing")
    return res
