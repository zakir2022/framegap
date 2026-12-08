"""Ready-to-run HSE06 job bundles for the server.

Each structure gets one directory with up to four VASP steps run by ``run.sh``:

``00_relax`` (optional)
    PBE-D3(BJ) relaxation of positions and cell, for structures that were not
    DFT-optimised (CoRE MOF entries are experimental geometries).
``01_pbe``
    PBE single point on the regular Gamma-centred mesh. It gives the PBE gap,
    the IBZKPT file, and the WAVECAR and CHGCAR for the next steps.
``02_hse``
    HSE06 (or HSE06* with 10 % exact exchange) single point restarted from the
    PBE WAVECAR; ``LVHAR`` writes the electrostatic potential for the vacuum
    level. For small cells the band path is appended as zero-weight k-points
    (VASP wiki, "Band-structure calculation using hybrid functionals";
    ``HFRCUT = -1`` for gapped systems).
``03_pbe_bands``
    Non-self-consistent PBE band structure along the same path, from the PBE
    charge density. It is cheap for any cell size and gives effective masses
    when the hybrid run has no band path.

``run.sh`` needs only bash and awk on the server: it builds POTCAR from
``POTCAR.spec`` and ``$VASP_PP_PATH`` and merges IBZKPT with the precomputed
path (``KPOINTS.path``). Parsing the outputs afterwards is done with
``framegap parse`` / ``framegap collect`` wherever FrameGap is installed.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from ase import Atoms
from ase.io import write

from .elements import TRANSITION_METALS, d_electrons

#: PAW datasets recommended in the VASP wiki "Available PAW potentials" table (PBE, potpaw_PBE.54).
#: Elements not listed use the plain symbol. Review before production.
RECOMMENDED_POTCARS = {
    "Li": "Li_sv", "Na": "Na_pv", "K": "K_sv", "Rb": "Rb_sv", "Cs": "Cs_sv",
    "Ca": "Ca_sv", "Sr": "Sr_sv", "Ba": "Ba_sv",
    "Sc": "Sc_sv", "Ti": "Ti_sv", "V": "V_sv", "Cr": "Cr_pv", "Mn": "Mn_pv",
    "Ga": "Ga_d", "Ge": "Ge_d", "In": "In_d", "Sn": "Sn_d", "Tl": "Tl_d", "Pb": "Pb_d", "Bi": "Bi_d",
    "Y": "Y_sv", "Zr": "Zr_sv", "Nb": "Nb_sv", "Mo": "Mo_sv", "Tc": "Tc_pv", "Ru": "Ru_pv", "Rh": "Rh_pv",
    "Hf": "Hf_pv", "Ta": "Ta_pv", "W": "W_sv",
    "La": "La", "Ce": "Ce", "Eu": "Eu_2", "Gd": "Gd_3", "Yb": "Yb_2", "Lu": "Lu_3",
}

COMMON = {
    "PREC": "Accurate",
    "ENCUT": 500,
    "EDIFF": 1e-6,
    "ISMEAR": 0,
    "SIGMA": 0.01,
    "LASPH": ".TRUE.",
    "LREAL": "Auto",
    "NELM": 200,
    "LORBIT": 11,
    "NEDOS": 3001,
    "LCHARG": ".FALSE.",
}

RELAX = {"IBRION": 2, "ISIF": 3, "NSW": 200, "EDIFFG": -0.02, "EDIFF": 1e-5, "IVDW": 12,
         "LWAVE": ".FALSE.", "ENCUT": 600}
PBE_SCF = {"NSW": 0, "ISTART": 0, "LWAVE": ".TRUE."}
HYBRID = {
    "NSW": 0,
    "ISTART": 1,
    "LHFCALC": ".TRUE.",
    "HFSCREEN": 0.2,
    "AEXX": 0.25,
    "HFRCUT": -1,
    "ALGO": "All",
    "TIME": 0.4,
    "PRECFOCK": "Normal",
    "NELMIN": 5,
    "LVHAR": ".TRUE.",
    "LWAVE": ".FALSE.",
}

SLURM_TEMPLATE = """#!/bin/bash
#SBATCH --job-name={name}
#SBATCH --nodes={nodes}
#SBATCH --ntasks-per-node={ntasks_per_node}
#SBATCH --time={walltime}
{extra_sbatch}
# ---- site setup (edit cluster.json or this block) ----
{modules}
VASP_CMD="${{VASP_CMD:-{vasp_cmd}}}"
"""


@dataclass
class ClusterConfig:
    """Scheduler and VASP settings written into every ``run.sh``."""

    nodes: int = 1
    ntasks_per_node: int = 64
    walltime: str = "48:00:00"
    partition: str | None = None
    account: str | None = None
    modules: list[str] = field(default_factory=lambda: ["# module load vasp/6.4.3"])
    vasp_cmd: str = "mpirun vasp_std"
    pp_path_hint: str = "$VASP_PP_PATH/potpaw_PBE"

    @classmethod
    def from_json(cls, path: str | Path) -> ClusterConfig:
        return cls(**json.loads(Path(path).read_text()))

    def header(self, name: str) -> str:
        extra = []
        if self.partition:
            extra.append(f"#SBATCH --partition={self.partition}")
        if self.account:
            extra.append(f"#SBATCH --account={self.account}")
        return SLURM_TEMPLATE.format(
            name=name, nodes=self.nodes, ntasks_per_node=self.ntasks_per_node, walltime=self.walltime,
            extra_sbatch="\n".join(extra), modules="\n".join(self.modules), vasp_cmd=self.vasp_cmd,
        )


# --------------------------------------------------------------------------- k-points


def kpoint_grid(atoms: Atoms, density: float = 20.0) -> tuple[int, int, int]:
    """Gamma-centred mesh with ``n_i = ceil(density / |a_i|)`` (density in A)."""
    return tuple(max(1, math.ceil(density / L)) for L in atoms.cell.lengths())


def band_path(atoms: Atoms, density: float = 10.0, min_points: int = 4) -> tuple[np.ndarray, list[dict]]:
    """Fractional k-points along the standard high-symmetry path, and its segments.

    Uses ASE's Setyawan-Curtarolo paths. ``density`` is points per 1/A (with 2*pi).
    Segments are returned as ``{"start", "stop", "label"}`` with inclusive indices.
    """
    bp = atoms.cell.bandpath(npoints=0)
    special = bp.special_points
    rec = 2 * np.pi * np.linalg.inv(atoms.cell.array).T
    kpts, segments = [], []
    for branch in bp.path.split(","):
        labels = _split_labels(branch)
        for a, b in zip(labels[:-1], labels[1:]):
            ka, kb = np.asarray(special[a]), np.asarray(special[b])
            length = np.linalg.norm((kb - ka) @ rec)
            n = max(min_points, int(math.ceil(length * density)) + 1)
            start = len(kpts)
            for t in np.linspace(0.0, 1.0, n):
                kpts.append(ka + t * (kb - ka))
            segments.append({"start": start, "stop": len(kpts) - 1, "label": f"{_pretty(a)}-{_pretty(b)}"})
    return np.array(kpts), segments


def _split_labels(branch: str) -> list[str]:
    out = []
    for ch in branch:
        if ch.isdigit() and out:
            out[-1] += ch
        else:
            out.append(ch)
    return out


def _pretty(label: str) -> str:
    return "Γ" if label == "G" else label


# --------------------------------------------------------------------------- INCAR helpers


def _magmom(atoms: Atoms) -> tuple[bool, list[float]]:
    """Spin polarisation is switched on only for open-shell transition metals."""
    syms = atoms.get_chemical_symbols()
    mags = []
    for s in syms:
        d = d_electrons(s)
        mags.append(float(min(d, 10 - d)) + 0.5 if (s in TRANSITION_METALS and d not in (0, 10)) else 0.0)
    return any(m > 0 for m in mags), mags


def _incar(params: dict, comment: str) -> str:
    lines = [f"# {comment}"] + [f"{k} = {v}" for k, v in params.items()]
    return "\n".join(lines) + "\n"


def _sorted(atoms: Atoms) -> Atoms:
    order = []
    for s in dict.fromkeys(atoms.get_chemical_symbols()):
        order += [i for i, a in enumerate(atoms) if a.symbol == s]
    return atoms[order]


def primitive_cell(atoms: Atoms, symprec: float = 0.1) -> Atoms:
    """Primitive cell found by spglib, without symmetrising positions (needs ``spglib``)."""
    try:
        import spglib
    except ImportError as exc:
        raise ImportError("primitive=True needs spglib: pip install spglib") from exc
    cell = (atoms.cell.array, atoms.get_scaled_positions(), atoms.numbers)
    res = spglib.standardize_cell(cell, to_primitive=True, no_idealize=True, symprec=symprec)
    if res is None or len(res[2]) >= len(atoms):
        return atoms.copy()
    lat, pos, num = res
    out = Atoms(numbers=num, scaled_positions=pos, cell=lat, pbc=True)
    out.info.update(atoms.info)
    return out


def estimate_core_hours(atoms: Atoms, nk_ibz: int, n_path_hybrid: int = 0) -> float:
    """Very rough hybrid-DFT cost guide (core-hours).

    Calibrated to ~1,000 core-hours for a 150-atom cell at Gamma, scaling as
    N^2.5 and linearly with the number of k-points in the hybrid run (zero-weight
    path points cost as much as mesh points). The PBE steps add ~5 %. Use it to
    size a batch, not to set walltimes.
    """
    base = 1000.0 * (len(atoms) / 150.0) ** 2.5
    return float(1.05 * base * (max(1, nk_ibz) + n_path_hybrid))


# --------------------------------------------------------------------------- bundle


def write_job(
    atoms: Atoms,
    directory: str | Path,
    name: str | None = None,
    functional: str = "hse06",
    relax: bool = False,
    bands: bool = True,
    hse_bands: bool | str = "auto",
    hse_bands_max_atoms: int = 60,
    kdensity: float = 20.0,
    path_density: float = 10.0,
    cluster: ClusterConfig | None = None,
    meta: dict | None = None,
    primitive: bool = False,
) -> dict:
    """Write one structure's job directory and return its manifest entry.

    ``bands`` adds a cheap PBE band structure along the high-symmetry path
    (``03_pbe_bands``), used for effective masses. ``hse_bands`` also appends the
    path to the hybrid run as zero-weight k-points; every path point costs as
    much as a mesh point, so ``"auto"`` does it only for cells with at most
    ``hse_bands_max_atoms`` atoms. ``primitive`` first reduces the cell to its
    primitive cell (spglib), which undoes the supercells some databases store.
    """
    if functional not in ("hse06", "hse06*"):
        raise ValueError("functional must be 'hse06' or 'hse06*' (10 % exact exchange)")
    cluster = cluster or ClusterConfig()
    d = Path(directory)
    name = name or atoms.info.get("name", d.name)
    n_input = len(atoms)
    if primitive:
        atoms = primitive_cell(atoms)
    atoms = _sorted(atoms)
    species = list(dict.fromkeys(atoms.get_chemical_symbols()))
    spin, mags = _magmom(atoms)
    spin_tags = {"ISPIN": 2, "MAGMOM": " ".join(f"{m:g}" for m in mags)} if spin else {"ISPIN": 1}
    kmesh = kpoint_grid(atoms, kdensity)
    if hse_bands == "auto":
        hse_bands = bands and len(atoms) <= hse_bands_max_atoms
    hse_bands = bool(hse_bands)

    d.mkdir(parents=True, exist_ok=True)
    write(d / "structure.cif", atoms)
    (d / "POTCAR.spec").write_text("\n".join(RECOMMENDED_POTCARS.get(s, s) for s in species) + "\n")
    kpoints_mesh = f"Gamma-centred mesh\n0\nGamma\n{kmesh[0]} {kmesh[1]} {kmesh[2]}\n0 0 0\n"

    kpath, segments = (band_path(atoms, path_density) if (bands or hse_bands) else (np.zeros((0, 3)), []))
    if len(kpath):
        (d / "KPOINTS.path").write_text("\n".join(f"{k[0]:.10f} {k[1]:.10f} {k[2]:.10f}" for k in kpath) + "\n")
    (d / "path.json").write_text(json.dumps({"n_path": len(kpath), "segments": segments}, indent=1))

    steps = []
    if relax:
        s = d / "00_relax"
        s.mkdir(exist_ok=True)
        write(s / "POSCAR", atoms, format="vasp", direct=True)
        (s / "INCAR").write_text(_incar({**COMMON, **RELAX, **spin_tags}, f"{name}: PBE-D3(BJ) relaxation"))
        (s / "KPOINTS").write_text(kpoints_mesh)
        steps.append("00_relax")
    s = d / "01_pbe"
    s.mkdir(exist_ok=True)
    write(s / "POSCAR", atoms, format="vasp", direct=True)
    pbe = {**COMMON, **PBE_SCF, **spin_tags}
    if bands:
        pbe["LCHARG"] = ".TRUE."
    (s / "INCAR").write_text(_incar(pbe, f"{name}: PBE single point"))
    (s / "KPOINTS").write_text(kpoints_mesh)
    steps.append("01_pbe")

    s = d / "02_hse"
    s.mkdir(exist_ok=True)
    hyb = dict(HYBRID)
    if functional == "hse06*":
        hyb["AEXX"] = 0.10
    label = f"{functional.upper()} single point" + (" + zero-weight band path" if hse_bands else "")
    (s / "INCAR").write_text(_incar({**COMMON, **hyb, **spin_tags}, f"{name}: {label}"))
    steps.append("02_hse")

    if bands:
        s = d / "03_pbe_bands"
        s.mkdir(exist_ok=True)
        nscf = {**COMMON, "NSW": 0, "ISTART": 0, "ICHARG": 11, "LWAVE": ".FALSE.", **spin_tags}
        (s / "INCAR").write_text(_incar(nscf, f"{name}: PBE band structure (non-self-consistent)"))
        lines = ["Band path (explicit)", str(len(kpath)), "Reciprocal lattice"]
        lines += [f"{k[0]:.10f} {k[1]:.10f} {k[2]:.10f} 1" for k in kpath]
        (s / "KPOINTS").write_text("\n".join(lines) + "\n")
        steps.append("03_pbe_bands")

    (d / "run.sh").write_text(_run_script(name, relax, bands, hse_bands, cluster))
    (d / "run.sh").chmod(0o755)

    nk_guess = max(1, int(math.ceil(np.prod(kmesh) / 2)))
    entry = {
        "name": name,
        "directory": d.name,
        "formula": atoms.get_chemical_formula(),
        "natoms": len(atoms),
        "natoms_input": n_input,
        "functional": functional,
        "aexx": hyb["AEXX"],
        "spin_polarised": spin,
        "kmesh": list(kmesh),
        "n_path_kpoints": len(kpath),
        "hse_band_path": hse_bands,
        "steps": steps,
        "estimated_core_hours": round(estimate_core_hours(atoms, nk_guess, len(kpath) if hse_bands else 0)),
        **(meta or {}),
    }
    (d / "meta.json").write_text(json.dumps(entry, indent=1, default=float))
    return entry


def _run_script(name: str, relax: bool, bands: bool, hse_bands: bool, cluster: ClusterConfig) -> str:
    body = cluster.header(name) + r"""
