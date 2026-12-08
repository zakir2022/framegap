"""Small synthetic frameworks with known conduction topology."""

from __future__ import annotations

import numpy as np
import pytest
from ase import Atoms
from ase.build import bulk, molecule


def graphene(c: float = 20.0) -> Atoms:
    a = 2.46
    cell = [[a, 0, 0], [-a / 2, a * np.sqrt(3) / 2, 0], [0, 0, c]]
    return Atoms("C2", scaled_positions=[[0, 0, 0.5], [1 / 3, 2 / 3, 0.5]], cell=cell, pbc=True)


def graphite_ab() -> Atoms:
    a, c = 2.46, 6.70
    cell = [[a, 0, 0], [-a / 2, a * np.sqrt(3) / 2, 0], [0, 0, c]]
    frac = [[0, 0, 0.25], [1 / 3, 2 / 3, 0.25], [0, 0, 0.75], [2 / 3, 1 / 3, 0.75]]
    return Atoms("C4", scaled_positions=frac, cell=cell, pbc=True)


def benzene_crystal(spacing: float) -> Atoms:
    """Flat benzene molecules (in the xy plane) stacked along z every ``spacing`` A."""
    m = molecule("C6H6")
    m.positions -= m.positions.mean(axis=0)
    m.cell = [12.0, 12.0, spacing]
    m.pbc = True
    m.positions += [6.0, 6.0, spacing / 2]
    return m


def polyene_chain() -> Atoms:
    """trans-polyacetylene (CH)x along x in a large box."""
    a = 2.46
    pos = [[0.0, 0.0, 0.0], [1.23, 0.70, 0.0], [0.0, -1.09, 0.0], [1.23, 1.79, 0.0]]
    at = Atoms("C2H2", positions=pos, cell=[a, 15, 15], pbc=True)
    at.positions += [0, 7, 7.5]
    return at


def zn_oxo_chain() -> Atoms:
    """Zn-O-Zn rod along x with two capping waters per Zn, far apart in y and z."""
    at = Atoms(
        "ZnOOH2OH2",
        positions=[
            [0, 0, 0], [2.0, 0, 0],
            [0, 2.0, 0], [0.75, 2.6, 0], [-0.75, 2.6, 0],
            [0, -2.0, 0], [0.75, -2.6, 0], [-0.75, -2.6, 0],
        ],
        cell=[4.0, 14, 14],
        pbc=True,
    )
    at.positions += [0, 7, 7]
    return at


def ni_dpi_sheet() -> Atoms:
    """Square 2D sheet: Ni(N)4 nodes linked by N=C-C=N arms along x and y."""
    L = 1.9 + 1.3 + 1.4 + 1.3 + 1.9  # Ni-N, N=C, C-C, C=N, N-Ni
    syms, pos = ["Ni"], [[0, 0, 0]]
    for axis in (0, 1):
        for x, s in ((1.9, "N"), (3.2, "C"), (4.6, "C"), (5.9, "N")):
            p = [0.0, 0.0, 0.0]
            p[axis] = x
            syms.append(s)
            pos.append(p)
    # one H on each carbon, in plane, perpendicular to the arm
    for axis, other in ((0, 1), (1, 0)):
        for x in (3.2, 4.6):
            p = [0.0, 0.0, 0.0]
            p[axis] = x
            p[other] = 1.08
            syms.append("H")
            pos.append(p)
    at = Atoms(syms, positions=pos, cell=[L, L, 16.0], pbc=True)
    at.positions += [0, 0, 8.0]
    return at


@pytest.fixture
def structures():
    return {
        "graphene": graphene(),
        "graphite": graphite_ab(),
        "benzene_far": benzene_crystal(6.5),
        "benzene_stack": benzene_crystal(3.5),
        "polyene": polyene_chain(),
        "diamond": bulk("C", "diamond", a=3.567),
        "zn_chain": zn_oxo_chain(),
        "ni_sheet": ni_dpi_sheet(),
    }
