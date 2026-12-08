import math

import pytest

from framegap.edges import NHE_ABSOLUTE, absolute_level, align, potential_vs_nhe, task_score, to_nhe
from framegap.rank import RankingWeights, rank, select_for_hse


def test_levels_and_ph_shift():
    assert potential_vs_nhe("O2/H2O", 0) == pytest.approx(0.82 + 7 * 0.0591)
    assert potential_vs_nhe("H+/H2", 0) == pytest.approx(-0.41 + 7 * 0.0591, abs=1e-3)
    assert absolute_level("H+/H2", 7) == pytest.approx(NHE_ABSOLUTE + 0.41)
    assert potential_vs_nhe("CO2/CO2.-", 0) == potential_vs_nhe("CO2/CO2.-", 7)
    assert to_nhe(absolute_level("CO2/CO", 7)) == pytest.approx(-0.53)


def test_alignment_feasibility():
    al = align(-5.9, -3.6, pH=7)
    assert al["H+/H2"].feasible and al["O2/H2O"].feasible
    assert not al["CO2/CO2.-"].feasible
    assert task_score(-5.9, -3.6, "water_splitting") > 0
    assert task_score(-5.0, -3.6, "water_splitting") < 0  # VBM too high for OER
    with pytest.raises(ValueError):
        align(-3.0, -4.0)


def _rows():
    base = {"overall_dim": 3, "through_bond_dim": 2, "metal_chain_dim": 0, "dpi_metals": 0, "frac_N": 0.1}
    return [
        {**base, "name": "metal", "ml_gap": 0.1, "ml_gap_std": 0.1},
        {**base, "name": "visible", "ml_gap": 2.3, "ml_gap_std": 0.2},
        {**base, "name": "wide", "ml_gap": 4.5, "ml_gap_std": 0.2, "overall_dim": 0, "through_bond_dim": 0},
        {**base, "name": "uncertain", "ml_gap": 1.5, "ml_gap_std": 1.4},
        {**base, "name": "unknown", "ml_gap": math.nan},
    ]


def test_rankings_order():
    rows = rank(_rows())
    by = {r["name"]: r for r in rows}
    assert by["metal"]["rank_conductor"] == 1
    assert by["visible"]["rank_photocatalyst"] == 1
    assert by["wide"]["rank_conductor"] == 4
    assert by["unknown"]["rank_conductor"] == ""
    # optimistic bound lifts the uncertain candidate above the visible-gap one for conduction
    assert by["uncertain"]["rank_conductor"] < by["visible"]["rank_conductor"]
    exploit = {r["name"]: r for r in rank(_rows(), RankingWeights(explore=False))}
    assert exploit["uncertain"]["score_conductor"] < by["uncertain"]["score_conductor"]


def test_hse_results_override_ml():
    r = _rows()[2]
    r["hse_gap"] = 0.2
    rows = rank([r, _rows()[1]])
    assert rows[0]["rank_conductor"] == 1


def test_select_for_hse_round_robin_unique():
    rows = rank(_rows())
    picked = select_for_hse(rows, n=3)
    names = [r["name"] for r in picked]
    assert len(names) == len(set(names)) == 3
    assert {r["selected_for"] for r in picked} <= {"conductor", "photocatalyst", "support"}
