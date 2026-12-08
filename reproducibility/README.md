# Reproducibility: every input, and every output once computed

This folder holds everything needed to repeat the FrameGap screen and its HSE06 checks.
Each file can be regenerated from public data with one script, so readers can check
that they get exactly the same files.

| Path | What it is | How it was made |
|---|---|---|
| `cof_screen/curated_cofs_pathways.csv` | conduction pathway, 0D-3D dimensionality, anchoring sites and checks for all 984 CURATED COFs | `framegap featurize`, then `postprocess_screen.py` |
| `cof_screen/curated_cofs_features.csv` | the same rows with all 77 descriptors | same |
| `validation_set.csv` | the 12 COFs used to validate the pathway classifier and the HSE06 workflow, with their role | chosen by hand (see below) |
| `hse_validation/` | ready-to-run VASP inputs for those 12 COFs (PBE, HSE06, PBE band path), with `manifest.json`, `run.sh` and `submit_all.sh` | `framegap bundle --primitive` |
| `atk_validation/` | the same 12 COFs as QuantumATK scripts (PBE and HSE06 gaps, LCAO), in two tiers by size, plus smoke tests | `framegap bundle-atk hse_validation` |
| `qmof_model/` | band-gap models trained on QMOF (HSE06, PBE), their 5-fold CV results and the QMOF descriptors | `framegap featurize` + `framegap train --cv 5`; see `qmof_model/README.md` |
| `cof_screen/curated_cofs_screen_hse06.csv` | ML gap, uncertainty and the three task rankings for all 984 COFs | `framegap screen --model qmof_model/qmof_hse06.joblib --compact` |
| `hse_top_hits/` | ready-to-run VASP inputs for the 12 top hits (round-robin over conductor, photocatalyst and support rankings) | `framegap bundle -n 12 --primitive` |
| `make_inputs.sh` | regenerates the pathway files and both bundles | |

## Regenerate and verify

```bash
pip install ci/reticore-*.whl -e ".[symmetry]"  # from the repository root
bash reproducibility/make_inputs.sh /tmp/work    # about 5 minutes on 4 cores
git status reproducibility/                       # no changes = identical files
```

Input data: CURATED COFs at commit `fddfde12e43787755e99be9238058fba475ca048`
(github.com/danieleongari/CURATED-COFs, MIT license; Ongari et al., *ACS Cent. Sci.* 5, 1663 (2019)).
Every row of the screen also carries the SHA-256 of its CIF.

## Validation set

Four reference frameworks without d-pi metal nodes (COF-5, COF-300, COF-366, TpPa-1) span insulating to
semiconducting behaviour, including a 3D COF whose sp3 nodes leave no conjugated network. Eight
metallophthalocyanine and metalloporphyrin COFs represent the conductive-COF class. Structures are
reduced to primitive cells (many CURATED COFs are stored doubled along the stacking axis), which
cuts the estimated cost from about 463,000 to 110,000 core-hours (rough estimate, see `manifest.json`).
`structure.cif` in each job is the exact cell computed.

## ML screen and top hits

`cof_screen/curated_cofs_screen_hse06.csv` ranks all 984 COFs with the HSE06 model. The model is
trained on MOFs, so its COF predictions are compressed (1.9 to 5.0 eV, median 2.5 eV) and should be
read as a ranking, not as absolute gaps; the HSE06 runs in `hse_top_hits/` are the check. The 12 hits
are 19440N2, 22030N2, 19051N2, 20240C2, 18082N2, 19050N2, 21570N3, 22031N2, 18161N2, 21650N2, 20052N2
and 21660N2 (rough estimate 51,000 core-hours after primitive reduction). Run and collect them exactly
like `hse_validation/`.

## Running on the cluster

```bash
cd reproducibility/hse_validation
export VASP_PP_PATH=/path/to/paw     # folder with potpaw_PBE/ (POTCARs are licensed; never committed)
# edit the #SBATCH lines in */run.sh, or regenerate with: framegap bundle ... --cluster cluster.json
./submit_all.sh
```

## Outputs: what to commit after the runs

Commit, per job folder: `*/OUTCAR`, `*/EIGENVAL`, `*/IBZKPT`, `*/OSZICAR`, `*/CONTCAR`, `*/vasp.out`,
plus the parsed `result.json` and `effective_masses.json` written by `framegap collect`, and the
table `hse_validation/hse_results.csv`. `hse_validation/.gitignore` keeps out POTCARs and the large
files (WAVECAR, CHGCAR, LOCPOT, vasprun.xml); deposit LOCPOT files on Zenodo with the release so the
vacuum levels can be re-derived.

```bash
framegap collect reproducibility/hse_validation -o reproducibility/hse_validation/hse_results.csv
git add reproducibility/hse_validation
```

Anyone can then re-run `framegap collect` on the committed outputs and get the same table.