set -euo pipefail
# under SLURM $0 is a spooled copy, so use the folder the job was submitted from
cd "${SLURM_SUBMIT_DIR:-$(dirname "$0")}"
ROOT=$PWD
PP="${VASP_PP_PATH:?set VASP_PP_PATH to the folder that holds potpaw_PBE}/potpaw_PBE"

make_potcar() {  # $1 = destination folder
  : > "$1/POTCAR"
  while read -r p; do
    [ -z "$p" ] && continue
    cat "$PP/$p/POTCAR" >> "$1/POTCAR"
  done < "$ROOT/POTCAR.spec"
}

done_ok() {  # VASP finished cleanly?
  [ -f "$1/OUTCAR" ] && grep -q "General timing and accounting" "$1/OUTCAR"
}
"""
    if relax:
        body += r"""
# ---- 00: PBE-D3 relaxation -------------------------------------------------
if ! done_ok 00_relax; then
  make_potcar 00_relax
  (cd 00_relax && $VASP_CMD > vasp.out 2>&1)
fi
cp 00_relax/CONTCAR 01_pbe/POSCAR
"""
    body += r"""
# ---- 01: PBE single point (WAVECAR, CHGCAR, IBZKPT) ----------------------------
if ! done_ok 01_pbe; then
  make_potcar 01_pbe
  (cd 01_pbe && $VASP_CMD > vasp.out 2>&1)
