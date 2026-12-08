"""QuantumATK version of the HSE06 job bundle (LCAO, through reticore).

QuantumATK's LCAO calculator makes HSE06 affordable for the large cells of
conductive COFs, so it is the cheaper way to check the screen when there is no
VASP licence. Each job folder holds:

``atk_relax/atk.py`` (optional)
    PBE-D3 relaxation of positions and cell.
``atk_pbe/atk.py``
    PBE single point; band gap on the Gamma-centred mesh plus the band path.
``atk_hse/atk.py``
    HSE06 single point on the same (or relaxed) structure; band gap, VBM and
    CBM on the same k-points.

and a ``run.sh`` (SLURM) that runs them in order. Every script writes
``atk_result.json``; :func:`framegap.parse.parse_job` reads them. Band edges
come relative to the Fermi level only (no vacuum alignment), and no effective
masses are computed: use the VASP bundle for those.
"""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from ase import Atoms
from ase.io import read, write

from .bundle import _magmom, _sorted, band_path, kpoint_grid

RUN_HEADER = """#!/bin/bash
#SBATCH --job-name={name}
#SBATCH --nodes={nodes}
#SBATCH --ntasks-per-node={ntasks_per_node}
#SBATCH --time={walltime}
{extra}
# ---- site setup (edit atk_cluster.json or this block) ----
{modules}
ATK_CMD="${{ATK_CMD:-{atk_cmd}}}"
set -uo pipefail
# under SLURM $0 is a spooled copy, so use the submit directory (submit_all.sh cds there)
cd "${{SLURM_SUBMIT_DIR:-$(dirname "$0")}}"
done_ok() {{ grep -q '"converged": true' "$1/atk_result.json" 2>/dev/null; }}
"""


@dataclass
class AtkClusterConfig:
    """Scheduler settings written into every QuantumATK ``run.sh``."""

    nodes: int = 1
    ntasks_per_node: int = 32
    walltime: str = "48:00:00"
    partition: str | None = None
    account: str | None = None
    modules: list[str] = field(default_factory=lambda: ["# module load quantumatk"])
    atk_cmd: str = "mpiexec atkpython"

    @classmethod
    def from_json(cls, path: str | Path) -> AtkClusterConfig:
        return cls(**json.loads(Path(path).read_text()))

    def header(self, name: str) -> str:
        extra = []
        if self.partition:
            extra.append(f"#SBATCH --partition={self.partition}")
        if self.account:
            extra.append(f"#SBATCH --account={self.account}")
        return RUN_HEADER.format(name=name, nodes=self.nodes,
                                 ntasks_per_node=self.ntasks_per_node, walltime=self.walltime,
                                 extra="\n".join(extra), modules="\n".join(self.modules),
                                 atk_cmd=self.atk_cmd)


def write_atk_job(
    atoms: Atoms,
    directory: str | Path,
    name: str | None = None,
    relax: bool = False,
    kdensity: float = 20.0,
    path_density: float = 10.0,
    cluster: AtkClusterConfig | None = None,
    meta: dict | None = None,
) -> dict:
    """Write one structure's QuantumATK job folder and return its manifest entry."""
    from reticore.calc import write_atk

    cluster = cluster or AtkClusterConfig()
    d = Path(directory)
    name = name or atoms.info.get("name", d.name)
    atoms = _sorted(atoms)
    spin, mags = _magmom(atoms)
    kmesh = kpoint_grid(atoms, kdensity)
    kpath, segments = band_path(atoms, path_density)
    d.mkdir(parents=True, exist_ok=True)
    write(d / "structure.cif", atoms)
    (d / "path.json").write_text(json.dumps({"n_path": len(kpath), "segments": segments}, indent=1))
    common = dict(kpts=kmesh, spin=spin, magmoms=mags if spin else None, band_gap=True,
                  gap_kpoints=np.asarray(kpath) if len(kpath) else None)
    steps = []
    src = None
    if relax:
        write_atk(atoms, d / "atk_relax" / "atk.py", kpts=kmesh, spin=spin,
                  magmoms=mags if spin else None, task="cellrelax")
        steps.append("atk_relax")
        src = "../atk_relax/atk_result.json"
    write_atk(atoms, d / "atk_pbe" / "atk.py", task="scf", dispersion=False,
              structure_from=src, **common)
    steps.append("atk_pbe")
    write_atk(atoms, d / "atk_hse" / "atk.py", task="scf", functional="HSE06",
              dispersion=False, structure_from=src, **common)
    steps.append("atk_hse")
    body = cluster.header(name)
    for s in steps:
        body += f'done_ok {s} || (cd {s} && $ATK_CMD atk.py > atk.log 2>&1)\n'
    body += 'done_ok atk_hse && echo "done: $(date)" > FINISHED\n'
    (d / "run.sh").write_text(body)
    (d / "run.sh").chmod(0o755)
    entry = {"name": name, "directory": d.name, "formula": atoms.get_chemical_formula(),
             "natoms": len(atoms), "functional": "hse06", "engine": "atk-lcao",
             "spin_polarised": spin, "kmesh": list(kmesh), "n_path_kpoints": len(kpath),
             "steps": steps, **(meta or {})}
    (d / "meta.json").write_text(json.dumps(entry, indent=1, default=float))
    return entry


