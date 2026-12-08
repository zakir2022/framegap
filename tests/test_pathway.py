import numpy as np
import pytest
from conftest import ni_dpi_sheet

from framegap.graph import build_graph, components, merge, periodic_dimensionality
from framegap.pathway import classify_pathway, conjugated_atoms

EXPECTED = {
    # name: (through_bond, with stacking, metal chain, overall, pathway)
    "graphene": (2, 2, 0, 2, "through-bond"),
    "graphite": (2, 3, 0, 3, "through-bond"),
    "benzene_far": (0, 0, 0, 0, "through-space"),
    "benzene_stack": (0, 1, 0, 1, "pi-stacking"),
    "polyene": (1, 1, 0, 1, "through-bond"),
    "diamond": (0, 0, 0, 0, "through-space"),
    "zn_chain": (0, 0, 1, 1, "metal-chain"),
    "ni_sheet": (2, 2, 0, 2, "through-bond"),
}


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_pathway_dimensionalities(structures, name):
    r = classify_pathway(structures[name])
    got = (r.through_bond_dim, r.stacking_dim, r.metal_chain_dim, r.overall_dim, r.pathway)
    assert got == EXPECTED[name]
    assert r.dimensionality_label == f"{EXPECTED[name][3]}D"


def test_graphite_has_both_labels(structures):
    r = classify_pathway(structures["graphite"])
    assert r.labels == ["through-bond", "pi-stacking"]
    assert 3.3 < r.stacking_distance < 4.0
    assert r.n_stacking_contacts > 0


def test_dpi_metal_joins_the_sheet():
    sheet = ni_dpi_sheet()
    r = classify_pathway(sheet)
    assert r.dpi_metals == 1
    # without the metal, the N=C-C=N arms are isolated fragments
    del sheet[[a.index for a in sheet if a.symbol == "Ni"]]
    r2 = classify_pathway(sheet)
    assert r2.through_bond_dim == 0
    assert r2.dpi_metals == 0


def test_conjugation_rules(structures):
    assert conjugated_atoms(structures["graphene"]).all()
    assert not conjugated_atoms(structures["diamond"]).any()
    benz = structures["benzene_far"]
    mask = conjugated_atoms(benz)
    assert mask[[a.index for a in benz if a.symbol == "C"]].all()
    assert not mask[[a.index for a in benz if a.symbol == "H"]].any()


def test_components_on_subsets(structures):
    g = build_graph(structures["graphene"])
    assert periodic_dimensionality(g) == 2
    # a single atom of graphene bonded only to itself through images: none in a 2-atom cell
    comps = components(g, nodes=[0])
    assert comps == [([0], 0)]


def test_merge_adds_bonds(structures):
    g = build_graph(structures["graphite"])
    m = merge(g, g)
    assert len(m.i) == 2 * len(g.i)
    assert np.allclose(m.d[: len(g.d)], g.d)


def test_graph_drops_metal_metal_and_hh(structures):
    g = build_graph(structures["zn_chain"])
    syms = np.array(structures["zn_chain"].get_chemical_symbols())
    assert not ((syms[g.i] == "Zn") & (syms[g.j] == "Zn")).any()
    assert not ((syms[g.i] == "H") & (syms[g.j] == "H")).any()
