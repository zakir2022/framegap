"""Learned structure descriptors from a pretrained ML potential (graph-network option).

The hand-made descriptors of :mod:`framegap.features` are fast and easy to
read. A message-passing potential such as MACE-MP-0 has already learned a
representation of local chemistry from about 1.5 million DFT calculations;
averaging its per-atom invariant features over a structure gives a
descriptor that often transfers better to new chemistry. This is the
"graph network behind the same fit/predict interface" option: the pooled
embeddings are appended to the standard descriptors and a tree ensemble is
trained on both (:func:`train_embedding_model`).

Needs ``mace-torch`` (any MACE model with ``get_descriptors``) and reticore
0.4 or later. Embedding a framework takes about as long as one ML-potential
energy evaluation, so cache the matrix (:func:`embed_files` writes ``.npy``).
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

import numpy as np


def mace_calculator(model: str = "medium", device: str = "cpu"):
    """MACE-MP-0 calculator (``model`` = small / medium / large or a model file)."""
    if Path(model).exists():
        from mace.calculators import MACECalculator

        return MACECalculator(model_paths=model, device=device, default_dtype="float64")
    from mace.calculators import mace_mp

    return mace_mp(model=model, device=device, default_dtype="float64")


def embedding(atoms, calc) -> np.ndarray:
    """Mean and standard deviation over atoms of the invariant node features.

    ``calc`` is any object with ``get_descriptors(atoms, invariants_only=True)``
    returning an ``(n_atoms, n_features)`` array (MACE calculators do).
    """
    d = np.asarray(calc.get_descriptors(atoms, invariants_only=True), float)
    d = d.reshape(len(atoms), -1)
    return np.concatenate([d.mean(axis=0), d.std(axis=0)])


def embed_files(files: Sequence[str | Path], calc, cache: str | Path | None = None) -> np.ndarray:
    """Embedding matrix for structure files (rows in ``files`` order), optionally cached."""
    from .structure import read_structure

    if cache is not None and Path(cache).exists():
        X = np.load(cache)
        if len(X) == len(files):
            return X
    X = np.array([embedding(read_structure(f), calc) for f in files])
    if cache is not None:
        np.save(cache, X)
    return X


def train_embedding_model(X_descriptors, X_embedding, y, **kwargs):
    """Tree ensemble on standard descriptors plus pooled embeddings.

    Returns a :class:`reticore.ml.tabular.EnsembleRegressor` (mean and spread
    like :class:`framegap.model.GapModel`, gaps clipped at 0). ``kwargs`` go to
    the regressor (``n_members``, ``max_iter``, ...).
    """
    from reticore.ml.tabular import EnsembleRegressor

    from .features import FEATURE_NAMES

    Xd, Xe = np.asarray(X_descriptors, float), np.asarray(X_embedding, float)
    names = tuple(FEATURE_NAMES) + tuple(f"emb{i}" for i in range(Xe.shape[1]))
    X = np.hstack([Xd, Xe])
    return EnsembleRegressor(target="band_gap", feature_names=names, clip_min=0.0,
                             **kwargs).fit(X, y)
