"""Band edges against redox potentials (photocatalysis screening).

Band edges are absolute energies relative to the vacuum level (eV, negative
numbers). A redox couple at ``U`` V vs NHE sits at ``-4.44 - U`` eV on that
scale (Trasatti, Pure Appl. Chem. 58, 955 (1986)). All couples listed here are
proton-coupled with equal numbers of protons and electrons, so they shift by
-0.0591 V per pH unit, except CO2/CO2.- which is pH independent.

A semiconductor can drive a reduction when its conduction-band minimum lies
above the reduction level, and an oxidation when its valence-band maximum lies
below the oxidation level. A ``margin`` (eV) can demand some driving force.
"""

from __future__ import annotations

from dataclasses import dataclass

NHE_ABSOLUTE = -4.44  # eV, absolute potential of the normal hydrogen electrode
NERNST_SLOPE = 0.0591  # V per pH unit at 298 K

#: Formal potentials at pH 7 vs NHE (V), as tabulated in reviews of CO2 photoreduction,
#: e.g. Habisreutinger, Schmidt-Mende & Stolarczyk, Angew. Chem. Int. Ed. 52, 7372 (2013).
#: ``kind`` says which band edge must straddle the level.
COUPLES: dict[str, dict] = {
    "H+/H2": {"U_pH7": -0.41, "kind": "reduction", "pH_dependent": True},
    "O2/H2O": {"U_pH7": 0.82, "kind": "oxidation", "pH_dependent": True},
    "CO2/CO": {"U_pH7": -0.53, "kind": "reduction", "pH_dependent": True},
    "CO2/HCOOH": {"U_pH7": -0.61, "kind": "reduction", "pH_dependent": True},
    "CO2/HCHO": {"U_pH7": -0.48, "kind": "reduction", "pH_dependent": True},
    "CO2/CH3OH": {"U_pH7": -0.38, "kind": "reduction", "pH_dependent": True},
    "CO2/CH4": {"U_pH7": -0.24, "kind": "reduction", "pH_dependent": True},
    "CO2/CO2.-": {"U_pH7": -1.90, "kind": "reduction", "pH_dependent": False},
}

#: Named tasks: which couples a photocatalyst has to straddle.
TASKS: dict[str, tuple[str, ...]] = {
    "water_splitting": ("H+/H2", "O2/H2O"),
    "hydrogen_evolution": ("H+/H2",),
    "co2_to_co": ("CO2/CO", "O2/H2O"),
    "co2_to_hcooh": ("CO2/HCOOH", "O2/H2O"),
    "co2_to_ch3oh": ("CO2/CH3OH", "O2/H2O"),
    "co2_to_ch4": ("CO2/CH4", "O2/H2O"),
}


def potential_vs_nhe(couple: str, pH: float = 7.0) -> float:
    """Formal potential (V vs NHE) of a couple at the given pH."""
    c = COUPLES[couple]
    if not c["pH_dependent"]:
        return c["U_pH7"]
    return c["U_pH7"] - NERNST_SLOPE * (pH - 7.0)


def absolute_level(couple: str, pH: float = 7.0) -> float:
    """Energy of the redox level relative to vacuum (eV)."""
    return NHE_ABSOLUTE - potential_vs_nhe(couple, pH)


def to_nhe(energy_vs_vacuum: float) -> float:
    """Convert an absolute energy (eV vs vacuum) to a potential (V vs NHE)."""
    return NHE_ABSOLUTE - energy_vs_vacuum


@dataclass
class Alignment:
    couple: str
    kind: str
    level: float
    """Redox level vs vacuum (eV)."""
    driving_force: float
    """Positive when thermodynamically allowed: CBM - level (reduction) or level - VBM (oxidation), eV."""

    @property
    def feasible(self) -> bool:
        return self.driving_force >= 0


def align(vbm: float, cbm: float, pH: float = 7.0, couples=None) -> dict[str, Alignment]:
    """Driving force of each couple for band edges ``vbm`` and ``cbm`` (eV vs vacuum)."""
    if cbm < vbm:
        raise ValueError("CBM below VBM")
    out = {}
    for name in couples or COUPLES:
        c = COUPLES[name]
        lvl = absolute_level(name, pH)
        df = (cbm - lvl) if c["kind"] == "reduction" else (lvl - vbm)
        out[name] = Alignment(name, c["kind"], lvl, df)
    return out


def task_score(vbm: float, cbm: float, task: str, pH: float = 7.0, margin: float = 0.0) -> float:
    """Smallest driving force over the couples a task needs, minus ``margin`` (eV).

    Non-negative means every couple is straddled with at least ``margin`` to spare.
    """
    al = align(vbm, cbm, pH, TASKS[task])
    return min(a.driving_force for a in al.values()) - margin


def plot_band_edges(rows, pH: float = 7.0, couples=("H+/H2", "O2/H2O", "CO2/CO", "CO2/CH4"), ax=None):
    """Bar chart of band edges for ``rows`` = [(name, vbm, cbm), ...] with redox levels.

    Needs matplotlib. Returns the axes.
    """
    import matplotlib.pyplot as plt

    if ax is None:
        _, ax = plt.subplots(figsize=(max(4, 0.6 * len(rows) + 2), 4))
    for k, (_name, vbm, cbm) in enumerate(rows):
        ax.bar(k, 2.5, bottom=vbm - 2.5, color="#4a78b5", width=0.6)
        ax.bar(k, 1.0, bottom=cbm, color="#d9822b", width=0.6)
        ax.text(k, (vbm + cbm) / 2, f"{cbm - vbm:.2f}", ha="center", va="center", fontsize=8)
    for c in couples:
        lvl = absolute_level(c, pH)
        ax.axhline(lvl, ls="--", lw=0.8, color="0.3")
        ax.text(len(rows) - 0.4, lvl, f" {c}", va="center", fontsize=8)
    ax.set_xticks(range(len(rows)), [r[0] for r in rows], rotation=45, ha="right")
    ax.set_ylabel("Energy vs vacuum (eV)")
    ax.set_title(f"Band edges and redox levels, pH {pH:g}")
    sec = ax.secondary_yaxis("right", functions=(lambda e: NHE_ABSOLUTE - e, lambda u: NHE_ABSOLUTE - u))
    sec.set_ylabel("Potential vs NHE (V)")
    return ax