README = """QuantumATK HSE06 job bundle: {n} structures (LCAO, PseudoDojo Medium basis).
Converted from the VASP bundle {source} (same structures, k-mesh and band path).

On the server
  1. edit atk_cluster.json and regenerate, or the #SBATCH/module lines in each run.sh
  2. run the smoke tests once: cd smoke && sbatch submit.sh   (minutes)
  3. ./submit_all.sh 1      tier 1: the {n1} cells with up to {max_atoms} atoms
     ./submit_all.sh 2      tier 2: the {n2} larger cells, once tier 1 looks right
  Re-running skips finished jobs (FINISHED marker).

After the runs (anywhere FrameGap is installed)
  framegap collect <this folder> -o atk_results.csv

Gaps, VBM and CBM come from atk_hse/atk_result.json (relative to the Fermi level).
There is no vacuum alignment and no effective mass here; the VASP bundle has both.
"""


def atk_bundle_from_vasp(
    vasp_bundle: str | Path,
    out: str | Path,
    cluster: AtkClusterConfig | None = None,
    tier1_max_atoms: int = 220,
    relax: bool = False,
) -> Path:
    """Write a QuantumATK bundle with the structures of an existing VASP bundle.

    Jobs are split into two tiers by size so the cheap cells run first.
    """
    from reticore.jobs import SchedulerConfig, atk_smoke_jobs, bundle

    src = Path(vasp_bundle)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    jobs = json.loads((src / "manifest.json").read_text())["jobs"]
    keep = ("ml_gap", "ml_gap_std", "rank_conductor", "rank_photocatalyst", "rank_support",
            "selected_for", "pathway", "dimensionality")
    manifest = []
    for j in jobs:
        atoms = read(src / j["directory"] / "structure.cif")
        meta = {k: j[k] for k in keep if k in j}
        meta["tier"] = 1 if j["natoms"] <= tier1_max_atoms else 2
        manifest.append(write_atk_job(atoms, out / j["directory"], j["name"], relax=relax,
                                      cluster=cluster, meta=meta))
    (out / "manifest.json").write_text(json.dumps(
        {"functional": "hse06", "engine": "atk-lcao", "relax": relax, "source": src.name,
         "jobs": manifest}, indent=1, default=float))
    (out / "atk_cluster.json").write_text(json.dumps((cluster or AtkClusterConfig()).__dict__,
                                                     indent=1))
    lines = ["#!/bin/bash", "# Submit unfinished jobs of one tier: ./submit_all.sh 1 (or 2)",
             'cd "$(dirname "$0")"', 'TIER="${1:-1}"']
    for t in (1, 2):
        dirs = [m["directory"] for m in manifest if m["tier"] == t]
        lines.append(f'if [ "$TIER" = {t} ]; then')
        lines += [f'  [ -f "{x}/FINISHED" ] || (cd "{x}" && sbatch run.sh)' for x in dirs] or ["  :"]
        lines.append("fi")
    (out / "submit_all.sh").write_text("\n".join(lines) + "\n")
    (out / "submit_all.sh").chmod(0o755)
    smoke = out / "smoke"
    if smoke.exists():
        shutil.rmtree(smoke)
    cfg = SchedulerConfig(kind="slurm", header=["#SBATCH --ntasks=8", "#SBATCH -t 01:00:00"])
    bundle(atk_smoke_jobs(smoke), smoke, scheduler=cfg, name="atk_smoke")
    n1 = sum(m["tier"] == 1 for m in manifest)
    (out / "README.txt").write_text(README.format(n=len(manifest), source=src.name, n1=n1,
                                                  n2=len(manifest) - n1,
                                                  max_atoms=tier1_max_atoms))
    return out
