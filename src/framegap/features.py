"""Structure descriptors for the band-gap model.

The descriptor vector has three parts:

* composition statistics (mean, std, min, max) of tabulated element
  properties, weighted by atom fraction, as in Magpie-style models;
* chemistry counts that matter for framework band gaps: metal and
  transition-metal fractions, formal d-electron counts, heteroatom fractions,
  and the electronegativity difference across metal-ligand bonds;
* structure and conduction features from :mod:`framegap.pathway`: density,
  packing fraction, coordination, conjugated fraction, size of the largest
  conjugated unit, and the dimensionality of each conduction network.

The fixed column order is :data:`FEATURE_NAMES`, so models trained on one
dataset can be applied to another.
"""

from __future__ import annotations

import math

import numpy as np
from ase import Atoms

from .elements import NUMERIC_PROPERTIES, TRANSITION_METALS, d_electrons, is_metal, prop
from .graph import BondGraph, build_graph
from .pathway import PathwayResult, classify_pathway

_STATS = ("mean", "std", "min", "max")
_COMPOSITION = [f"{p}_{s}" for p in NUMERIC_PROPERTIES for s in _STATS]
_CHEMISTRY = [
    "frac_metal",
    "frac_tm",
    "frac_H",
    "frac_B",
    "frac_C",
    "frac_N",
    "frac_O",
    "frac_S",
    "frac_halogen",
    "n_metal_species",
    "d_electrons_mean",
    "d_electrons_open_shell",
    "metal_ligand_en_diff_mean",
    "metal_ligand_en_diff_max",
]
_STRUCTURE = [
    "density",
    "volume_per_atom",
    "packing_fraction",
    "log_natoms",
    "mean_coordination",
    "metal_coordination_mean",
    "frac_sp3_carbon",
    "conjugated_fraction",
    "log_largest_conjugated_unit",
    "through_bond_dim",
    "stacking_dim",
    "metal_chain_dim",
    "overall_dim",
    "dpi_metal_fraction",
    "stacking_contacts_per_atom",
]
FEATURE_NAMES: tuple[str, ...] = tuple(_COMPOSITION + _CHEMISTRY + _STRUCTURE)

HALOGENS = frozenset(["F", "Cl", "Br", "I"])


def _weighted_stats(values: np.ndarray, weights: np.ndarray) -> list[float]:
    ok = ~np.isnan(values)
    if not ok.any():
        return [math.nan] * 4
    v, w = values[ok], weights[ok] / weights[ok].sum()
    mean = float(v @ w)
    std = float(np.sqrt(((v - mean) ** 2) @ w))
    return [mean, std, float(v.min()), float(v.max())]


def composition_features(atoms: Atoms) -> dict[str, float]:
    syms, counts = np.unique(atoms.get_chemical_symbols(), return_counts=True)
    w = counts / counts.sum()
    out = {}
    for p in NUMERIC_PROPERTIES:
        vals = np.array([np.nan if prop(s, p) is None else prop(s, p) for s in syms])
        for s, v in zip(_STATS, _weighted_stats(vals, w)):
            out[f"{p}_{s}"] = v
    return out


def chemistry_features(atoms: Atoms, graph: BondGraph) -> dict[str, float]:
    syms = np.array(atoms.get_chemical_symbols())
    metal = np.array([is_metal(s) for s in syms])
    tm = np.array([s in TRANSITION_METALS for s in syms])
    out = {
        "frac_metal": metal.mean(),
        "frac_tm": tm.mean(),
        "frac_H": (syms == "H").mean(),
        "frac_B": (syms == "B").mean(),
        "frac_C": (syms == "C").mean(),
        "frac_N": (syms == "N").mean(),
        "frac_O": (syms == "O").mean(),
        "frac_S": np.isin(syms, ["S", "Se"]).mean(),
        "frac_halogen": np.isin(syms, list(HALOGENS)).mean(),
        "n_metal_species": float(len(set(syms[metal]))),
    }
    dcount = [d_electrons(s) for s in syms[tm]]
    out["d_electrons_mean"] = float(np.mean(dcount)) if dcount else 0.0
    out["d_electrons_open_shell"] = float(np.mean([0 < d < 10 for d in dcount])) if dcount else 0.0
    ml = metal[graph.i] & ~metal[graph.j]
    if ml.any():
        en = {s: prop(s, "en_pauling") or 1.5 for s in set(syms)}
        diff = np.array([abs(en[syms[a]] - en[syms[b]]) for a, b in zip(graph.i[ml], graph.j[ml])])
        out["metal_ligand_en_diff_mean"] = float(diff.mean())
        out["metal_ligand_en_diff_max"] = float(diff.max())
    else:
        out["metal_ligand_en_diff_mean"] = 0.0
        out["metal_ligand_en_diff_max"] = 0.0
    return {k: float(v) for k, v in out.items()}


def structure_features(atoms: Atoms, graph: BondGraph, pathway: PathwayResult) -> dict[str, float]:
    syms = np.array(atoms.get_chemical_symbols())
    n = len(atoms)
    vol = atoms.get_volume()
    metal = np.array([is_metal(s) for s in syms])
    deg = graph.degree()
    vdw = np.array([prop(s, "vdw_radius") or 2.0 for s in syms])
    carbon = syms == "C"
    return {
        "density": float(atoms.get_masses().sum() / vol * 1.66053906660),
        "volume_per_atom": float(vol / n),
        "packing_fraction": float((4 / 3 * np.pi * vdw**3).sum() / vol),
        "log_natoms": math.log(n),
        "mean_coordination": float(deg.mean()),
        "metal_coordination_mean": float(deg[metal].mean()) if metal.any() else 0.0,
        "frac_sp3_carbon": float((deg[carbon] >= 4).mean()) if carbon.any() else 0.0,
        "conjugated_fraction": pathway.conjugated_fraction,
        "log_largest_conjugated_unit": math.log1p(pathway.largest_conjugated_unit),
        "through_bond_dim": float(pathway.through_bond_dim),
        "stacking_dim": float(pathway.stacking_dim),
        "metal_chain_dim": float(pathway.metal_chain_dim),
        "overall_dim": float(pathway.overall_dim),
        "dpi_metal_fraction": float(pathway.dpi_metals / max(1, metal.sum())),
        "stacking_contacts_per_atom": pathway.n_stacking_contacts / n,
    }


def featurize(
    atoms: Atoms, graph: BondGraph | None = None, pathway: PathwayResult | None = None
) -> dict[str, float]:
    """Descriptor dictionary in :data:`FEATURE_NAMES` order."""
    graph = graph or build_graph(atoms)
    pathway = pathway or classify_pathway(atoms, graph)
    f = composition_features(atoms)
    f.update(chemistry_features(atoms, graph))
    f.update(structure_features(atoms, graph, pathway))
    return {k: f[k] for k in FEATURE_NAMES}


def feature_matrix(rows: list[dict[str, float]]) -> np.ndarray:
    """Stack descriptor dicts into an ``(n, len(FEATURE_NAMES))`` array."""
    return np.array([[r.get(k, math.nan) for k in FEATURE_NAMES] for r in rows], dtype=float)
