# FrameGap manual

FrameGap finds conducting and semiconducting framework materials. It screens folders of
COF, MOF or framework-hybrid structures with an ML band-gap model and a conduction-pathway
classifier, ranks them for three tasks, and writes HSE06 jobs that verify the top hits on
a cluster. After the runs it reports band gaps, band edges against the vacuum level,
alignment with water-splitting and CO2-reduction potentials, and carrier effective masses.

| Page | Contents |
|---|---|
| [Installation](installation.md) | pip and conda installs, optional extras, the reticore dependency |
| [Quick start](quickstart.md) | the whole workflow in ten minutes |
| [Training on a desktop CPU](laptop.md) | QMOF model on a 6-core PC with 16 GB, on Windows, with timings |
| [Datasets](data.md) | QMOF, CURATED COFs and CoRE MOF 2024: download, layout, licenses |
| [Conduction pathways](pathways.md) | how the classifier decides, and its limits |
| [Band-gap model](model.md) | descriptors, training, uncertainty, fine-tuning on COFs |
| [Rankings](ranking.md) | conductor, photocatalyst and support scores |
| [HSE06 checks](hse.md) | job bundles, running on the server, parsing, vacuum level, effective masses |
| [Band alignment](alignment.md) | redox levels and the pH convention |
| [Validation](validation.md) | reference set and ML-vs-HSE metrics for the paper |
| [Command line](cli.md) | every subcommand and option |
| [Python API](api.md) | modules and main functions |
| [FAQ](faq.md) | common failures and how to fix them |

## Tutorials

All tutorials run on a laptop in a few minutes.

1. [Screen a folder of CIFs and read the ranking](tutorials/01_screen_and_rank.ipynb)
2. [Run an HSE06 check on one hit](tutorials/02_hse_check.ipynb)
3. [Plot band edges against redox potentials](tutorials/03_band_edges.ipynb)
4. [Classify a conduction pathway](tutorials/04_conduction_pathway.ipynb)

The [worked example](worked_example.md) reproduces the top-hits figure of the paper from
`screen.csv` and `hse_results.csv`.

## Citing

If FrameGap helps your research, please cite it: Zakir Ullah, *FrameGap: finding conducting and
semiconducting framework materials*, Zenodo, <https://doi.org/10.5281/zenodo.24993805>.
The README has a BibTeX entry, and `CITATION.cff` drives GitHub's "Cite this repository" button.
