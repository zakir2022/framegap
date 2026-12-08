"""Write (and optionally execute) the tutorial notebooks in docs/tutorials.

    python scripts/make_tutorials.py            # write
    python scripts/make_tutorials.py --execute  # write and run them in place (stores outputs)
"""

import sys
from pathlib import Path

import nbformat as nbf

OUT = Path(__file__).resolve().parents[1] / "docs" / "tutorials"


def nb(cells):
    n = nbf.v4.new_notebook()
    n.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    n.cells = [nbf.v4.new_markdown_cell(c[3:]) if c.startswith("md:") else nbf.v4.new_code_cell(c) for c in cells]
    return n


T1 = [
    """md:# Tutorial 1: screen a folder of CIFs and read the ranking

This tutorial screens the six example COFs that ship with FrameGap. The same code runs on the
984 CURATED COFs or on CoRE MOF 2024; only the folder changes.""",
    """from framegap.examples import EXAMPLES, example_dir
folder = example_dir()
EXAMPLES""",
    """md:## Descriptors and conduction pathways

`featurize_files` reads each structure, checks it, classifies its conduction pathway and computes
the 77 descriptors. Errors are recorded per row instead of stopping the screen.""",
    """from framegap.screen import featurize_files
from framegap.structure import iter_structure_files

rows = featurize_files(iter_structure_files(folder), n_jobs=1)
for r in rows:
    print(f"{r['name']}  {EXAMPLES[r['name']]:18s} {r['natoms']:5d} atoms  {r['pathway']:13s} "
          f"{r['dimensionality']}  anchoring sites: {r.get('n_anchor_sites', 'n/a')}  {r['check_notes']}")""",
    """md:## A band-gap model

For real work, train on QMOF once (see the [model page](../model.md)) and load it:

```python
from framegap.model import GapModel
model = GapModel.load("gap_model.joblib")
```

So that this tutorial runs anywhere, the next cell falls back to a **toy model trained on made-up
labels** when `gap_model.joblib` is missing. Its numbers mean nothing; it only shows the mechanics.""",
    """from pathlib import Path
import numpy as np
from framegap.features import feature_matrix
from framegap.model import GapModel

if Path("gap_model.joblib").exists():
    model, toy = GapModel.load("gap_model.joblib"), False
else:
    toy = True
    rng = np.random.default_rng(0)
    X = feature_matrix(rows)
    Xtoy = np.repeat(X, 20, axis=0) * rng.normal(1, 0.05, (len(X) * 20, X.shape[1]))
    from framegap.features import FEATURE_NAMES
    i_conj, i_dim = FEATURE_NAMES.index("conjugated_fraction"), FEATURE_NAMES.index("overall_dim")
    ytoy = 4.5 - 2.0 * Xtoy[:, i_conj] - 0.5 * Xtoy[:, i_dim] + rng.normal(0, 0.2, len(Xtoy))
    model = GapModel(n_members=5, max_iter=100).fit(Xtoy, ytoy)
print("toy model (demo only)" if toy else "trained model", model.history)""",
    """md:## Predict and rank""",
    """from framegap.rank import rank, select_for_hse
from framegap.screen import predict_rows

predict_rows(rows, model)
rank(rows)
print(f"{'name':8s} {'gap':>9s}   cond  photo  support   pathway")
for r in sorted(rows, key=lambda r: r["rank_conductor"]):
    print(f"{r['name']:8s} {r['ml_gap']:4.2f}±{r['ml_gap_std']:.2f}   {r['rank_conductor']:4d} "
          f"{r['rank_photocatalyst']:6d} {r['rank_support']:8d}   {r['pathway']} ({r['dimensionality']})")""",
    """md:Read the table this way: the conductor rank rewards small gaps (optimistic bound
`mu - sigma`) and extended conduction networks; the photocatalyst rank rewards a high
probability that the gap lies in the 1.8-2.8 eV window; the support rank rewards small gaps,
dimensionality and metal-anchoring pockets.

## Pick structures for HSE06

`select_for_hse` takes the best remaining structure of each task in turn:""",
    """picked = select_for_hse(rows, n=4)
[(r["name"], r["selected_for"]) for r in picked]""",
    """md:Save the screen with `framegap.parse.write_csv(rows, "screen.csv")`, then continue with
[Tutorial 2](02_hse_check.ipynb).""",
]

