# Band alignment

Band edges are energies relative to the vacuum level (eV, negative numbers). A redox couple at
`U` V vs NHE sits at `-4.44 - U` eV on that scale (Trasatti, *Pure Appl. Chem.* 58, 955 (1986)).

| Couple | U at pH 7 (V vs NHE) | Needs |
|---|---|---|
| H+/H2 | -0.41 | CBM above |
| O2/H2O | +0.82 | VBM below |
| CO2/CO | -0.53 | CBM above |
| CO2/HCOOH | -0.61 | CBM above |
| CO2/HCHO | -0.48 | CBM above |
| CO2/CH3OH | -0.38 | CBM above |
| CO2/CH4 | -0.24 | CBM above |
| CO2/CO2•− | -1.90 (pH independent) | CBM above |

Values as tabulated by Habisreutinger, Schmidt-Mende and Stolarczyk, *Angew. Chem. Int. Ed.* 52,
7372 (2013). Proton-coupled couples shift by -0.0591 V per pH unit.

## Tasks

| Task | Couples |
|---|---|
| `water_splitting` | H+/H2 and O2/H2O |
| `hydrogen_evolution` | H+/H2 |
| `co2_to_co`, `co2_to_hcooh`, `co2_to_ch3oh`, `co2_to_ch4` | the CO2 couple and O2/H2O |

The task score is the smallest driving force over its couples: CBM minus the reduction level, or
the oxidation level minus VBM. Positive means every step is downhill.

```bash
framegap edges -5.9 -3.6 --ph 7
```

```python
from framegap.edges import align, task_score, plot_band_edges
task_score(-5.9, -3.6, "co2_to_co", pH=7)
plot_band_edges([("COF-A", -5.9, -3.6), ("COF-B", -6.3, -3.2)])
```

Thermodynamic alignment is necessary, not sufficient: overpotentials, exciton binding and
surface chemistry decide the rest. Use `margin=` in `task_score` to demand extra driving force.
