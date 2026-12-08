"""Training and screening datasets: where to get them and how to read them.

==================  ==========================================================  =========
Dataset             Source                                                      License
==================  ==========================================================  =========
QMOF                figshare article 13147324 (Rosen et al., Matter 2021;       CC BY 4.0
                    npj Comput. Mater. 2022)
CURATED COFs        github.com/danieleongari/CURATED-COFs (Ongari et al.,       MIT
                    ACS Cent. Sci. 2019)
CoRE MOF 2024       Zenodo record 15055758 (CoRE MOF 2024 team)                 see record
==================  ==========================================================  =========

The ``fetch_*`` helpers download into a folder you choose. They need direct
access to figshare / Zenodo / GitHub; on a restricted network, download the
files in a browser and point the readers at the folder.
"""

from __future__ import annotations

import csv
import json
import shutil
import subprocess
import urllib.request
import zipfile
from pathlib import Path

QMOF_FIGSHARE_ARTICLE = 13147324
CORE_MOF_2024_ZENODO = 15055758
CURATED_COFS_GIT = "https://github.com/danieleongari/CURATED-COFs"

#: QMOF band-gap columns (qmof.csv). ``hse06_10hf`` is HSE06 with 10 % exchange (HSE06*).
QMOF_TARGETS = {
    "pbe": "outputs.pbe.bandgap",
    "hle17": "outputs.hle17.bandgap",
    "hse06": "outputs.hse06.bandgap",
    "hse06*": "outputs.hse06_10hf.bandgap",
}


def _download(url: str, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "framegap-data-fetch"})
    with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as fh:
        shutil.copyfileobj(r, fh, length=1 << 20)
    return dest


def fetch_qmof(dest: str | Path, extract: bool = True, name_prefix: str = "qmof_database") -> Path:
    """Download the QMOF database archive from figshare into ``dest``.

    Only files whose name starts with ``name_prefix`` are fetched (the article
    also holds other large archives FrameGap does not need).
    """
    dest = Path(dest)
    api = f"https://api.figshare.com/v2/articles/{QMOF_FIGSHARE_ARTICLE}"
    with urllib.request.urlopen(api, timeout=60) as r:
        files = json.load(r)["files"]
    wanted = [f for f in files if f["name"].startswith(name_prefix) and f["name"].endswith(".zip")]
    if not wanted:
        names = ", ".join(f["name"] for f in files)
        raise FileNotFoundError(f"no {name_prefix}*.zip in the figshare article (files: {names})")
    for f in wanted:
        print(f"downloading {f['name']} ({f['size'] / 1e9:.2f} GB)", flush=True)
        z = _download(f["download_url"], dest / f["name"])
        if extract:
            with zipfile.ZipFile(z) as zf:
                zf.extractall(dest)
    return dest


def fetch_core_mof_2024(dest: str | Path, record: int = CORE_MOF_2024_ZENODO) -> Path:
    """Download every file of the CoRE MOF 2024 Zenodo record into ``dest``."""
    dest = Path(dest)
    with urllib.request.urlopen(f"https://zenodo.org/api/records/{record}", timeout=60) as r:
        files = json.load(r)["files"]
    for f in files:
        p = _download(f["links"]["self"], dest / f["key"])
        if p.suffix == ".zip":
            with zipfile.ZipFile(p) as zf:
                zf.extractall(dest)
    return dest


def fetch_curated_cofs(dest: str | Path) -> Path:
    """Shallow git clone of the CURATED COFs repository."""
    dest = Path(dest)
    if not (dest / "cifs").exists():
        subprocess.run(["git", "clone", "--depth", "1", CURATED_COFS_GIT, str(dest)], check=True)
    return dest


# --------------------------------------------------------------------------- readers


def find_file(root: str | Path, name: str) -> Path:
    hits = sorted(Path(root).rglob(name))
    if not hits:
        raise FileNotFoundError(f"{name} not found under {root}")
    return hits[0]


def qmof_labels(root: str | Path, target: str = "hse06") -> dict[str, float]:
    """``{qmof_id: band gap}`` from qmof.csv; entries without the target are skipped."""
    col = QMOF_TARGETS.get(target, target)
    out = {}
    with open(find_file(root, "qmof.csv"), newline="") as fh:
        for row in csv.DictReader(fh):
            qid = row.get("qmof_id") or row.get("info.qmof_id") or row.get("name")
            v = row.get(col, "")
            if qid and v not in ("", "nan", "NaN", None):
                out[qid] = float(v)
    return out


def qmof_structure_dir(root: str | Path) -> Path:
    """Folder holding the relaxed QMOF CIFs (``relaxed_structures``), extracting it if zipped."""
    root = Path(root)
    for d in root.rglob("relaxed_structures"):
        if d.is_dir():
            return d
    z = sorted(root.rglob("relaxed_structures*.zip"))
    if z:
        with zipfile.ZipFile(z[0]) as zf:
            zf.extractall(z[0].parent)
        return qmof_structure_dir(root)
    raise FileNotFoundError(f"no relaxed_structures folder under {root}")


def curated_cofs_table(root: str | Path) -> dict[str, dict]:
    """Metadata from cof-frameworks.csv keyed by CURATED COF id."""
    with open(Path(root) / "cof-frameworks.csv", newline="") as fh:
        return {r["CURATED-COFs ID"]: r for r in csv.DictReader(fh)}


def labels_from_csv(path: str | Path, id_col: str, label_col: str) -> dict[str, float]:
    """Generic ``{id: value}`` reader for your own computed gaps."""
    out = {}
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            v = row.get(label_col, "")
            if v not in ("", "nan", "NaN", None):
                out[row[id_col]] = float(v)
    return out
