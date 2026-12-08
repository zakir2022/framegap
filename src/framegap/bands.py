"""Band edges, gaps and parabolic effective masses from band energies.

Energies are arrays of shape ``(nspin, nkpts, nbands)`` in eV, with matching
occupations. k-points are fractional (reciprocal-lattice) coordinates; the
reciprocal cell used for distances includes the factor 2*pi, so curvature is
in eV A^2 and

    m*/m_e = hbar^2 / (2 m_e) / c = 3.80998 / c      for E = E0 + c |dk|^2.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field

import numpy as np

HBAR2_OVER_2ME = 3.80998212  # eV A^2


@dataclass
class BandEdges:
    vbm: float
    cbm: float
    gap: float
    direct: bool
    vbm_k: int
    cbm_k: int
    vbm_band: int
    cbm_band: int
    vbm_spin: int
    cbm_spin: int
    direct_gap: float

    def to_dict(self) -> dict:
        return asdict(self)


def band_edges(eigs: np.ndarray, occ: np.ndarray, kmask: np.ndarray | None = None) -> BandEdges:
    """VBM, CBM and gap. ``kmask`` restricts the search (e.g. to the regular mesh).

    States with occupation above half the full value count as filled. A state
    with a fractional occupation (5-95 % of full) marks a metal, which gets
    ``gap = 0``.
    """
    eigs = np.asarray(eigs, float)
    occ = np.asarray(occ, float)
    if eigs.ndim == 2:
        eigs, occ = eigs[None], occ[None]
    nspin = eigs.shape[0]
    full = 1.0 if (nspin == 2 or occ.max() <= 1.0 + 1e-6) else 2.0
    f = occ / full
    km = np.ones(eigs.shape[1], bool) if kmask is None else np.asarray(kmask, bool)
    E = np.where(km[None, :, None], eigs, np.nan)
    filled = f > 0.5
    v = np.where(filled, E, -np.inf)
    c = np.where(~filled, E, np.inf)
    v = np.nan_to_num(v, nan=-np.inf)
    c = np.nan_to_num(c, nan=np.inf)
    vi = np.unravel_index(np.argmax(v), v.shape)
    ci = np.unravel_index(np.argmin(c), c.shape)
    vbm, cbm = float(v[vi]), float(c[ci])
    gap = max(0.0, cbm - vbm)
    partial = (f > 0.05) & (f < 0.95)
    if partial[:, km].any():
        gap = 0.0
    # smallest direct gap over k (per spin)
    dg = np.inf
    for s in range(nspin):
        for k in np.flatnonzero(km):
            ev = eigs[s, k][filled[s, k]]
            ec = eigs[s, k][~filled[s, k]]
            if len(ev) and len(ec):
                dg = min(dg, ec.min() - ev.max())
    return BandEdges(
        vbm=vbm, cbm=cbm, gap=gap, direct=bool(vi[1] == ci[1]) and gap > 0,
        vbm_k=int(vi[1]), cbm_k=int(ci[1]), vbm_band=int(vi[2]), cbm_band=int(ci[2]),
        vbm_spin=int(vi[0]), cbm_spin=int(ci[0]), direct_gap=float(max(0.0, dg)),
    )


def cartesian(kfrac: np.ndarray, cell: np.ndarray) -> np.ndarray:
    """Fractional k-points to Cartesian (1/A, including 2*pi)."""
    rec = 2 * np.pi * np.linalg.inv(np.asarray(cell, float)).T
    return np.asarray(kfrac, float) @ rec


def fit_curvature(dk: np.ndarray, energies: np.ndarray) -> float:
    """Least-squares ``c`` in ``E = E0 + c dk^2`` (distance ``dk`` in 1/A)."""
    A = np.vstack([np.ones_like(dk), dk**2]).T
    (_, c), *_ = np.linalg.lstsq(A, energies, rcond=None)
    return float(c)


@dataclass
class EffectiveMass:
    carrier: str
    """``electron`` or ``hole``."""
    directions: list[dict] = field(default_factory=list)
    """One entry per path direction leaving the extremum: segment, label, mass (m_e)."""

    @property
    def masses(self) -> np.ndarray:
        return np.array([d["mass"] for d in self.directions if np.isfinite(d["mass"]) and d["mass"] > 0])

    @property
    def lightest(self) -> float:
        m = self.masses
        return float(m.min()) if len(m) else float("nan")

    @property
    def harmonic_mean(self) -> float:
        """Harmonic mean of directional masses: the conductivity-mass average."""
        m = self.masses
        return float(len(m) / (1.0 / m).sum()) if len(m) else float("nan")

    def to_dict(self) -> dict:
        return {"carrier": self.carrier, "directions": self.directions,
                "lightest": self.lightest, "harmonic_mean": self.harmonic_mean}


def effective_masses(
    kfrac: np.ndarray,
    cell: np.ndarray,
    eigs: np.ndarray,
    edges: BandEdges,
    segments: list[dict],
    npoints: int = 3,
) -> dict[str, EffectiveMass]:
    """Directional effective masses of holes (at the VBM) and electrons (at the CBM).

    ``segments`` describe straight path pieces as ``{"start": i, "stop": j,
    "label": "G-X"}`` (inclusive k-point indices into ``kfrac``). Every segment
    that contains the extremum gives one or two directions; the parabola is fit to
    the extremum and the next ``npoints`` points along each direction.
    """
    eigs = np.asarray(eigs, float)
    if eigs.ndim == 2:
        eigs = eigs[None]
    kc = cartesian(kfrac, cell)
    out = {}
    for carrier, k0, band, spin, sign in (
        ("hole", edges.vbm_k, edges.vbm_band, edges.vbm_spin, -1.0),
        ("electron", edges.cbm_k, edges.cbm_band, edges.cbm_spin, 1.0),
    ):
        em = EffectiveMass(carrier)
        e = eigs[spin, :, band]
        for seg in segments:
            a, b = int(seg["start"]), int(seg["stop"])
            # the extremum may also sit on a segment end that equals it in k
            hits = [i for i in range(a, b + 1) if np.allclose(kc[i], kc[k0], atol=1e-6)]
            for i0 in hits:
                for step in (+1, -1):
                    idx = [i0 + step * n for n in range(npoints + 1)]
                    if min(idx) < a or max(idx) > b:
                        continue
                    dk = np.linalg.norm(kc[idx] - kc[i0], axis=1)
                    c = fit_curvature(dk, e[idx])
                    mass = sign * HBAR2_OVER_2ME / c if c != 0 else float("inf")
                    em.directions.append(
                        {"segment": seg.get("label", f"{a}-{b}"), "direction": step, "mass": float(mass),
                         "curvature": c}
                    )
        out[carrier] = em
    return out