fi

# ---- 02: hybrid single point ---------------------------------------------------
if ! done_ok 02_hse; then
  cp 01_pbe/POSCAR 01_pbe/POTCAR 01_pbe/WAVECAR 02_hse/
"""
    if hse_bands:
        body += r"""  nibz=$(awk 'NR==2{print $1}' 01_pbe/IBZKPT)
  npath=$(grep -c . KPOINTS.path)
  {
    echo "IBZ mesh + zero-weight path"
    echo $((nibz + npath))
    echo "Reciprocal lattice"
    awk -v n="$nibz" 'NR>3 && NR<=3+n {print $1, $2, $3, $4}' 01_pbe/IBZKPT
    awk '{print $1, $2, $3, 0}' KPOINTS.path
  } > 02_hse/KPOINTS
"""
    else:
        body += "  cp 01_pbe/KPOINTS 02_hse/KPOINTS\n"
    body += r"""  (cd 02_hse && $VASP_CMD > vasp.out 2>&1)
  rm -f 02_hse/WAVECAR
fi
"""
    if bands:
        body += r"""
# ---- 03: PBE band structure along the path (for effective masses) -------------
if ! done_ok 03_pbe_bands; then
  cp 01_pbe/POSCAR 01_pbe/POTCAR 01_pbe/CHGCAR 03_pbe_bands/
  (cd 03_pbe_bands && $VASP_CMD > vasp.out 2>&1)
  rm -f 03_pbe_bands/CHGCAR
