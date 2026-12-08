# Installation

FrameGap needs Python 3.11 or newer. Its dependencies are ASE, NumPy, SciPy,
scikit-learn, joblib and **reticore**, the shared core library for structure
handling and bond graphs.

## pip

```bash
python -m venv .venv && source .venv/bin/activate
pip install reticore
pip install framegap            # once released; until then: pip install -e . from a clone
pip install "framegap[plot]"    # adds matplotlib for the band-edge and top-hits figures
```

While reticore is not on PyPI, install it from its wheel or repository first, e.g.
`pip install reticore-0.1.1-py3-none-any.whl`.

## conda

```bash
conda create -n framegap -c conda-forge python=3.12 ase numpy scipy scikit-learn joblib matplotlib
conda activate framegap
pip install reticore framegap
```

## On the cluster

The HSE06 bundles need **only bash and awk** on the cluster, plus VASP and its PAW
datasets. FrameGap itself is not needed there. Install it on the cluster only if you
want to run `framegap collect` next to the outputs instead of copying them back.

## Development install

```bash
git clone https://github.com/zakir2022/framegap && cd framegap
pip install -e ".[dev,plot]"
pytest -q
ruff check src tests
```

## Building the manual

```bash
pip install -e ".[docs]"
mkdocs serve           # live preview at http://127.0.0.1:8000
mkdocs build           # static site in site/
python scripts/build_pdf_manual.py   # FrameGap-manual.pdf (needs pandoc and Chrome or Chromium)
```
