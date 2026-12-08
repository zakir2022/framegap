"""Top-hits figure: ML vs HSE06 gaps, best conductors, photocatalyst band edges.

    python examples/top_hits_figure.py screen_final.csv hse_results.csv -o top_hits.pdf
    python examples/top_hits_figure.py --demo           # synthetic data, to test the script only
"""

from __future__ import annotations

import argparse
import math
import tempfile
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from framegap.edges import absolute_level
from framegap.parse import read_csv

PATHWAY_COLORS = {"through-bond": "#2f6db5", "pi-stacking": "#e08a2c", "metal-chain": "#3c9a5f",
                  "through-space": "#9a9a9a"}


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return math.nan


def make_figure(screen_rows, hse_rows, title="", n_cond=20, n_photo=8):
    hse = {r["name"]: r for r in hse_rows if r.get("status") == "done"}
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6), gridspec_kw={"width_ratios": [1, 1.3, 1.2]})

    # a: parity
    ax = axes[0]
    pts = [(_f(hse[r["name"]]["hse_gap"]), _f(r.get("ml_gap")), _f(r.get("ml_gap_std")), r.get("pathway", ""))
           for r in screen_rows if r["name"] in hse]
    pts = [p for p in pts if not (math.isnan(p[0]) or math.isnan(p[1]))]
    if pts:
        y, x, s, pw = zip(*pts)
        ax.errorbar(y, x, yerr=np.nan_to_num(s), fmt="none", ecolor="0.7", lw=0.8, zorder=1)
        ax.scatter(y, x, c=[PATHWAY_COLORS.get(p, "k") for p in pw], s=22, zorder=2)
        lim = [0, max(max(y), max(x)) * 1.08 + 0.1]
        ax.plot(lim, lim, "k--", lw=0.8)
        ax.set_xlim(lim)
        ax.set_ylim(lim)
        mae = np.mean(np.abs(np.array(x) - np.array(y)))
        from scipy.stats import spearmanr
        rho = spearmanr(y, x).statistic if len(y) > 2 else math.nan
        ax.text(0.04, 0.95, f"n = {len(y)}\nMAE = {mae:.2f} eV\nSpearman ρ = {rho:.2f}", transform=ax.transAxes,
                va="top", fontsize=9)
    ax.set_xlabel("HSE06 band gap (eV)")
    ax.set_ylabel("ML band gap (eV)")
    ax.set_title("a  ML vs HSE06", loc="left")

    # b: best conductors after re-ranking
    ax = axes[1]
    cond = sorted((r for r in screen_rows if str(r.get("rank_conductor", "")).strip()),
                  key=lambda r: int(float(r["rank_conductor"])))[:n_cond]
    names = [r["name"] for r in cond][::-1]
    scores = [_f(r["score_conductor"]) for r in cond][::-1]
    colors = [PATHWAY_COLORS.get(r.get("pathway", ""), "k") for r in cond][::-1]
    ax.barh(names, scores, color=colors)
    for k, r in enumerate(cond[::-1]):
        g = _f(r.get("hse_gap")) if r["name"] in hse else _f(r.get("ml_gap"))
        tag = "HSE" if r["name"] in hse else "ML"
        ax.text(scores[k] + 0.005, k, f"{g:.2f} eV ({tag}), {r.get('dimensionality', '')}", va="center", fontsize=7)
    ax.set_xlabel("conductor score")
    ax.set_xlim(0, 1.15)
    ax.set_title("b  best conductors", loc="left")
    from matplotlib.patches import Patch

    ax.legend(handles=[Patch(color=c, label=p) for p, c in PATHWAY_COLORS.items()], fontsize=7, loc="lower right")

    # c: band edges of the best photocatalysts with edges
    ax = axes[2]
    photo = [r for r in sorted((r for r in screen_rows if str(r.get("rank_photocatalyst", "")).strip()),
                               key=lambda r: int(float(r["rank_photocatalyst"])))
             if r["name"] in hse and not math.isnan(_f(hse[r["name"]].get("vbm_vs_vacuum")))][:n_photo]
    for k, r in enumerate(photo):
        h = hse[r["name"]]
        vbm, cbm = _f(h["vbm_vs_vacuum"]), _f(h["cbm_vs_vacuum"])
        ax.bar(k, 1.5, bottom=vbm - 1.5, color="#2f6db5", width=0.6)
        ax.bar(k, 1.5, bottom=cbm, color="#e08a2c", width=0.6)
        ax.text(k, (vbm + cbm) / 2, f"{cbm - vbm:.2f}", ha="center", va="center", fontsize=8)
    for c in ("H+/H2", "O2/H2O", "CO2/CO", "CO2/CH4"):
        lvl = absolute_level(c, 7.0)
        ax.axhline(lvl, ls="--", lw=0.7, color="0.3")
        ax.text(max(len(photo), 1) - 0.45, lvl, f" {c}", va="center", fontsize=7)
    ax.set_xticks(range(len(photo)), [r["name"] for r in photo], rotation=45, ha="right")
    ax.set_ylabel("Energy vs vacuum (eV)")
    ax.set_title("c  photocatalyst band edges (pH 7)", loc="left")
    if title:
        fig.suptitle(title, color="crimson")
    fig.tight_layout()
    return fig


def demo_data(workdir: Path):
    """Synthetic screen + bundle from the example COFs. Model numbers, not calculations."""
    from framegap.bundle import write_bundle
    from framegap.examples import EXAMPLES, example_path
    from framegap.parse import collect
    from framegap.rank import rank
    from framegap.screen import process_structure
    from framegap.structure import read_structure
    from framegap.synthetic import write_synthetic_job

    rng = np.random.default_rng(0)
    rows = [process_structure(example_path(i), with_sites=False) for i in EXAMPLES]
    true_gap = dict(zip(EXAMPLES, [3.1, 4.2, 1.1, 1.9, 2.4, 1.3]))
    for r in rows:
        r["ml_gap"] = max(0.0, true_gap[r["name"]] + rng.normal(0, 0.3))
        r["ml_gap_std"] = abs(rng.normal(0.3, 0.1))
    rank(rows)
    b = write_bundle([(r["name"], read_structure(example_path(r["name"])), {}) for r in rows], workdir / "b")
    for r in rows:
        write_synthetic_job(b / r["name"], gap=true_gap[r["name"]], vbm=-1.0, plateau=rng.uniform(4.4, 5.4))
    hse = collect(b)
    for r in rows:
        h = next(x for x in hse if x["name"] == r["name"])
        r.update(hse_gap=h["hse_gap"])
    rank(rows)
    return rows, hse


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("screen", nargs="?")
    p.add_argument("hse", nargs="?")
    p.add_argument("-o", "--output", default="top_hits.pdf")
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    if a.demo:
        with tempfile.TemporaryDirectory() as tmp:
            rows, hse = demo_data(Path(tmp))
            fig = make_figure(rows, hse, title="SYNTHETIC DEMO DATA, NOT RESULTS", n_cond=6, n_photo=6)
    else:
        if not (a.screen and a.hse):
            p.error("give screen_final.csv and hse_results.csv, or --demo")
        fig = make_figure(read_csv(a.screen), read_csv(a.hse))
    fig.savefig(a.output, dpi=200)
    print(f"figure -> {a.output}")


if __name__ == "__main__":
    main()
