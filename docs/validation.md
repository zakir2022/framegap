# Validation

The paper's validation has two parts.

## 1. Known conductive and semiconducting frameworks

| Framework | Class | Expected pathway | Reference |
|---|---|---|---|
| Ni3(HITP)2 | 2D conductive MOF | through-bond 2D (d-pi) + pi-stacking → 3D | Sheberla et al., *J. Am. Chem. Soc.* 136, 8859 (2014) |
| Cu3(HHTP)2 | 2D conductive MOF | through-bond 2D (d-pi) + pi-stacking → 3D | Hmadeh et al., *Chem. Mater.* 24, 3511 (2012) |
| MPc COFs (NiPc, CuPc, ZnPc) | conjugated 2D COFs | through-bond 2D + pi-stacking | CURATED COFs 11010N2, 12060N2-12062N2 |
| COF-5 | boronate 2D COF, wide gap | through-bond 2D + pi-stacking (weak linkage) | CURATED COFs 05001N2 |
| COF-300 | 3D sp3 COF, insulating | through-space 0D | CURATED COFs 09000N3 |
| MOF-74 (Mg, Mn, Fe) | rod MOF | metal-chain 1D; the overall dimensionality can reach 3D because the phenoxide O both bridges metals and belongs to the linker's pi system | CoRE MOF 2024 |

Get the MOF CIFs from the CSD or CoRE MOF 2024 and put them, with the COF examples, in one folder:

```bash
framegap pathway validation/*.cif --json > validation_pathways.json
```

## 2. ML vs HSE06 on the checked set

After the HSE06 runs:

```bash
framegap compare screen.csv hse_results.csv            # MAE, RMSE, R², Spearman, Kendall
framegap compare screen.csv hse_results.csv --ref-key pbe_gap
```

Report MAE and both rank correlations: the screen is used to rank, so a good Spearman matters more
than a small MAE. Also report how often the true top 10 (by HSE06) are inside the ML top 50.

## Test suite

`pytest` checks the classifier on model systems with known answers (graphene 2D, graphite 3D via
stacking, polyacetylene 1D, stacked and separated benzene, diamond, a Zn-O chain and a Ni(N)4 d-pi
sheet), the effective-mass fit on parabolic bands (exact to 0.1 %), the vacuum-level search, the
redox table, and the bundle's `run.sh` end to end with a fake VASP executable.