fi
rm -f 01_pbe/CHGCAR
"""
    body += r"""rm -f 01_pbe/WAVECAR
echo "done: $(date)" > FINISHED
"""
    return body


def write_bundle(
    entries: list[tuple[str, Atoms, dict]],
    out: str | Path,
    functional: str = "hse06",
    relax: bool = False,
    bands: bool = True,
    kdensity: float = 20.0,
    cluster: ClusterConfig | None = None,
    hse_bands: bool | str = "auto",
    primitive: bool = False,
) -> Path:
    """Write a bundle for many structures: one job folder each, plus manifest and submit script.

    ``entries`` are ``(name, atoms, meta)``; ``meta`` (e.g. ML gap, rank) is copied
    into the manifest so results can be joined back to the screen.
    """
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    cluster = cluster or ClusterConfig()
    manifest = []
    for name, atoms, meta in entries:
        safe = "".join(c if c.isalnum() or c in "-_." else "_" for c in name)
        manifest.append(
            write_job(atoms, out / safe, name, functional, relax, bands, hse_bands, kdensity=kdensity,
                      cluster=cluster, meta=meta, primitive=primitive)
        )
    total = sum(m["estimated_core_hours"] for m in manifest)
    (out / "manifest.json").write_text(
        json.dumps({"functional": functional, "relax": relax, "bands": bands, "jobs": manifest,
                    "estimated_core_hours_total": total}, indent=1, default=float)
    )
    (out / "cluster.json").write_text(json.dumps(cluster.__dict__, indent=1))
    submit = ["#!/bin/bash", "# Submit every job that has not finished yet.", 'cd "$(dirname "$0")"']
    submit += [f'[ -f "{m["directory"]}/FINISHED" ] || (cd "{m["directory"]}" && sbatch run.sh)' for m in manifest]
    (out / "submit_all.sh").write_text("\n".join(submit) + "\n")
    (out / "submit_all.sh").chmod(0o755)
    (out / "README.txt").write_text(_bundle_readme(len(manifest), functional, total))
    return out


def _bundle_readme(n: int, functional: str, total: float) -> str:
    return f"""HSE job bundle: {n} structures, {functional.upper()}.
Rough cost estimate: {total:,.0f} core-hours (see manifest.json; treat as an order of magnitude).

On the server
  1. export VASP_PP_PATH=/path/to/your/paw   (folder that contains potpaw_PBE/)
  2. edit the #SBATCH lines and module block at the top of each run.sh
     (or regenerate the bundle with --cluster cluster.json)
  3. ./submit_all.sh        (re-running it skips finished jobs; run.sh resumes finished steps)
  4. optional: test one job first with  cd <job> && sbatch run.sh

After the runs (anywhere FrameGap is installed)
  framegap collect <this folder> -o hse_results.csv
  framegap compare screen.csv hse_results.csv

Each job folder: structure.cif, POTCAR.spec, KPOINTS.path, path.json, meta.json, run.sh,
00_relax/ (if requested), 01_pbe/ (PBE single point), 02_hse/ (hybrid + LOCPOT; plus the
zero-weight band path for small cells), 03_pbe_bands/ (PBE band path for effective masses).
"""
