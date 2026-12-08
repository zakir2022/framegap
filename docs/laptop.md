# Training the band-gap model on a desktop CPU

The descriptor model needs no GPU. Measured and extrapolated timings for a
6-core desktop CPU (e.g. Intel i5-9400, 16 GB RAM, Windows 11):

| Step | Time | Peak memory |
|---|---|---|
| Download QMOF (`qmof_database.zip`) | depends on the connection | – |
| Descriptors for ~20,000 QMOF structures (`featurize -j 6`) | about 15-30 min | < 2 GB |
| 5-fold cross-validation (`--cv 5`) | about 2 min | < 1 GB |
| Final fit, 10-member ensemble | under 1 min | < 1 GB |
| Descriptors + prediction for 984 CURATED COFs | about 4 min | < 1 GB |

So the whole model step takes well under an hour. Most of it is computing descriptors,
which scale roughly linearly with the number of atoms per cell (0.1 s for a 150-atom cell,
0.5 s for a 500-atom cell on one core).

## Windows, step by step

Use Miniconda (or Anaconda) and the *Anaconda Prompt*:

```bat
conda create -n framegap -c conda-forge python=3.12 ase numpy scipy scikit-learn joblib matplotlib spglib git
conda activate framegap
git clone https://github.com/zakir2022/framegap
cd framegap
pip install ci\reticore-0.1.1-py3-none-any.whl
pip install -e .

framegap fetch qmof D:\data\qmof
framegap featurize D:\data\qmof\relaxed_structures -o qmof_features.csv -j 6
framegap train qmof_features.csv --qmof D:\data\qmof --target hse06 --cv 5 -o gap_model.joblib
framegap screen reproducibility\cof_screen\curated_cofs_features.csv --model gap_model.joblib -o screen.csv --compact
```

If `framegap fetch qmof` cannot reach figshare, download `qmof_database.zip` from
<https://figshare.com/articles/dataset/QMOF_Database/13147324> in a browser and unzip it into
`D:\data\qmof`.

Notes:

* `--target hse06` trains on the HSE06 subset of QMOF (fewer structures but the same level of
  theory as the checks). Train a PBE model too (`--target pbe`) and compare the
  cross-validation reports (`gap_model.cv.json`).
* `-j 6` uses all six cores; the PC stays usable with `-j 4`.
* Commit `gap_model.joblib`, `gap_model.cv.json` and `screen.csv` to `reproducibility/` so the
  top-hit selection can be reproduced.