T2 = [
    """md:# Tutorial 2: run an HSE06 check on one hit

We write the HSE06 job for one structure, look at what will run on the cluster, and parse the
outputs. Because a laptop cannot run HSE06, the outputs here are **synthetic** (a parabolic
two-band model written by `framegap.synthetic`), so the parsing step can be shown end to end.""",
    """import tempfile
from pathlib import Path
from framegap.bundle import ClusterConfig, write_bundle
from framegap.examples import example_path
from framegap.structure import read_structure

work = Path(tempfile.mkdtemp())
atoms = read_structure(example_path("11010N2"))   # 2D-NiPc-BTDA-COF
cluster = ClusterConfig(nodes=2, ntasks_per_node=64, walltime="72:00:00", partition="normal",
                        modules=["module load vasp/6.4.3"], vasp_cmd="srun vasp_std")
bundle = write_bundle([("NiPc-BTDA", atoms, {"ml_gap": 1.2})], work / "hse_bundle", cluster=cluster)
sorted(p.relative_to(bundle).as_posix() for p in bundle.rglob("*") if p.is_file())""",
    """md:## The hybrid step

`02_hse/INCAR` restarts from the PBE wavefunctions, adds 25 % screened exact exchange and
writes the electrostatic potential (`LVHAR`) for the vacuum level. The Ni(II) centre is open
shell, so the job is spin polarised.""",
    """print((bundle / "NiPc-BTDA" / "02_hse" / "INCAR").read_text()[:600])""",
    """print((bundle / "NiPc-BTDA" / "run.sh").read_text()[:1400])""",
    """md:The cell has 664 atoms, so the band path goes into the cheap PBE step (`03_pbe_bands`) rather
than the hybrid run. The manifest records this and a rough cost estimate:""",
    """import json
job = json.loads((bundle / "manifest.json").read_text())["jobs"][0]
{k: job[k] for k in ("natoms", "kmesh", "n_path_kpoints", "hse_band_path", "steps", "estimated_core_hours")}""",
    """md:On the cluster: `export VASP_PP_PATH=...`, then `./submit_all.sh`. When the job finishes,
copy the folder back (or install FrameGap there) and parse it.

## Parse (synthetic outputs)""",
    """from framegap.parse import parse_job
from framegap.synthetic import write_synthetic_job

truth = write_synthetic_job(bundle / "NiPc-BTDA", gap=1.35, m_h=0.9, m_e=0.6, plateau=4.6)
res = parse_job(bundle / "NiPc-BTDA")
{k: (round(v, 3) if isinstance(v, float) else v) for k, v in res.items()}""",
    """md:`hse_gap`, the band edges against vacuum and the masses match the model values we put in
(`truth`), which is what the test suite checks too:""",
    """truth""",
    """md:For a whole bundle, `framegap collect hse_bundle -o hse_results.csv` writes one row per
structure, and `framegap compare screen.csv hse_results.csv` reports ML-vs-HSE06 MAE and rank
correlations.""",
]

T3 = [
    """md:# Tutorial 3: plot band edges against redox potentials

Band edges from `framegap parse` are energies relative to vacuum. Here we compare them with the
water-splitting and CO2-reduction levels. The three frameworks below are **hypothetical numbers**
chosen to show the three typical cases.""",
    """from framegap.edges import COUPLES, TASKS, absolute_level, align, task_score
for c in COUPLES:
    print(f"{c:10s} {absolute_level(c, 7):6.2f} eV vs vacuum at pH 7")""",
    """examples = [("straddles water", -5.9, -3.6), ("CO2 only", -5.1, -3.7), ("too wide/deep", -7.0, -4.2)]
for name, vbm, cbm in examples:
    scores = {t: round(task_score(vbm, cbm, t), 2) for t in TASKS}
    print(name, scores)""",
    """md:A positive task score is the smallest thermodynamic driving force (eV) over the couples the
task needs. The proton-coupled levels move by 59 mV per pH unit, so alignment depends on pH:""",
    """for pH in (0, 7, 14):
    al = align(-5.9, -3.6, pH)
    print(f"pH {pH:2d}: H+/H2 {al['H+/H2'].driving_force:+.2f} eV, O2/H2O {al['O2/H2O'].driving_force:+.2f} eV")""",
    """%matplotlib inline
from framegap.edges import plot_band_edges
ax = plot_band_edges(examples, pH=7)""",
]

