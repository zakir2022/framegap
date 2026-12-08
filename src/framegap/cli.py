"""Command-line interface.

Typical workflow::

    framegap featurize qmof/relaxed_structures -o qmof_features.csv
    framegap train qmof_features.csv --qmof qmof/ --target hse06 -o gap_model.joblib
    framegap screen CURATED-COFs/cifs --model gap_model.joblib -o screen.csv
    framegap bundle screen.csv --structures CURATED-COFs/cifs -n 75 -o hse_bundle
    # ... run hse_bundle/submit_all.sh on the cluster ...
    framegap collect hse_bundle -o hse_results.csv
    framegap compare screen.csv hse_results.csv
    framegap rerank screen.csv hse_results.csv -o screen_final.csv
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from . import __version__


def _rows_with_features(path):
    from .features import FEATURE_NAMES
    from .parse import read_csv

    rows = read_csv(path)
    for r in rows:
        for k in FEATURE_NAMES:
            if k in r:
                try:
                    r[k] = float(r[k])
                except ValueError:
                    r[k] = math.nan
    return [r for r in rows if not r.get("error")]


def _check(a):
    from .structure import check_structure, read_structure

    bad = 0
    for f in a.structures:
        c = check_structure(read_structure(f))
        notes = "; ".join(c.problems + c.warnings) or "ok"
        bad += not c.ok
        print(f"{Path(f).name}: {c.formula}, {c.natoms} atoms: {notes}")
    return 1 if bad else 0


def _pathway(a):
    from .pathway import classify_pathway
    from .structure import read_structure

    out = {}
    for f in a.structures:
        r = classify_pathway(read_structure(f))
        out[Path(f).stem] = r.to_dict()
        if not a.json:
            lab = "+".join(r.labels) or "none"
            print(f"{Path(f).stem}: {r.pathway} ({r.dimensionality_label}); networks: {lab}; "
                  f"through-bond {r.through_bond_dim}D, with stacking {r.stacking_dim}D, "
                  f"metal chains {r.metal_chain_dim}D")
    if a.json:
        print(json.dumps(out, indent=1))
    return 0


def _featurize(a):
    from .parse import write_csv
    from .screen import featurize_files
    from .structure import iter_structure_files

    files = iter_structure_files(a.folder)[: a.limit or None]
    rows = featurize_files(files, a.jobs, not a.no_sites, verbose=5)
    write_csv(rows, a.output)
    nerr = sum(1 for r in rows if r.get("error"))
    print(f"featurized {len(rows) - nerr}/{len(rows)} structures -> {a.output}")
    return 0


def _labels(a):
    from .datasets import labels_from_csv, qmof_labels

    if a.qmof:
        return qmof_labels(a.qmof, a.target)
    if not (a.labels and a.label_col):
        sys.exit("give --qmof DIR, or --labels CSV with --label-col (and --id-col)")
    return labels_from_csv(a.labels, a.id_col, a.label_col)


def _xy(rows, labels):
    from .features import feature_matrix

    keep = [r for r in rows if r["name"] in labels]
    return feature_matrix(keep), [labels[r["name"]] for r in keep]


def _train(a):
    from .model import GapModel

    X, y = _xy(_rows_with_features(a.features), _labels(a))
    if len(y) < 10:
        sys.exit(f"only {len(y)} labelled structures matched; check ids")
    m = GapModel(n_members=a.members, seed=a.seed, target=a.target or a.label_col)
    if a.cv:
        cv = m.cross_validate(X, y, n_splits=a.cv)
        print(json.dumps({k: v for k, v in cv.items() if not k.startswith("y_")}, indent=1))
        Path(a.output).with_suffix(".cv.json").write_text(json.dumps(cv))
    m.fit(X, y, label=f"train({a.target or a.label_col})")
    m.save(a.output)
    print(f"trained on {len(y)} structures -> {a.output}")
    return 0


def _finetune(a):
    from .model import GapModel

    m = GapModel.load(a.model)
    X, y = _xy(_rows_with_features(a.features), _labels(a))
    m.finetune(X, y, weight=a.weight)
    m.save(a.output or a.model)
    print(f"fine-tuned with {len(y)} structures (weight {a.weight}) -> {a.output or a.model}")
    return 0


def _screen(a):
    from .features import FEATURE_NAMES
    from .model import GapModel
    from .parse import write_csv
    from .rank import RankingWeights, rank
    from .screen import predict_rows, screen_folder

    model = GapModel.load(a.model) if a.model else None
    w = RankingWeights(explore=not a.exploit, kappa=a.kappa, photo_task=a.photo_task)
    if Path(a.source).is_dir():
        rows = screen_folder(a.source, None, a.jobs, w, not a.no_sites, a.limit)
    else:
        rows = _rows_with_features(a.source)
    if model:
        predict_rows(rows, model)
        rank([r for r in rows if "ml_gap" in r], w)
    keys_first = ["name", "formula", "natoms", "ml_gap", "ml_gap_std", "pathway", "dimensionality",
                  "score_conductor", "rank_conductor", "score_photocatalyst", "rank_photocatalyst",
                  "score_support", "rank_support"]
    rows = [{**{k: r.get(k, "") for k in keys_first}, **r} for r in rows]
    if a.compact:
        rows = [{k: v for k, v in r.items() if k not in FEATURE_NAMES} for r in rows]
    write_csv(rows, a.output)
    print(f"screened {len(rows)} structures -> {a.output}")
    return 0


def _bundle(a):
    from .bundle import ClusterConfig, write_bundle
    from .parse import read_csv
    from .rank import select_for_hse
    from .structure import iter_structure_files, read_structure

    rows = read_csv(a.screen)
    if a.names:
        picked = [r for r in rows if r["name"] in set(a.names)]
    else:
        done = read_csv(a.done) if getattr(a, "done", None) else None
        picked = select_for_hse([r for r in rows if r.get("rank_conductor")], a.n,
                                explore_fraction=a.explore, done=done)
    files = {p.stem: p for p in iter_structure_files(a.structures)}
    entries = []
    for r in picked:
        if r["name"] not in files:
            print(f"warning: no structure file for {r['name']}", file=sys.stderr)
            continue
        meta = {k: r[k] for k in ("ml_gap", "ml_gap_std", "rank_conductor", "rank_photocatalyst",
                                  "rank_support", "selected_for", "pathway", "dimensionality") if r.get(k)}
        entries.append((r["name"], read_structure(files[r["name"]]), meta))
    cluster = ClusterConfig.from_json(a.cluster) if a.cluster else None
    hb = {"auto": "auto", "yes": True, "no": False}[a.hse_bands]
    out = write_bundle(entries, a.output, a.functional, a.relax, not a.no_bands, a.kdensity, cluster, hb,
                       primitive=a.primitive)
    total = json.loads((out / "manifest.json").read_text())["estimated_core_hours_total"]
    print(f"wrote {len(entries)} jobs -> {out} (rough estimate {total:,.0f} core-hours)")
    return 0


def _bundle_atk(a):
    from .atk import AtkClusterConfig, atk_bundle_from_vasp

    cluster = AtkClusterConfig.from_json(a.cluster) if a.cluster else None
    out = atk_bundle_from_vasp(a.vasp_bundle, a.output, cluster, a.tier1_max_atoms, a.relax)
    n = len(json.loads((out / "manifest.json").read_text())["jobs"])
    print(f"wrote {n} QuantumATK jobs -> {out}")
    return 0


def _parse(a):
    from .parse import parse_job

    print(json.dumps(parse_job(a.job, a.ph), indent=1, default=float))
    return 0


def _collect(a):
    from .parse import collect

    rows = collect(a.bundle, a.output, a.ph)
    done = sum(r["status"] == "done" for r in rows)
    print(f"{done}/{len(rows)} jobs finished -> {a.output}")
    return 0


def _calibrate(a):
    from .features import feature_matrix
    from .model import GapModel
    from .parse import read_csv

    model = GapModel.load(a.model)
    rows = {r["name"]: r for r in read_csv(a.screen)}
    pairs = [(rows[h["name"]], float(h[a.ref_key])) for h in read_csv(a.hse)
             if h.get("name") in rows and h.get(a.ref_key) not in ("", None)]
    if len(pairs) < 3:
        print("need at least 3 structures with reference gaps", file=sys.stderr)
        return 1
    X = feature_matrix([r for r, _ in pairs])
    res = model.calibrate(X, [y for _, y in pairs])
    model.save(a.output or a.model)
    print(json.dumps(res, indent=1))
    return 0


def _compare(a):
    from .parse import compare, read_csv

    res = compare(read_csv(a.screen), read_csv(a.hse), a.pred_key, a.ref_key)
    print(json.dumps(res, indent=1))
    return 0


def _rerank(a):
    from .parse import read_csv, write_csv
    from .rank import RankingWeights, rank

    rows = read_csv(a.screen)
    hse = {r["name"]: r for r in read_csv(a.hse) if r.get("status") == "done"}
    fields = ("hse_gap", "pbe_gap", "vbm_vs_vacuum", "cbm_vs_vacuum", "vacuum_reliable", "hole_mass",
              "hole_mass_avg", "electron_mass", "electron_mass_avg", "direct")
    for r in rows:
        h = hse.get(r["name"])
        if h:
            r.update({k: h[k] for k in h if k in fields or k.startswith("align_")})
    w = RankingWeights(explore=False, photo_task=a.photo_task)
    rank([r for r in rows if r.get("ml_gap") not in ("", None) or r.get("hse_gap") not in ("", None)], w)
    write_csv(rows, a.output)
    print(f"merged {len(hse)} HSE06 results into {len(rows)} rows -> {a.output}")
    return 0


def _edges(a):
    from .edges import align, to_nhe

    print(f"VBM {a.vbm:.2f} eV ({to_nhe(a.vbm):+.2f} V vs NHE), CBM {a.cbm:.2f} eV "
          f"({to_nhe(a.cbm):+.2f} V vs NHE), gap {a.cbm - a.vbm:.2f} eV, pH {a.ph:g}")
    for name, al in align(a.vbm, a.cbm, a.ph).items():
        ok = "yes" if al.feasible else "no "
        print(f"  {name:10s} {al.kind:9s} level {al.level:6.2f} eV  driving force {al.driving_force:+.2f} eV  {ok}")
    return 0


def _fetch(a):
    from . import datasets as data

    fn = {"qmof": data.fetch_qmof, "core-mof-2024": data.fetch_core_mof_2024,
          "curated-cofs": data.fetch_curated_cofs}[a.dataset]
    try:
        out = fn(a.dest)
    except Exception as exc:
        sys.exit(f"download failed ({exc}). Download manually; see the data page of the manual.")
    print(f"{a.dataset} -> {out}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="framegap", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--version", action="version", version=f"framegap {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("check", help="sanity-check structure files")
    s.add_argument("structures", nargs="+")
    s.set_defaults(func=_check)

    s = sub.add_parser("pathway", help="classify the conduction pathway of structures")
    s.add_argument("structures", nargs="+")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=_pathway)

    s = sub.add_parser("featurize", help="descriptors and pathways for a folder of structures")
    s.add_argument("folder")
    s.add_argument("-o", "--output", default="features.csv")
    s.add_argument("-j", "--jobs", type=int, default=-1)
    s.add_argument("--limit", type=int)
    s.add_argument("--no-sites", action="store_true", help="skip anchoring-site counts (reticore.sites)")
    s.set_defaults(func=_featurize)

    def label_args(s):
        s.add_argument("--qmof", help="QMOF folder (with qmof.csv)")
        s.add_argument("--target", default=None, help="QMOF target: pbe, hse06, hse06*, hle17")
        s.add_argument("--labels", help="CSV with your own gaps")
        s.add_argument("--id-col", default="name")
        s.add_argument("--label-col")

    s = sub.add_parser("train", help="train the band-gap model")
    s.add_argument("features")
    label_args(s)
    s.add_argument("-o", "--output", default="gap_model.joblib")
    s.add_argument("--members", type=int, default=10)
    s.add_argument("--seed", type=int, default=0)
    s.add_argument("--cv", type=int, default=0, help="k-fold cross-validation before the final fit")
    s.set_defaults(func=_train)

    s = sub.add_parser("finetune", help="fine-tune a trained model on new labelled structures")
    s.add_argument("model")
    s.add_argument("features")
    label_args(s)
    s.add_argument("--weight", type=float, default=5.0)
    s.add_argument("-o", "--output")
    s.set_defaults(func=_finetune)

    s = sub.add_parser("screen", help="predict gaps and rank a folder (or a features CSV)")
    s.add_argument("source", help="folder of structures or a CSV from 'featurize'")
    s.add_argument("--model")
    s.add_argument("-o", "--output", default="screen.csv")
    s.add_argument("-j", "--jobs", type=int, default=-1)
    s.add_argument("--limit", type=int)
    s.add_argument("--no-sites", action="store_true")
    s.add_argument("--exploit", action="store_true", help="rank on mean gaps, not optimistic bounds")
    s.add_argument("--kappa", type=float, default=1.0)
    s.add_argument("--photo-task", default="water_splitting")
    s.add_argument("--compact", action="store_true", help="leave descriptor columns out of the CSV")
    s.set_defaults(func=_screen)

    s = sub.add_parser("bundle", help="write HSE06 job bundles for the top hits")
    s.add_argument("screen", help="CSV from 'screen'")
    s.add_argument("--structures", required=True, help="folder with the structure files")
    s.add_argument("-n", type=int, default=75, help="number of structures (round-robin over tasks)")
    s.add_argument("--names", nargs="+", help="explicit structure names instead of the top n")
    s.add_argument("-o", "--output", default="hse_bundle")
    s.add_argument("--functional", default="hse06", choices=["hse06", "hse06*"])
    s.add_argument("--relax", action="store_true", help="add a PBE-D3 relaxation step")
    s.add_argument("--no-bands", action="store_true", help="skip band paths (no effective masses)")
    s.add_argument("--hse-bands", default="auto", choices=["auto", "yes", "no"],
                   help="also put the band path in the hybrid run (auto: cells of up to 60 atoms)")
    s.add_argument("--primitive", action="store_true",
                   help="reduce each structure to its primitive cell first (needs spglib)")
    s.add_argument("--kdensity", type=float, default=20.0)
    s.add_argument("--cluster", help="JSON with scheduler settings (see ClusterConfig)")
    s.add_argument("--explore", type=float, default=0.0,
                   help="share of the n checks given to the most uncertain, diverse structures "
                        "(improves the next model; e.g. 0.2)")
    s.add_argument("--done", help="CSV of structures already computed (kept away from exploration)")
    s.set_defaults(func=_bundle)

    s = sub.add_parser("bundle-atk", help="QuantumATK (LCAO HSE06) version of a VASP bundle")
    s.add_argument("vasp_bundle", help="folder written by 'framegap bundle'")
    s.add_argument("-o", "--output", default="atk_bundle")
    s.add_argument("--relax", action="store_true", help="add a PBE-D3 cell relaxation step")
    s.add_argument("--tier1-max-atoms", type=int, default=220,
                   help="cells up to this size are tier 1 (submitted first)")
    s.add_argument("--cluster", help="JSON with scheduler settings (see AtkClusterConfig)")
    s.set_defaults(func=_bundle_atk)

    s = sub.add_parser("parse", help="parse one finished job folder")
    s.add_argument("job")
    s.add_argument("--ph", type=float, default=7.0)
    s.set_defaults(func=_parse)

    s = sub.add_parser("collect", help="parse every job of a bundle into a CSV")
    s.add_argument("bundle")
    s.add_argument("-o", "--output", default="hse_results.csv")
    s.add_argument("--ph", type=float, default=7.0)
    s.set_defaults(func=_collect)

    s = sub.add_parser("calibrate",
                       help="scale the model's error bars to match new HSE06 results")
    s.add_argument("model")
    s.add_argument("screen", help="screen or features CSV with descriptor columns")
    s.add_argument("hse", help="CSV with name and reference gaps (from 'collect')")
    s.add_argument("--ref-key", default="hse_gap")
    s.add_argument("-o", "--output", help="write the calibrated model here (default: in place)")
    s.set_defaults(func=_calibrate)

    s = sub.add_parser("compare", help="ML vs HSE: MAE and rank correlation")
    s.add_argument("screen")
    s.add_argument("hse")
    s.add_argument("--pred-key", default="ml_gap")
    s.add_argument("--ref-key", default="hse_gap")
    s.set_defaults(func=_compare)

    s = sub.add_parser("rerank", help="merge HSE06 results into a screen and rank again")
    s.add_argument("screen")
    s.add_argument("hse")
    s.add_argument("-o", "--output", default="screen_final.csv")
    s.add_argument("--photo-task", default="water_splitting")
    s.set_defaults(func=_rerank)

    s = sub.add_parser("edges", help="band alignment for given band edges (eV vs vacuum)")
    s.add_argument("vbm", type=float)
    s.add_argument("cbm", type=float)
    s.add_argument("--ph", type=float, default=7.0)
    s.set_defaults(func=_edges)

    s = sub.add_parser("fetch", help="download a dataset")
    s.add_argument("dataset", choices=["qmof", "core-mof-2024", "curated-cofs"])
    s.add_argument("dest")
    s.set_defaults(func=_fetch)

    a = p.parse_args(argv)
    if a.cmd in ("train", "finetune") and a.qmof and not a.target:
        a.target = "hse06"
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
