"""Turn finished bundle jobs into results: gaps, band edges vs vacuum, effective masses."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np
from ase.io import read

from .bands import band_edges, effective_masses
from .edges import TASKS, task_score
from .model import regression_metrics
from .vasp import read_eigenval, read_locpot, vacuum_level


def _gap_from_dir(d: Path, mesh_only: bool = True):
    ev = read_eigenval(d / "EIGENVAL")
    occ = ev.occ
    mesh = ev.weights > 0
    if np.isnan(occ).any() or (not mesh.all() and occ[:, ~mesh].max(initial=0) == 0):
        # zero-weight points may carry no occupations: fill bands by the mesh count
        nfill = (np.nan_to_num(occ[:, mesh]) > 0.5 * np.nanmax(occ[:, mesh])).sum(axis=2)
        nb = int(np.round(np.median(nfill)))
        occ = np.zeros_like(ev.eigs)
        occ[:, :, :nb] = 1.0 if ev.eigs.shape[0] == 2 else 2.0
    edges_all = band_edges(ev.eigs, occ)
    edges_mesh = band_edges(ev.eigs, occ, kmask=mesh) if mesh_only else edges_all
    return ev, occ, mesh, edges_all, edges_mesh


def _masses(d: Path, res: dict, ev, occ, mesh, e_all, hse: Path) -> None:
    """Effective masses from the hybrid band path if present, else from 03_pbe_bands."""
    path_file = d / "path.json"
    if not path_file.exists() or e_all.gap <= 0:
        return
    info = json.loads(path_file.read_text())
    if not info["segments"]:
        return
    if (~mesh).any():
        src, kpts, eigs, o, offset, kmask = "hse06", ev.kpts, ev.eigs, occ, int(mesh.sum()), ~mesh
    elif (d / "03_pbe_bands" / "EIGENVAL").exists():
        pb = read_eigenval(d / "03_pbe_bands" / "EIGENVAL")
        # non-SCF occupations can be unreliable; fill the same number of bands as the hybrid run
        nfill = int((occ[:, mesh][0, 0] > 0.5 * occ.max()).sum())
        o = np.zeros_like(pb.eigs)
        o[:, :, :nfill] = occ.max()
        src, kpts, eigs, offset, kmask = "pbe", pb.kpts, pb.eigs, 0, None
    else:
        return
    segs = [{**s, "start": s["start"] + offset, "stop": s["stop"] + offset} for s in info["segments"]]
    poscar = hse / "POSCAR" if (hse / "POSCAR").exists() else d / "01_pbe" / "POSCAR"
    atoms = read(poscar, format="vasp") if poscar.exists() else read(d / "structure.cif")
    pe = band_edges(eigs, o, kmask=kmask)
    m = effective_masses(kpts, atoms.cell.array, eigs, pe, segs)
    res.update(
        mass_source=src,
        hole_mass=m["hole"].lightest, hole_mass_avg=m["hole"].harmonic_mean,
        electron_mass=m["electron"].lightest, electron_mass_avg=m["electron"].harmonic_mean,
    )
    (d / "effective_masses.json").write_text(
        json.dumps({"source": src, **{k: v.to_dict() for k, v in m.items()}}, indent=1)
    )


def _parse_atk_job(d: Path, res: dict) -> dict:
    """QuantumATK job folder (:mod:`framegap.atk`): gaps from ``atk_result.json``."""
    def load(step):
        p = d / step / "atk_result.json"
        return json.loads(p.read_text()) if p.exists() else None

    pbe, hse = load("atk_pbe"), load("atk_hse")
    if pbe and pbe.get("band_gap_ev") is not None:
        res.update(pbe_gap=pbe["band_gap_ev"], status="pbe_only")
    if hse and hse.get("converged") and hse.get("band_gap_ev") is not None:
        res.update(status="done", functional="hse06", engine="atk-lcao",
                   hse_gap=hse["band_gap_ev"], vbm=hse.get("vbm_ev"), cbm=hse.get("cbm_ev"),
                   edges_reference="fermi")
    elif hse:
        res["notes"] = "; ".join(hse.get("messages", []))
    (d / "result.json").write_text(json.dumps(res, indent=1, default=float))
    return res


def parse_job(job: str | Path, pH: float = 7.0) -> dict:
    """Parse one job folder written by :func:`framegap.bundle.write_job` or
    :func:`framegap.atk.write_atk_job`."""
    d = Path(job)
    meta = json.loads((d / "meta.json").read_text()) if (d / "meta.json").exists() else {"name": d.name}
    res: dict = {"name": meta.get("name", d.name), "directory": d.name, "status": "missing"}
    if (d / "atk_hse").is_dir():
        return _parse_atk_job(d, res)
    if (d / "01_pbe" / "EIGENVAL").exists():
        _, _, _, e_all, _ = _gap_from_dir(d / "01_pbe")
        res["pbe_gap"] = e_all.gap
        res["status"] = "pbe_only"
    hse = d / "02_hse"
    if not (hse / "EIGENVAL").exists():
        return res
    ev, occ, mesh, e_all, e_mesh = _gap_from_dir(hse)
    res.update(status="done", functional=meta.get("functional", "hse06"),
               hse_gap=e_all.gap, hse_gap_mesh=e_mesh.gap, direct=e_all.direct, direct_gap=e_all.direct_gap,
               vbm=e_all.vbm, cbm=e_all.cbm)
    if (hse / "LOCPOT").exists():
        atoms, grid = read_locpot(hse / "LOCPOT")
        vac = vacuum_level(atoms, grid)
        res.update(vacuum=vac.energy, vacuum_spread=vac.spread, pore_radius=vac.pore_radius,
                   vacuum_reliable=vac.reliable, vbm_vs_vacuum=e_all.vbm - vac.energy,
                   cbm_vs_vacuum=e_all.cbm - vac.energy)
        if e_all.gap > 0:
            for task in TASKS:
                res[f"align_{task}"] = task_score(res["vbm_vs_vacuum"], res["cbm_vs_vacuum"], task, pH)
    _masses(d, res, ev, occ, mesh, e_all, hse)
    (d / "result.json").write_text(json.dumps(res, indent=1, default=float))
    return res


def collect(bundle: str | Path, out: str | Path | None = None, pH: float = 7.0) -> list[dict]:
    """Parse every job of a bundle; optionally write a CSV."""
    b = Path(bundle)
    jobs = json.loads((b / "manifest.json").read_text())["jobs"]
    rows = []
    for j in jobs:
        r = parse_job(b / j["directory"], pH)
        for k in ("ml_gap", "ml_gap_std", "rank_conductor", "rank_photocatalyst", "rank_support"):
            if k in j:
                r[k] = j[k]
        rows.append(r)
    if out:
        write_csv(rows, out)
    return rows


def write_csv(rows: list[dict], path: str | Path) -> Path:
    keys: list[str] = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    p = Path(path)
    with open(p, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in keys})
    return p


def read_csv(path: str | Path) -> list[dict]:
    """Read a CSV into a list of dicts; ``.gz`` files are decompressed on the fly."""
    if str(path).endswith(".gz"):
        import gzip

        with gzip.open(path, "rt", newline="") as fh:
            return list(csv.DictReader(fh))
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def _f(x) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return math.nan


def compare(screen_rows: list[dict], hse_rows: list[dict], pred_key: str = "ml_gap",
            ref_key: str = "hse_gap") -> dict:
    """ML-vs-HSE agreement on the checked set: MAE, RMSE, R^2, Spearman and Kendall."""
    pred = {r["name"]: _f(r.get(pred_key)) for r in screen_rows}
    pairs = [(pred[r["name"]], _f(r.get(ref_key))) for r in hse_rows if r.get("name") in pred]
    pairs = [(p, y) for p, y in pairs if not (math.isnan(p) or math.isnan(y))]
    if not pairs:
        return {"n": 0}
    p, y = zip(*pairs)
    return regression_metrics(y, p)
