# Changelog

All notable changes to FrameGap are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Zenodo DOI (10.5281/zenodo.24993805): badge, citation and BibTeX in the README, `doi` in `CITATION.cff`.

## [0.1.0] - 2026-12-08

First public release.

### Added
- Code of conduct, support section and issue templates for the public repository.
- `framegap calibrate` and `GapModel.calibrate`: scale the ensemble spread to calibrated error bars on new HSE06 results (stored in the model).
- `framegap bundle --explore F --done CSV`: a share of the HSE06 checks goes to the most uncertain, diverse structures, to improve the next model.
- `framegap.embeddings`: pooled MACE embeddings as extra descriptors and a tree ensemble trained on both (graph-network option).
- Band-gap models trained on QMOF (HSE06 and PBE) with 5-fold CV, the ML screen of all 984 CURATED COFs, and HSE06 inputs for the 12 top hits (`reproducibility/`).
- `read_csv` reads `.gz` files, so `train` can use the compressed QMOF descriptors directly.
- `reproducibility/`: CURATED COF screen results, HSE06 inputs for a 12-COF validation set, and a
  script that regenerates them identically.
- `framegap bundle --primitive` (spglib) to undo stored supercells.

### Changed
- Depends on reticore 0.4.0 from PyPI (no vendored wheel).
- The hybrid run gets the zero-weight band path only for cells of up to 60 atoms by default.

## [0.1.0.dev0] – 2026-12-03

### Added
- Conduction-pathway classifier: through-bond (incl. d-pi conjugated square-planar metals),
  pi-stacking and metal-chain networks, each with a periodic dimensionality, and an overall 0D-3D label.
- 77-feature descriptor set (composition statistics, framework chemistry, conjugation and pathway features).
- Bootstrap-ensemble gradient-boosting band-gap model with uncertainty, fine-tuning, cross-validation.
- Band alignment against H+/H2, O2/H2O and CO2-reduction couples at any pH.
- Task rankings (conductor, photocatalyst, electrocatalyst support) with uncertainty-aware gap terms,
  and round-robin selection of structures for HSE06 checks.
- HSE06 / HSE06* VASP job bundles (optional PBE-D3 relaxation, PBE single point, hybrid run with
  zero-weight band path and LVHAR), bash-only run scripts, Slurm settings, cost estimates.
- Parsers for EIGENVAL, IBZKPT, LOCPOT and OUTCAR; vacuum level from the pore-centre potential;
  parabolic effective masses; `collect` and `compare` (MAE, RMSE, R², Spearman, Kendall).
- Dataset helpers for QMOF, CURATED COFs and CoRE MOF 2024.
- Command-line interface and synthetic outputs for laptop tutorials.
