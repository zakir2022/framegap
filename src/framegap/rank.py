"""Task-specific rankings: conductor, photocatalyst and electrocatalyst support.

Each score lies between 0 and 1 and combines a band-gap term, a conduction
term (pathway dimensionality) and, once HSE06 results exist, effective masses
and band alignment. Rows are plain dicts as produced by
:func:`framegap.screen.screen_folder`; HSE fields are used when present.

Band-gap uncertainty enters in two ways. For the conductor and support tasks,
``explore=True`` uses an optimistic gap ``max(0, mu - kappa * sigma)`` so that
uncertain candidates are not discarded before HSE checks. For the
photocatalyst task, the gap term is the probability that the gap lies in the
visible-light window under a normal distribution ``N(mu, sigma)``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from scipy.stats import norm

TASK_NAMES = ("conductor", "photocatalyst", "support")


@dataclass
class RankingWeights:
    conductor_gap_scale: float = 0.5
    """eV; the conductor gap term is exp(-gap / scale)."""
    support_gap_scale: float = 0.3
    photo_window: tuple[float, float] = (1.8, 2.8)
    """eV; visible-light band-gap window for photocatalysts."""
    photo_task: str = "water_splitting"
    """Alignment task used for photocatalysts once band edges are known (see framegap.edges.TASKS)."""
    kappa: float = 1.0
    explore: bool = True


def _f(row: dict, key: str, default=math.nan) -> float:
    v = row.get(key, default)
    try:
        v = float(v)
    except (TypeError, ValueError):
        return default
    return default if math.isnan(v) else v


def gap_estimate(row: dict) -> tuple[float, float, str]:
    """Best available gap (mean, std, source): HSE06 if parsed, else the ML prediction."""
    hse = _f(row, "hse_gap")
    if not math.isnan(hse):
        return hse, 0.0, "hse"
    return _f(row, "ml_gap"), _f(row, "ml_gap_std", 0.0), "ml"


def pathway_term(row: dict) -> float:
    """0-1 conduction term: overall dimensionality, through-bond conjugation, d-pi or metal chains."""
    overall = _f(row, "overall_dim", 0.0) / 3
    tb = _f(row, "through_bond_dim", 0.0) / 3
    dpi = 1.0 if _f(row, "dpi_metals", 0.0) > 0 else 0.0
    mc = 1.0 if _f(row, "metal_chain_dim", 0.0) > 0 else 0.0
    return 0.5 * overall + 0.3 * tb + 0.1 * dpi + 0.1 * mc


def mass_term(row: dict) -> float:
    """0-1 from the lighter of the two carrier masses (neutral 0.5 until HSE masses exist)."""
    m = [x for x in (_f(row, "hole_mass_avg"), _f(row, "electron_mass_avg")) if x > 0]
    return 1.0 / (1.0 + min(m)) if m else 0.5


def conductor_score(row: dict, w: RankingWeights | None = None) -> float:
    w = w or RankingWeights()
    mu, sd, _ = gap_estimate(row)
    if math.isnan(mu):
        return math.nan
    g = max(0.0, mu - w.kappa * sd) if w.explore else mu
    return 0.5 * math.exp(-g / w.conductor_gap_scale) + 0.35 * pathway_term(row) + 0.15 * mass_term(row)


def photocatalyst_score(row: dict, w: RankingWeights | None = None) -> float:
    w = w or RankingWeights()
    mu, sd, _ = gap_estimate(row)
    if math.isnan(mu):
        return math.nan
    lo, hi = w.photo_window
    s = max(sd, 0.05)
    window = float(norm.cdf((hi - mu) / s) - norm.cdf((lo - mu) / s))
    al = _f(row, f"align_{w.photo_task}")
    align = 0.5 if math.isnan(al) else 1.0 / (1.0 + math.exp(-al / 0.1))
    return 0.5 * window + 0.3 * align + 0.2 * pathway_term(row)


def support_score(row: dict, w: RankingWeights | None = None) -> float:
    w = w or RankingWeights()
    mu, sd, _ = gap_estimate(row)
    if math.isnan(mu):
        return math.nan
    g = max(0.0, mu - w.kappa * sd) if w.explore else mu
    sites = _f(row, "n_anchor_sites", math.nan)
    if math.isnan(sites):
        site_term = min(1.0, _f(row, "frac_N", 0.0) / 0.15)  # proxy: N-rich frameworks hold metals
    else:
        site_term = 1.0 if sites > 0 else 0.0
    dim = _f(row, "overall_dim", 0.0)
    return 0.4 * math.exp(-g / w.support_gap_scale) + 0.4 * dim / 3 + 0.2 * site_term


SCORERS = {"conductor": conductor_score, "photocatalyst": photocatalyst_score, "support": support_score}


def rank(rows: list[dict], weights: RankingWeights | None = None) -> list[dict]:
    weights = weights or RankingWeights()
    """Add ``score_<task>`` and ``rank_<task>`` (1 = best) to every row, in place."""
    for task, fn in SCORERS.items():
        for r in rows:
            r[f"score_{task}"] = fn(r, weights)
        order = sorted(
            range(len(rows)),
            key=lambda i: -rows[i][f"score_{task}"] if not math.isnan(rows[i][f"score_{task}"]) else math.inf,
        )
        for pos, i in enumerate(order, 1):
            rows[i][f"rank_{task}"] = pos if not math.isnan(rows[i][f"score_{task}"]) else ""
    return rows


def select_for_hse(
    rows: list[dict],
    n: int = 75,
    tasks=TASK_NAMES,
    explore_fraction: float = 0.0,
    done: list[dict] | None = None,
) -> list[dict]:
    """Pick ``n`` rows for HSE06 checks.

    Most picks go round-robin over the task rankings, without duplicates
    (``selected_for`` = the task). With ``explore_fraction`` > 0, that share
    of ``n`` instead goes to the structures whose ML gap is most uncertain,
    spread over descriptor space and away from structures already picked or
    in ``done`` (rows with HSE results), so each round of checks also makes
    the next model better (``selected_for = "model"``). Exploration needs
    reticore 0.4 or later.
    """
    n_explore = int(round(n * explore_fraction)) if explore_fraction > 0 else 0
    n_exploit = n - n_explore
    pools = {t: sorted((r for r in rows if r.get(f"rank_{t}") not in ("", None)),
                       key=lambda r: int(r[f"rank_{t}"])) for t in tasks}
    picked, seen = [], set()
    pos = dict.fromkeys(tasks, 0)
    while len(picked) < n_exploit and any(pos[t] < len(pools[t]) for t in tasks):
        for t in tasks:
            while pos[t] < len(pools[t]) and pools[t][pos[t]]["name"] in seen:
                pos[t] += 1
            if pos[t] < len(pools[t]) and len(picked) < n_exploit:
                r = pools[t][pos[t]]
                r["selected_for"] = t
                picked.append(r)
                seen.add(r["name"])
                pos[t] += 1
    if n_explore:
        picked += _explore(rows, n_explore, seen, picked + list(done or []))
    return picked


def _explore(rows: list[dict], n: int, seen: set, known: list[dict]) -> list[dict]:
    import numpy as np
    from reticore.ml import select

    from .features import feature_matrix

    def gap_std(r):
        try:
            return float(r.get("ml_gap_std", math.nan))
        except (TypeError, ValueError):
            return math.nan

    cand = [r for r in rows if r["name"] not in seen and not math.isnan(gap_std(r))]
    if not cand:
        return []
    X = np.nan_to_num(feature_matrix(cand))
    Xk = np.nan_to_num(feature_matrix(known)) if known else None
    std = np.array([gap_std(r) for r in cand])
    sel = select(np.zeros(len(cand)), std, n, strategy="uncertainty", X=X, X_train=Xk,
                 diversity=0.5)
    out = []
    for i in sel.indices:
        cand[i]["selected_for"] = "model"
        out.append(cand[i])
    return out
