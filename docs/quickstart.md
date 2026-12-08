# Quick start (10 minutes)

This walk-through uses the six example COFs that ship with FrameGap, so it runs on a laptop.
For a real screen, replace the folder with CURATED COFs or CoRE MOF 2024 (see [Datasets](data.md)).

## 1. Look at the conduction pathways

```bash
EX=$(python -c "from framegap.examples import example_dir; print(example_dir())")
framegap pathway $EX/*.cif
```

```
05001N2: through-bond (3D); networks: through-bond+pi-stacking; through-bond 2D, with stacking 3D, metal chains 0D
09000N3: through-space (0D); networks: none; through-bond 0D, with stacking 0D, metal chains 0D
...
```

COF-5 (05001N2) has conjugated 2D sheets stacked face to face, so carriers can move in all three
directions. COF-300 (09000N3) is joined through sp3 carbons, so no conjugated network extends:
charge can only hop.

## 2. Compute descriptors

```bash
framegap featurize $EX -o examples_features.csv
```

Each row holds the structure checks, the pathway labels, and 77 descriptors.

## 3. Train or load a band-gap model

Train once on QMOF (about 20,000 MOFs; descriptors take roughly an hour on 8 cores):

```bash
framegap fetch qmof data/qmof
framegap featurize data/qmof/relaxed_structures -o qmof_features.csv
framegap train qmof_features.csv --qmof data/qmof --target hse06 --cv 5 -o gap_model.joblib
```

`--target` can be `pbe`, `hse06`, `hse06*` (10 % exact exchange) or `hle17`. The cross-validation
report (`gap_model.cv.json`) gives MAE, R² and rank correlations.

## 4. Screen and rank

```bash
framegap screen examples_features.csv --model gap_model.joblib -o screen.csv --compact
```

`screen.csv` lists `ml_gap`, `ml_gap_std`, the pathway, and a score and rank for each task.

## 5. Write HSE06 checks for the best candidates

```bash
framegap bundle screen.csv --structures $EX -n 4 -o hse_bundle
```

Copy `hse_bundle/` to the cluster, set `VASP_PP_PATH`, adjust the `#SBATCH` lines, and run
`./submit_all.sh`. When the jobs finish:

```bash
framegap collect hse_bundle -o hse_results.csv
framegap compare screen.csv hse_results.csv
```
