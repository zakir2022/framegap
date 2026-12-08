# Datasets

| Dataset | Use in FrameGap | Size | Source | License |
|---|---|---|---|---|
| QMOF | training labels (PBE, HSE06, HSE06*, HLE17 gaps) and relaxed structures | ~20,000 MOFs | figshare article 13147324 | CC BY 4.0 |
| CURATED COFs | COF screen, COF fine-tuning set | 984 COFs (Oct 2023 release) | github.com/danieleongari/CURATED-COFs | MIT |
| CoRE MOF 2024 | MOF screen | ~40,000 MOFs | Zenodo record 15055758 | see record |

## Download

```bash
framegap fetch qmof data/qmof
framegap fetch curated-cofs data/CURATED-COFs
framegap fetch core-mof-2024 data/coremof2024
```

The helpers use the figshare and Zenodo APIs. If your network blocks them, download in a browser:

* QMOF: <https://figshare.com/articles/dataset/QMOF_Database/13147324> → `qmof_database.zip`.
  FrameGap needs `qmof.csv` and the `relaxed_structures/` CIFs.
* CoRE MOF 2024: <https://zenodo.org/records/15055758> → unpack the CIF archive into one folder.
* CURATED COFs: `git clone https://github.com/danieleongari/CURATED-COFs`.

## Layouts FrameGap expects

* **QMOF:** any folder below which `qmof.csv` and `relaxed_structures/` exist. Structure files are
  named `<qmof_id>.cif`; labels come from the columns `outputs.pbe.bandgap`,
  `outputs.hse06.bandgap`, `outputs.hse06_10hf.bandgap` (HSE06*) and `outputs.hle17.bandgap`.
* **CURATED COFs:** `cifs/<ID>.cif` and `cof-frameworks.csv` (names and sources).
* **Your own labels:** any CSV with an id column matching structure file stems and a gap column,
  used with `--labels my.csv --id-col name --label-col hse_gap`.

## Notes

* The CURATED COF count grew from 482 (2019) to 984 in the current release; plan with the release
  you actually download and record its commit hash (`git -C data/CURATED-COFs rev-parse HEAD`).
* Every screened row stores the SHA-256 of its structure file, so results can be traced to inputs.
* Cite the datasets you use (see the README).
