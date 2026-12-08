<h1 align="center">FrameGap</h1>

<p align="center">
  <b>Find conducting and semiconducting COFs, MOFs and framework hybrids: ML band-gap screening, conduction pathways, band alignment and ready-to-run HSE06 checks.</b>
</p>

<p align="center">
  <a href="https://github.com/zakir2022/framegap/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/zakir2022/framegap/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Python" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-3776AB?logo=python&logoColor=white">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green"></a>
  <a href="https://pypi.org/project/framegap/"><img alt="PyPI" src="https://img.shields.io/pypi/v/framegap"></a>
  <img alt="Status" src="https://img.shields.io/badge/status-alpha-orange">
</p>

---

## Overview

Band-gap databases such as [QMOF](https://github.com/Andrew-S-Rosen/QMOF) tell you which
metal-organic frameworks have small gaps. They do not tell you whether charge can actually
*move* through the framework, which band edges line up with water splitting or CO2
reduction, or how heavy the carriers are, and they do not cover COFs.

**FrameGap ranks frameworks by how well they conduct, not just by band gap.** It

1. predicts band gaps with an uncertainty-aware ML model trained on QMOF and fine-tuned on COFs;
2. classifies the **conduction pathway** of every structure (through-bond pi conjugation,
   d-pi conjugated metal nodes, pi-stacking, metal-oxo chains, or hopping only) and gives it a
   **0D-3D dimensionality**;
3. ranks candidates for three tasks: **conductor**, **photocatalyst** and **electrocatalyst support**;
4. writes **HSE06 job bundles** for the top hits (PBE single point, then a hybrid run with a
   zero-weight band path and the electrostatic potential), which run with bash only;
5. parses the results into **band edges vs vacuum**, **alignment with redox potentials**,
   **carrier effective masses**, and ML-vs-HSE accuracy (MAE, Spearman, Kendall).

```
CIF folder ─► checks ─► conduction pathway (0D-3D) ─► descriptors ─► ML gap ± σ ─► task rankings
                                                                                       │
     hse_results.csv ◄─ parse: gap, edges vs vacuum, m*, alignment ◄─ HSE06 bundle ◄───┘
```

> [!NOTE]
> FrameGap 0.1.0 is an early (alpha) release; interfaces may still change. Structure handling,
> bond graphs and anchoring-site detection come from the shared core library **reticore**.

## Installation

```bash
pip install framegap            # also installs reticore, the shared core library
pip install "framegap[plot]"    # adds matplotlib for the figures
```

## Quick start

```bash
# 1. conduction pathways of a few structures
framegap pathway COF-5.cif Ni3HITP2.cif

# 2. train the band-gap model on QMOF (download once: framegap fetch qmof data/qmof)
framegap featurize data/qmof/relaxed_structures -o qmof_features.csv
framegap train qmof_features.csv --qmof data/qmof --target hse06 --cv 5 -o gap_model.joblib

# 3. screen a folder and rank it
framegap screen data/CURATED-COFs/cifs --model gap_model.joblib -o screen.csv

# 4. write HSE06 jobs for the top 75 hits, run them on the cluster, collect
framegap bundle screen.csv --structures data/CURATED-COFs/cifs -n 75 -o hse_bundle
#    (on the cluster)  cd hse_bundle && ./submit_all.sh
framegap collect hse_bundle -o hse_results.csv
framegap compare screen.csv hse_results.csv
```

The full manual, with tutorials, is in [`docs/`](docs/index.md). All inputs of the screen and the
HSE06 checks, and a script that regenerates them byte for byte, are in
[`reproducibility/`](reproducibility/README.md).

## What the pathway classifier looks for

| Pathway | Rule | Examples |
|---|---|---|
| through-bond | continuous network of sp2/sp atoms, including square-planar metals with four conjugated donors | Ni3(HITP)2, Cu3(HHTP)2, phthalocyanine COFs |
| pi-stacking | face-to-face contacts (3.0-4.0 Å, within 35° of the pi-plane normal) that add a periodic direction | the stacking axis of 2D COFs |
| metal-chain | metal ions linked by one-atom bridges (M-O-M, M-S-M) | MOF-74 rods, Fe2(DSBDC) |
| through-space | none of the above is extended | 3D COFs with sp3 nodes, discrete molecules |

The dimensionality of each network is the rank of the lattice translations it reaches through
the periodic bond graph.

## Citation

If you use FrameGap, please cite it (see [`CITATION.cff`](CITATION.cff)) and the datasets you
used: QMOF (Rosen et al., *Matter* 2021; *npj Comput. Mater.* 2022), CURATED COFs (Ongari et al.,
*ACS Cent. Sci.* 2019) and CoRE MOF 2024.

## Contributing and support

Bug reports, questions and pull requests are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md) for how to report a problem, set up a
development install and run the tests, and the [code of conduct](CODE_OF_CONDUCT.md).

## License

MIT. Example CIFs in `src/framegap/data/examples` come from CURATED COFs (MIT, see the NOTICE there).
