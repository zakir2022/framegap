"""Turn the raw `framegap featurize` output into the two committed screen files.

    python postprocess_screen.py raw_features.csv CURATED-COFs/cof-frameworks.csv cof_screen/

Drops the run-time column (``seconds``), adds the CURATED COF names, and writes
``curated_cofs_features.csv`` (all descriptors) and ``curated_cofs_pathways.csv``
(pathway summary only). Both are sorted by CURATED COF ID, so reruns give identical files.
"""

import csv
import sys
from pathlib import Path

PATHWAY_COLS = ["name", "cof_name", "formula", "natoms", "pathway", "pathway_labels", "dimensionality",
                "through_bond_dim", "stacking_dim", "metal_chain_dim", "dpi_metals", "conjugated_fraction",
                "log_largest_conjugated_unit", "stacking_distance", "n_anchor_sites", "check_ok", "check_notes",
                "sha256"]


def main(raw: str, meta_csv: str, out: str) -> None:
    names = {}
    with open(meta_csv, newline="") as fh:
        for r in csv.DictReader(fh):
            names.setdefault(r["CURATED-COFs ID"], r["Name"])
    with open(raw, newline="") as fh:
        rows = sorted(csv.DictReader(fh), key=lambda r: r["name"])
    for r in rows:
        r.pop("seconds", None)
        r.pop("traceback", None)
        r["cof_name"] = names.get(r["name"], "")
    keys = ["name", "cof_name"] + [k for k in rows[0] if k not in ("name", "cof_name")]
    o = Path(out)
    o.mkdir(parents=True, exist_ok=True)
    for fname, cols in (("curated_cofs_features.csv", keys), ("curated_cofs_pathways.csv", PATHWAY_COLS)):
        with open(o / fname, "w", newline="") as fh:
            w = csv.DictWriter(fh, cols, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main(*sys.argv[1:4])
