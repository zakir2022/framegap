# Band-gap models trained on QMOF

| File | What it is |
|---|---|
| `qmof_hse06.joblib` | FrameGap `GapModel` trained on QMOF HSE06 gaps (10,664 MOFs). Used for the COF screen. |
| `qmof_pbe.joblib` | the same on QMOF PBE gaps (20,186 MOFs) |
| `qmof_{hse06,pbe}.cv.json.gz` | 5-fold cross-validation: metrics plus every out-of-fold prediction (`y_true`, `y_pred`, `y_std`) |
| `qmof_features.csv.gz` | the 77 FrameGap descriptors and pathway labels for all 20,372 QMOF structures (input to `train`) |

## Cross-validation (5-fold, seed 0)

| Target | n | MAE (eV) | RMSE (eV) | R² | Spearman | Kendall | uncertainty-error Spearman |
|---|---|---|---|---|---|---|---|
| HSE06 | 10,664 | 0.427 | 0.589 | 0.695 | 0.804 | 0.624 | 0.196 |
| PBE | 20,186 | 0.373 | 0.511 | 0.797 | 0.880 | 0.707 | 0.283 |

186 of the 20,372 structures failed featurization and were left out (marked in the `error` column).
Training plus cross-validation takes about 2 minutes per target on 4 CPU cores.

## Reproduce

```bash
framegap train reproducibility/qmof_model/qmof_features.csv.gz --qmof /path/to/qmof --target hse06 --cv 5 \
  -o qmof_hse06.joblib
framegap screen /path/to/raw_features.csv --model qmof_hse06.joblib --compact -o screen.csv
```

Retraining from `qmof_features.csv.gz` gives the same predictions on all 984 COFs (largest
difference 0.0 eV, identical ranks). To recompute the descriptors themselves, run
`framegap featurize` on the QMOF `relaxed_structures` folder (about 8 minutes on 4 cores).

## Data source and licence

QMOF Database (Rosen et al., *Matter* 4, 1578 (2021); *npj Comput. Mater.* 8, 112 (2022)),
github.com/Andrew-S-Rosen/QMOF, released under CC BY 4.0. Structures are the QMOF `relaxed_structures`
CIFs (version 17, 20,372 structures); labels are the `outputs.pbe.bandgap` and `outputs.hse06.bandgap`
columns of `qmof.csv` (version 16, which has one extra entry, `qmof-98c279d`, removed in version 17
and not used here). Every CIF's atom count was checked against `qmof.csv` (all 20,372 match).

Changes made to the QMOF data: none to the structures or gaps. The files here are derived
descriptors and models computed from them, which CC BY 4.0 permits with attribution.
