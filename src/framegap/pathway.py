"""Conduction-pathway classification.

Three kinds of network can carry charge through a framework:

``through-bond``
    a continuous pi-conjugated network of sp2/sp atoms, optionally bridged by
    square-planar metal ions that join the pi system (d-pi conjugation, as in
    Ni3(HITP)2 or Cu3(HHTP)2);
``pi-stacking``
    pi-conjugated units stacked face to face at 3.1-4.0 A, so that carriers move
    between layers or molecules (the c direction of 2D COFs);
``metal-chain``
    chains or sheets of metal ions linked through one-atom bridges
    (M-O-M, M-S-M, M-N-M), as in the rod SBUs of MOF-74 or Fe2(DSBDC).

When none of these networks is extended, charge moves only by hopping
(``through-space``). Each network gets a dimensionality from 0 to 3 from the
periodic bond graph (:mod:`framegap.graph`), and the union of all three gives
the overall conduction dimensionality.

All rules are geometric heuristics. They are meant to rank thousands of
structures quickly and must be checked against band structures for the hits.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field

import numpy as np
from ase import Atoms
from ase.neighborlist import neighbor_list

from .elements import DONORS, is_metal
from .graph import BondGraph, build_graph, components, image_adjacency, merge

PI_ELEMENTS = frozenset(["B", "C", "N", "O", "S", "Se", "P", "Si"])


@dataclass
class PathwayResult:
    """Outcome of :func:`classify_pathway`."""

    through_bond_dim: int
    stacking_dim: int
    metal_chain_dim: int
    overall_dim: int
    pathway: str
    """Dominant pathway: ``through-bond``, ``pi-stacking``, ``metal-chain`` or ``through-space``."""
    labels: list[str] = field(default_factory=list)
    """Every pathway that adds an extended direction, strongest first."""
    conjugated_fraction: float = 0.0
    """Fraction of non-hydrogen atoms that are sp2/sp (pi-conjugated)."""
    largest_conjugated_unit: int = 0
    """Number of atoms in the largest pi-conjugated unit (inside one cell image)."""
    dpi_metals: int = 0
    """Number of metals counted as part of the pi system (square-planar, conjugated donors)."""
    stacking_distance: float | None = None
    """Mean atom-atom distance of the pi-stacking contacts (A), if any."""
    n_stacking_contacts: int = 0

    @property
    def dimensionality_label(self) -> str:
        return f"{self.overall_dim}D"

    def to_dict(self) -> dict:
        d = asdict(self)
        d["dimensionality_label"] = self.dimensionality_label
        return d


# --------------------------------------------------------------------------- conjugation


def _local_normal(atoms: Atoms, graph: BondGraph, a: int) -> np.ndarray | None:
    """Normal of the plane through atom ``a`` and its bonded neighbours (None if < 2)."""
    m = graph.i == a
    if m.sum() < 2:
        return None
    nbr = atoms.positions[graph.j[m]] + graph.S[m] @ atoms.cell.array
    pts = np.vstack([atoms.positions[a], nbr])
    _, _, vt = np.linalg.svd(pts - pts.mean(axis=0))
    return vt[-1]


def _planarity(atoms: Atoms, graph: BondGraph, a: int) -> float:
    """RMS out-of-plane deviation (A) of atom ``a`` and its neighbours."""
    m = graph.i == a
    nbr = atoms.positions[graph.j[m]] + graph.S[m] @ atoms.cell.array
    pts = np.vstack([atoms.positions[a], nbr])
    if len(pts) < 4:
        return 0.0
    c = pts - pts.mean(axis=0)
    _, s, _ = np.linalg.svd(c)
    return float(s[-1] / np.sqrt(len(pts)))


def conjugated_atoms(atoms: Atoms, graph: BondGraph | None = None) -> np.ndarray:
    """Boolean mask of atoms taking part in a pi system.

    Rules (coordination counts include hydrogens):

    * C, B, Si with at most three neighbours (sp2/sp);
    * N with at most two neighbours, or three neighbours of which at least two
      are sp2 atoms and with a planar environment (pyrrole, triarylamine, imide);
    * O, S, Se, P bonded to at least one sp2 atom with at most two neighbours
      (carbonyl, catecholate, furan/thiophene, boronate);
    * hydrogen and metals are never part of the organic pi system (metals are
      handled by :func:`dpi_metals`).
    """
    graph = graph or build_graph(atoms)
    syms = np.array(atoms.get_chemical_symbols())
    metal = np.array([is_metal(s) for s in syms])
    # coordination excluding metals, so a metal-bound N keeps its organic count
    nonmetal_bond = ~metal[graph.j]
    deg = np.bincount(graph.i[nonmetal_bond], minlength=len(atoms))
    total_deg = graph.degree()
    sp2 = np.zeros(len(atoms), bool)
    for a, s in enumerate(syms):
        if s in ("C", "B", "Si"):
            sp2[a] = 1 <= total_deg[a] <= 3
    out = sp2.copy()
    for a, s in enumerate(syms):
        nb = graph.j[graph.i == a]
        nb_sp2 = int(sp2[nb].sum())
        if s == "N":
            if deg[a] <= 2 and nb_sp2 >= 1 or deg[a] == 3 and nb_sp2 >= 2 and _planarity(atoms, graph, a) < 0.15:
                out[a] = True
        elif s in ("O", "S", "Se", "P"):
            out[a] = deg[a] <= 2 and nb_sp2 >= 1
    return out


def dpi_metals(atoms: Atoms, graph: BondGraph, conj: np.ndarray, max_rms: float = 0.25) -> np.ndarray:
    """Metals that join the pi system: four-coordinate, square planar, conjugated donors.

    This covers M(NH)4, M(O)4 and M(S)4 nodes of 2D conductive MOFs
    (Ni3(HITP)2, Cu3(HHTP)2, Ni-BHT) and metallophthalocyanine / porphyrin
    centres of conjugated COFs.
    """
    syms = atoms.get_chemical_symbols()
    out = np.zeros(len(atoms), bool)
    for a, s in enumerate(syms):
        if not is_metal(s):
            continue
        m = graph.i == a
        nb = graph.j[m]
        if len(nb) != 4 or not conj[nb].all():
            continue
        if _planarity(atoms, graph, a) <= max_rms:
            out[a] = True
    return out


# --------------------------------------------------------------------------- metal chains


def metal_chain_graph(atoms: Atoms, graph: BondGraph) -> tuple[BondGraph, np.ndarray]:
    """Bonds of M-X-M bridges (X a donor bonded to two or more metals) and the node mask."""
    syms = np.array(atoms.get_chemical_symbols())
    metal = np.array([is_metal(s) for s in syms])
    donor = np.array([s in DONORS for s in syms])
    metal_deg = np.bincount(graph.i[metal[graph.j]], minlength=len(atoms))
    bridge = donor & (metal_deg >= 2)
    mask = (metal[graph.i] & bridge[graph.j]) | (bridge[graph.i] & metal[graph.j])
    nodes = metal | bridge
    return graph.subset(bond_mask=mask), nodes


# --------------------------------------------------------------------------- pi stacking


def stacking_contacts(
    atoms: Atoms,
    graph: BondGraph,
    conj: np.ndarray,
    dmin: float = 3.0,
    dmax: float = 4.0,
    max_angle: float = 35.0,
) -> BondGraph:
    """Face-to-face contacts between conjugated atoms that are not bonded.

    A contact needs a distance in ``[dmin, dmax]`` and a displacement within
    ``max_angle`` degrees of the local pi-plane normal at both atoms, so in-plane
    neighbours and edge-to-face contacts are excluded. Atom pairs within three
    bonds of each other are excluded too, so a single puckered sheet does not
    stack with itself.
    """
    i, j, S, D, d = neighbor_list("ijSDd", atoms, dmax, self_interaction=False)
    keep = conj[i] & conj[j] & (d >= dmin)
    i, j, S, D, d = i[keep], j[keep], S[keep], D[keep], d[keep]
    if len(i) == 0:
        return BondGraph(len(atoms), i, j, S.astype(int).reshape(-1, 3), d)
    normals = {}
    for a in np.unique(np.concatenate([i, j])):
        normals[a] = _local_normal(atoms, graph, int(a))
    cosmax = np.cos(np.radians(max_angle))
    near = _within_bonds(graph, 3)
    ok = np.zeros(len(i), bool)
    for k in range(len(i)):
        na, nb = normals[i[k]], normals[j[k]]
        if na is None or nb is None:
            continue
        u = D[k] / d[k]
        if abs(u @ na) < cosmax or abs(u @ nb) < cosmax:
            continue
        if (int(i[k]), int(j[k]), tuple(int(x) for x in S[k])) in near:
            continue
        ok[k] = True
    return BondGraph(len(atoms), i[ok], j[ok], S[ok].astype(int), d[ok])


def _within_bonds(graph: BondGraph, n: int) -> set[tuple[int, int, tuple[int, int, int]]]:
    """All (i, j, S) reachable from i in at most ``n`` bonds."""
    adj = image_adjacency(graph)
    out = set()
    for a in range(graph.natoms):
        frontier = {(a, (0, 0, 0))}
        reach = set(frontier)
        for _ in range(n):
            new = set()
            for b, s in frontier:
                for c, t in adj[b]:
                    key = (c, (s[0] + int(t[0]), s[1] + int(t[1]), s[2] + int(t[2])))
                    if key not in reach:
                        new.add(key)
            reach |= new
            frontier = new
        out.update((a, c, s) for c, s in reach)
    return out


# --------------------------------------------------------------------------- classifier


def classify_pathway(atoms: Atoms, graph: BondGraph | None = None) -> PathwayResult:
    """Classify the conduction pathway of a framework and its dimensionality."""
    graph = graph or build_graph(atoms)
    syms = np.array(atoms.get_chemical_symbols())
    heavy = syms != "H"
    conj = conjugated_atoms(atoms, graph)
    dpi = dpi_metals(atoms, graph, conj)
    pi_nodes = conj | dpi
    pi_bonds = graph.subset(atoms_mask=pi_nodes)

    tb_comps = components(pi_bonds, np.flatnonzero(pi_nodes))
    d_tb = max((d for _, d in tb_comps), default=0)
    largest = max((len(c) for c, _ in tb_comps), default=0)

    stack = stacking_contacts(atoms, graph, conj)
    pi_plus_stack = merge(pi_bonds, stack)
    d_stack = max((d for _, d in components(pi_plus_stack, np.flatnonzero(pi_nodes))), default=0)

    mc_bonds, mc_nodes = metal_chain_graph(atoms, graph)
    mc_comps = components(mc_bonds, np.flatnonzero(mc_nodes))
    d_mc = max((d for c, d in mc_comps if sum(is_metal(syms[k]) for k in c) >= 1), default=0)

    all_nodes = np.flatnonzero(pi_nodes | mc_nodes)
    d_all = max((d for _, d in components(merge(pi_plus_stack, mc_bonds), all_nodes)), default=0)

    labels = []
    ranked = sorted(
        [("through-bond", d_tb), ("metal-chain", d_mc), ("pi-stacking", d_stack - d_tb)],
        key=lambda t: -t[1],
    )
    for name, gain in ranked:
        if gain > 0:
            labels.append(name)
    pathway = labels[0] if labels else "through-space"

    nheavy = int(heavy.sum()) or 1
    return PathwayResult(
        through_bond_dim=d_tb,
        stacking_dim=d_stack,
        metal_chain_dim=d_mc,
        overall_dim=d_all,
        pathway=pathway,
        labels=labels,
        conjugated_fraction=float((conj & heavy).sum() / nheavy),
        largest_conjugated_unit=largest,
        dpi_metals=int(dpi.sum()),
        stacking_distance=float(stack.d.mean()) if len(stack.d) else None,
        n_stacking_contacts=int(len(stack.d) // 2),
    )
