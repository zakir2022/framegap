# Band-gap model

## Descriptors (77)

| Group | Features |
|---|---|
| Composition (48) | mean, std, min, max over atoms of Z, period, group, Pauling electronegativity, first ionisation energy, electron affinity, covalent and van der Waals radii, polarisability, Mendeleev number, atomic weight and valence-electron count |
| Chemistry (14) | fractions of metals, transition metals, H, B, C, N, O, S/Se and halogens; number of metal species; mean formal d count (M2+) and fraction of open-shell d metals; mean and max electronegativity difference across metal-ligand bonds |
| Structure (15) | density, volume per atom, packing fraction, log N, mean coordination, metal coordination, fraction of sp3 carbon, conjugated fraction, size of the largest conjugated unit, the four pathway dimensionalities, d-pi metal fraction, stacking contacts per atom |

Element data come from the *mendeleev* package and are frozen in `framegap/data/elements.json`.

## Model

`GapModel` is a bootstrap ensemble (10 members by default) of histogram gradient-boosted trees.
The mean of the members is the predicted gap, clipped at 0 eV, and their standard deviation is the
uncertainty. It trains on 20,000 structures in a few minutes on a laptop CPU.

```python
from framegap.model import GapModel
m = GapModel(n_members=10).fit(X, y)
mu, sigma = m.predict(X_new)
cv = m.cross_validate(X, y, n_splits=5)   # mae, rmse, r2, spearman, kendall, uncertainty_error_spearman
```

`uncertainty_error_spearman` checks that the spread is informative: it is the rank correlation
between sigma and the absolute error in cross-validation.

## Training targets

QMOF provides PBE gaps for all structures and HSE06, HSE06* and HLE17 gaps for subsets. Train on
the level of theory you will compare against (`--target hse06` to match the HSE06 checks). PBE
models are more data-rich; if you train on PBE, report the PBE-to-HSE offset from the checked set.

## Fine-tuning on COFs

QMOF holds MOFs only. COFs differ (light elements, extended conjugation), so the model is
fine-tuned on COF gaps computed here:

```bash
framegap finetune gap_model.joblib cof_features.csv --labels cof_hse.csv --id-col name --label-col hse_gap --weight 5
```

Fine-tuning refits on QMOF plus the COF points, with the COF points counted `--weight` times in
the bootstrap. The model stores its training data, so this can be repeated as more COFs finish.
The `history` attribute records every step.

## Calibrated error bars

The spread of a bagged tree ensemble usually underestimates the real error.
Once HSE06 results come back, calibrate the model on them:

```bash
framegap calibrate gap_model.joblib screen.csv hse_results.csv
```

This fits one scale factor so that `ml_gap ± ml_gap_std` covers about 68 % of
new structures, and stores it in the model. The printed statistics are the
coverage at one and two sigma, and how well the spread ranks the actual errors
(Spearman). Calibrate on structures the model was not trained on, then
fine-tune with them.

## Choosing HSE06 checks that also improve the model

```bash
framegap bundle screen.csv --structures cofs/ -n 75 --explore 0.2 --done hse_results.csv
```

With `--explore 0.2`, 60 of the 75 checks still go round-robin to the top of
the three task rankings. The other 15 go to the structures whose predicted gap
is most uncertain, spread over descriptor space and away from structures
already computed (`selected_for = model` in the bundle). Their results are the
most useful points for the next fine-tuning round.

## Graph-network descriptors (MACE embeddings)

`framegap.embeddings` averages the per-atom invariant features of a pretrained
MACE model over each structure (mean and standard deviation) and appends them
to the 77 descriptors:

```python
from framegap.embeddings import mace_calculator, embed_files, train_embedding_model

calc = mace_calculator("medium")
E = embed_files(files, calc, cache="embeddings.npy")
model = train_embedding_model(X_descriptors, E, y)   # mean and spread, like GapModel
```

This needs `mace-torch`. Embedding a framework costs about one ML-potential
evaluation, so cache the matrix. The descriptor model stays the fast baseline.
Compare the two by cross-validation (`model.cross_validate(X, y)`) on the same
splits before switching.

## Screening pool

`framegap fetch core-mof-2024 data/` downloads the CoRE MOF 2024 structures from
Zenodo. They are the unlabelled pool to screen, next to the CURATED COFs.