T4 = [
    """md:# Tutorial 4: classify a conduction pathway

The classifier looks for three networks (through-bond pi conjugation, pi-stacking, metal chains)
and measures the dimensionality of each from the periodic bond graph.""",
    """import numpy as np
from ase import Atoms
from framegap.pathway import classify_pathway

def graphite(c=6.70):
    a = 2.46
    cell = [[a, 0, 0], [-a / 2, a * np.sqrt(3) / 2, 0], [0, 0, c]]
    return Atoms("C4", scaled_positions=[[0, 0, .25], [1/3, 2/3, .25], [0, 0, .75], [2/3, 1/3, .75]],
                 cell=cell, pbc=True)

r = classify_pathway(graphite())
r.to_dict()""",
    """md:Graphite: each sheet is a 2D conjugated network (`through_bond_dim = 2`) and the sheets are
stacked at 3.35 Å, so stacking contacts add the third direction (`stacking_dim = 3`).
Pull the sheets apart and the stacking pathway disappears:""",
    """for c in (6.7, 7.4, 8.0, 9.0):
    r = classify_pathway(graphite(c))
    print(f"interlayer {c/2:.2f} A: {r.pathway:13s} overall {r.dimensionality_label}, labels {r.labels}")""",
    """md:## A real COF

COF-5 is a boronate-ester 2D COF with eclipsed layers; COF-300 is a 3D imine COF whose
tetrahedral sp3 carbons break conjugation.""",
    """from framegap.examples import example_path
from framegap.structure import read_structure
for cid in ("05001N2", "09000N3", "11010N2"):
    r = classify_pathway(read_structure(example_path(cid)))
    print(cid, r.pathway, r.dimensionality_label, "through-bond", r.through_bond_dim, "D,",
          f"conjugated {r.conjugated_fraction:.0%}, largest unit {r.largest_conjugated_unit} atoms,",
          f"stacking contact {r.stacking_distance and round(r.stacking_distance, 2)} A")""",
    """md:## d-pi conjugated metal nodes

In Ni3(HITP)2-type frameworks the square-planar Ni(NH)4 nodes join the pi system. The
classifier counts a metal as conjugated when it has four conjugated donors in a plane.
Here is a minimal square sheet of Ni(N)4 nodes linked by N=C-C=N arms; without the Ni the arms
are isolated fragments.""",
    """def ni_sheet():
    L = 1.9 + 1.3 + 1.4 + 1.3 + 1.9
    syms, pos = ["Ni"], [[0, 0, 8.0]]
    for axis in (0, 1):
        for x, s in ((1.9, "N"), (3.2, "C"), (4.6, "C"), (5.9, "N")):
            p = [0.0, 0.0, 8.0]; p[axis] = x; syms.append(s); pos.append(p)
    for axis, other in ((0, 1), (1, 0)):
        for x in (3.2, 4.6):
            p = [0.0, 0.0, 8.0]; p[axis] = x; p[other] = 1.08; syms.append("H"); pos.append(p)
    return Atoms(syms, positions=pos, cell=[L, L, 16.0], pbc=True)

s = ni_sheet()
print("with Ni:   ", classify_pathway(s).pathway, classify_pathway(s).through_bond_dim, "D, d-pi metals:",
      classify_pathway(s).dpi_metals)
del s[[a.index for a in s if a.symbol == "Ni"]]
print("without Ni:", classify_pathway(s).pathway, classify_pathway(s).through_bond_dim, "D")""",
    """md:From the command line the same analysis is `framegap pathway *.cif` (add `--json` for every field).""",
]

NOTEBOOKS = {
    "01_screen_and_rank.ipynb": T1,
    "02_hse_check.ipynb": T2,
    "03_band_edges.ipynb": T3,
    "04_conduction_pathway.ipynb": T4,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, cells in NOTEBOOKS.items():
        n = nb(cells)
        if "--execute" in sys.argv:
            from nbclient import NotebookClient
            NotebookClient(n, timeout=600, kernel_name="python3", resources={"metadata": {"path": str(OUT)}}).execute()
        nbf.write(n, OUT / name)
        print("wrote", OUT / name)
