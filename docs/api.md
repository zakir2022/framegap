# Python API

| Module | Main objects |
|---|---|
| `framegap.structure` | `read_structure`, `check_structure`, `iter_structure_files` |
| `framegap.graph` | `build_graph`, `components`, `periodic_dimensionality`, `merge` |
| `framegap.pathway` | `classify_pathway` → `PathwayResult`; `conjugated_atoms`, `dpi_metals`, `stacking_contacts`, `metal_chain_graph` |
| `framegap.features` | `featurize`, `feature_matrix`, `FEATURE_NAMES` |
| `framegap.model` | `GapModel` (`fit`, `finetune`, `predict`, `cross_validate`, `save`, `load`), `regression_metrics` |
| `framegap.screen` | `process_structure`, `featurize_files`, `predict_rows`, `screen_folder` |
| `framegap.rank` | `RankingWeights`, `rank`, `select_for_hse`, per-task score functions |
| `framegap.edges` | `COUPLES`, `TASKS`, `absolute_level`, `align`, `task_score`, `plot_band_edges` |
| `framegap.bands` | `band_edges` → `BandEdges`; `effective_masses` → `EffectiveMass` |
| `framegap.vasp` | `read_eigenval`, `read_ibzkpt`, `read_locpot`, `vacuum_level`, `write_zero_weight_kpoints` |
| `framegap.bundle` | `write_bundle`, `write_job`, `ClusterConfig`, `band_path`, `kpoint_grid` |
| `framegap.parse` | `parse_job`, `collect`, `compare`, `read_csv`, `write_csv` |
| `framegap.datasets` | `fetch_qmof`, `fetch_core_mof_2024`, `fetch_curated_cofs`, `qmof_labels`, `labels_from_csv` |
| `framegap.examples` | `example_dir`, `example_path`, `EXAMPLES` |
| `framegap.synthetic` | `write_synthetic_job` (model outputs for tutorials and tests) |

## Reference

::: framegap.pathway

::: framegap.features

::: framegap.model

::: framegap.embeddings

::: framegap.rank

::: framegap.edges

::: framegap.bands

::: framegap.vasp

::: framegap.bundle

::: framegap.parse
