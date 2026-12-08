"""Screen a folder of frameworks: checks, pathways, descriptors, ML gaps and rankings."""

from __future__ import annotations

import math
import time
import traceback
from pathlib import Path

import numpy as np
from joblib import Parallel, delayed

from .features import FEATURE_NAMES, feature_matrix, featurize
from .graph import build_graph
from .model import GapModel
from .pathway import classify_pathway
from .rank import RankingWeights, rank
from .structure import check_structure, iter_structure_files, read_structure


def _anchor_sites(atoms) -> int | None:
    """Number of distinct metal-anchoring pockets (N4, N2, open metal sites), via reticore.sites."""
    from reticore.sites import find_sites, unique_sites

    try:
        return len(unique_sites(atoms, find_sites(atoms)))
    except (ValueError, IndexError, np.linalg.LinAlgError):
        return None


def process_structure(path: str | Path, with_sites: bool = True) -> dict:
    """Read, check, classify and featurize one structure. Errors are recorded, not raised."""
    p = Path(path)
    row: dict = {"name": p.stem, "file": p.name}
    t0 = time.perf_counter()
    try:
        atoms = read_structure(p)
        chk = check_structure(atoms)
        row.update(formula=chk.formula, natoms=chk.natoms, check_ok=chk.ok,
                   check_notes="; ".join(chk.problems + chk.warnings), sha256=atoms.info.get("sha256", ""))
        graph = build_graph(atoms)
        pw = classify_pathway(atoms, graph)
        row.update(
            pathway=pw.pathway, pathway_labels="+".join(pw.labels), dimensionality=pw.dimensionality_label,
            overall_dim=pw.overall_dim, through_bond_dim=pw.through_bond_dim, stacking_dim=pw.stacking_dim,
            metal_chain_dim=pw.metal_chain_dim, dpi_metals=pw.dpi_metals,
            stacking_distance=pw.stacking_distance if pw.stacking_distance is not None else "",
        )
        if with_sites:
            n = _anchor_sites(atoms)
            if n is not None:
                row["n_anchor_sites"] = n
        row.update(featurize(atoms, graph, pw))
        row["error"] = ""
    except Exception as exc:  # keep screening the rest
        row["error"] = f"{type(exc).__name__}: {exc}"
        row["traceback"] = traceback.format_exc(limit=3)
    row["seconds"] = round(time.perf_counter() - t0, 2)
    return row


def featurize_files(files: list[Path], n_jobs: int = -1, with_sites: bool = True, verbose: int = 0) -> list[dict]:
    return Parallel(n_jobs=n_jobs, verbose=verbose)(delayed(process_structure)(f, with_sites) for f in files)


def predict_rows(rows: list[dict], model: GapModel) -> list[dict]:
    """Add ``ml_gap`` and ``ml_gap_std`` to rows that were featurized without error."""
    ok = [r for r in rows if not r.get("error") and all(k in r for k in FEATURE_NAMES)]
    if not ok:
        return rows
    mu, sd = model.predict(feature_matrix(ok))
    for r, m, s in zip(ok, mu, sd):
        r["ml_gap"], r["ml_gap_std"] = float(m), float(s)
    return rows


def screen_folder(
    folder: str | Path,
    model: GapModel | None = None,
    n_jobs: int = -1,
    weights: RankingWeights | None = None,
    with_sites: bool = True,
    limit: int | None = None,
) -> list[dict]:
    """Full screen of a folder. Without a model, rows get pathways and descriptors only."""
    files = iter_structure_files(folder)
    if limit:
        files = files[:limit]
    rows = featurize_files(files, n_jobs, with_sites)
    if model is not None:
        predict_rows(rows, model)
        rank([r for r in rows if not math.isnan(float(r.get("ml_gap", math.nan)))], weights)
    return rows
