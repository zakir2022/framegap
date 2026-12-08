"""Tabulated element properties used by the featurizer.

The table in ``data/elements.json`` was generated once from the *mendeleev*
package (see ``scripts/make_elements_table.py``), so FrameGap needs no
database at run time. Energies are in eV, radii in Angstrom and dipole
polarizabilities in bohr^3.
"""

from __future__ import annotations

import json
from functools import lru_cache
from importlib import resources

from reticore.elements import is_metal as _rc_is_metal

#: Element properties averaged over a structure by :mod:`framegap.features`.
NUMERIC_PROPERTIES = (
    "Z",
    "period",
    "group",
    "en_pauling",
    "ie1",
    "electron_affinity",
    "covalent_radius",
    "vdw_radius",
    "polarizability",
    "mendeleev_number",
    "atomic_weight",
    "n_valence",
)

TRANSITION_METALS = frozenset(
    "Sc Ti V Cr Mn Fe Co Ni Cu Zn Y Zr Nb Mo Tc Ru Rh Pd Ag Cd La Hf Ta W Re Os Ir Pt Au Hg".split()
)
LANTHANIDES = frozenset(["Ce", "Pr", "Nd", "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb", "Lu"])
NONMETALS = frozenset(
    "H He B C N O F Ne Si P S Cl Ar Ge As Se Br Kr Sb Te I Xe".split()
)
#: Ligand donor atoms that can bridge metals in a metal chain.
DONORS = frozenset(["N", "O", "S", "Se", "P", "F", "Cl", "Br", "I"])


@lru_cache(maxsize=1)
def table() -> dict[str, dict]:
    """Return ``{symbol: {property: value}}`` for H to Rn."""
    with resources.files("framegap.data").joinpath("elements.json").open() as fh:
        return json.load(fh)["elements"]


def prop(symbol: str, name: str) -> float | None:
    """One property of one element (``None`` when not tabulated)."""
    try:
        v = table()[symbol][name]
    except KeyError as exc:
        raise KeyError(f"no element data for {symbol!r}") from exc
    return None if v is None else float(v)


def is_metal(symbol: str) -> bool:
    """Metal test shared with the other tools (``reticore.elements``)."""
    return _rc_is_metal(symbol)


def d_electrons(symbol: str, oxidation_state: int = 2) -> int | None:
    """Formal d-electron count of a transition metal ion (``None`` otherwise)."""
    if symbol not in TRANSITION_METALS:
        return None
    g = int(prop(symbol, "group") or 0)
    return max(0, min(10, g - oxidation_state))
