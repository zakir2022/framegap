"""Periodic bond graphs and the dimensionality of sub-networks.

Bond graphs and the periodic-component walk come from the shared core
library (:mod:`reticore.graph`). A bond ``(i, j, S)`` means atom ``j`` in the
cell shifted by the integer vector ``S`` is bonded to atom ``i``; the
dimensionality of a connected sub-network is the rank of the lattice of
translations it reaches by walking along bonds (0 = finite fragment,
1 = chain, 2 = layer, 3 = 3D net; Larsen et al., Phys. Rev. Mater. 3, 034003
(2019), at fixed cutoffs).

FrameGap adds slightly longer metal cutoffs, drops H-H and metal-metal
contacts, and merges bond sets (covalent bonds plus pi-stacking contacts).
"""

from __future__ import annotations

from collections.abc import Iterable

import numpy as np
from ase import Atoms
from ase.data import atomic_numbers, covalent_radii
from reticore.graph import BondGraph, bond_graph, periodic_components

from .elements import is_metal

__all__ = ["BondGraph", "build_graph", "components", "image_adjacency", "merge", "periodic_dimensionality"]


def metal_radii(atoms: Atoms, mult: float = 1.15, metal_mult: float = 1.25) -> dict[str, float]:
    """Radius overrides that make metal cutoffs ``metal_mult / mult`` longer (M-O/N bonds are long)."""
    return {
        s: covalent_radii[atomic_numbers[s]] * metal_mult / mult
        for s in set(atoms.get_chemical_symbols())
        if is_metal(s)
    }


def build_graph(atoms: Atoms, mult: float = 1.15, metal_mult: float = 1.25) -> BondGraph:
    """Bond graph with bond lengths; H-H and metal-metal contacts removed."""
    g = bond_graph(atoms, mult=mult, extra=metal_radii(atoms, mult, metal_mult))
    i, j, S = np.asarray(g.i, int), np.asarray(g.j, int), np.asarray(g.S, int).reshape(-1, 3)
    syms = np.array(atoms.get_chemical_symbols())
    metal = np.array([is_metal(s) for s in syms])
    keep = ~((syms[i] == "H") & (syms[j] == "H")) & ~(metal[i] & metal[j])
    i, j, S = i[keep], j[keep], S[keep]
    d = np.linalg.norm(atoms.positions[j] + S @ atoms.cell.array - atoms.positions[i], axis=1)
    return BondGraph(len(atoms), i, j, S, d)


def components(graph: BondGraph, nodes: Iterable[int] | None = None) -> list[tuple[list[int], int]]:
    """``[(atom_indices, dimensionality), ...]`` over ``nodes`` (all atoms if None), highest first."""
    mask = None
    if nodes is not None:
        mask = np.zeros(graph.natoms, bool)
        mask[list(nodes)] = True
    out = [(list(c.indices), int(c.rank)) for c in periodic_components(graph, mask)]
    out.sort(key=lambda c: (-c[1], -len(c[0])))
    return out


def periodic_dimensionality(graph: BondGraph, nodes: Iterable[int] | None = None) -> int:
    """Highest dimensionality over all components (0-3)."""
    return max((d for _, d in components(graph, nodes)), default=0)


def merge(*graphs: BondGraph) -> BondGraph:
    """Union of several bond graphs over the same atoms."""
    def _d(g):
        return np.zeros(len(g.i)) if g.d is None else np.asarray(g.d, float)

    return BondGraph(
        graphs[0].natoms,
        np.concatenate([np.asarray(g.i, int) for g in graphs]),
        np.concatenate([np.asarray(g.j, int) for g in graphs]),
        np.concatenate([np.asarray(g.S, int).reshape(-1, 3) for g in graphs]),
        np.concatenate([_d(g) for g in graphs]),
    )


def image_adjacency(graph: BondGraph) -> list[list[tuple[int, np.ndarray]]]:
    """Per atom: ``(neighbour, image offset)`` pairs."""
    adj: list[list[tuple[int, np.ndarray]]] = [[] for _ in range(graph.natoms)]
    for a, b, s in zip(graph.i, graph.j, graph.S):
        adj[int(a)].append((int(b), np.asarray(s, int)))
    return adj
