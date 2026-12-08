# HSE06 checks

## What a bundle contains

```
hse_bundle/
├── manifest.json        structures, ML predictions, settings, cost estimate
├── cluster.json         scheduler settings used for run.sh
├── submit_all.sh        sbatch every job without a FINISHED file
├── README.txt
└── <name>/
    ├── structure.cif  POTCAR.spec  meta.json  run.sh
    ├── 00_relax/        (with --relax) PBE-D3(BJ), ISIF = 3
    ├── KPOINTS.path  path.json      high-symmetry path and its segments
    ├── 01_pbe/          PBE single point: PBE gap, IBZKPT, WAVECAR, CHGCAR
    ├── 02_hse/          HSE06 single point, LVHAR (+ zero-weight band path for small cells)
    └── 03_pbe_bands/    PBE band structure along the path (effective masses)
```

## The calculation

1. **Optional relaxation** (`--relax`): PBE-D3(BJ), positions and cell, 600 eV. Use it for
   experimental geometries (CoRE MOF). CURATED COFs and QMOF are already DFT-optimised.
2. **PBE single point** on a Gamma-centred mesh with `n_i = ceil(20 Å / a_i)`. It gives the PBE gap,
   the irreducible k-points (`IBZKPT`) and a WAVECAR to start the hybrid run.
3. **Hybrid single point.** HSE06 (`HFSCREEN = 0.2`, `AEXX = 0.25`; `0.10` for HSE06*) from the PBE
   WAVECAR, with `HFRCUT = -1`, `ALGO = All` and `LVHAR = .TRUE.`. It gives the hybrid gap and band
   edges. For cells of up to 60 atoms (`--hse-bands auto`, the default) `run.sh` also merges
   `IBZKPT` with the band path (`KPOINTS.path`, Setyawan-Curtarolo path, 10 points per Å⁻¹, at least
   4 per segment) as zero-weight k-points, as on the VASP wiki page *Band-structure calculation using
   hybrid functionals*. Every zero-weight point costs as much as a mesh point, so for large cells
   this is switched off.
4. **PBE band structure** (`ICHARG = 11`) along the same path from the PBE charge density. It is
   cheap at any size and supplies effective masses when the hybrid run has no path. PBE and HSE06
   masses usually agree within 10-20 % for organic frameworks; `mass_source` in the results says
   which was used.

Spin polarisation is switched on only when the structure holds an open-shell transition metal
(formal M2+ d count 1-9); initial moments follow the d count.

### POTCARs

`POTCAR.spec` lists one PAW dataset per species in POSCAR order, using the VASP-recommended
choices (e.g. `Ti_sv`, `Cu`, `Zn`, `Zr_sv`). `run.sh` concatenates them from
`$VASP_PP_PATH/potpaw_PBE/<name>/POTCAR`. Edit `POTCAR.spec` if your group uses other sets.

### Cluster settings

Pass a JSON file to `framegap bundle --cluster cluster.json`:

```json
{"nodes": 2, "ntasks_per_node": 64, "walltime": "72:00:00", "partition": "normal",
 "account": "myproject", "modules": ["module load intel/2023 vasp/6.4.3"],
 "vasp_cmd": "srun vasp_std"}
```

`VASP_CMD` can also be overridden at run time: `VASP_CMD="mpirun -np 128 vasp_std" sbatch run.sh`.
Each step is skipped when its OUTCAR already ends cleanly, so a job can be resubmitted after a
timeout.

## Cost

`manifest.json` holds a deliberately rough estimate per job: about 1,000 core-hours for a 150-atom
cell at Gamma, scaling as N^2.5 and linearly with the number of k-points in the hybrid run
(including zero-weight path points). Large COF cells (500-1,000 atoms) dominate the budget. To cut
cost: `--primitive` (undoes stored supercells: many CURATED COFs are doubled along c), `--functional hse06*`, `--hse-bands no`, fewer structures, or `NKRED = 2` in `02_hse/INCAR`
for dense meshes. Check the total in `manifest.json` before submitting.

## Parsing

```bash
framegap parse hse_bundle/<name>          # one job, prints JSON and writes result.json
framegap collect hse_bundle -o hse_results.csv
```

| Field | Meaning |
|---|---|
| `pbe_gap`, `hse_gap`, `hse_gap_mesh` | gaps (eV); `hse_gap` uses mesh and path points |
| `direct`, `direct_gap` | whether the gap is direct; smallest direct gap |
| `vacuum`, `vacuum_spread`, `pore_radius`, `vacuum_reliable` | vacuum level from the pore centre |
| `vbm_vs_vacuum`, `cbm_vs_vacuum` | band edges relative to vacuum (eV) |
| `align_<task>` | smallest redox driving force for a task (eV, ≥ 0 means feasible) |
| `hole_mass`, `electron_mass` | lightest directional effective mass (mₑ) |
| `hole_mass_avg`, `electron_mass_avg` | harmonic mean of the directional masses (conductivity mass) |
| `mass_source` | `hse06` (hybrid band path) or `pbe` (03_pbe_bands) |

### Vacuum level in a porous solid

The electrostatic potential (`LOCPOT`) is averaged in a 1.5 Å sphere around the point farthest from
any nucleus, following Butler, Hendon and Walsh, *J. Am. Chem. Soc.* 136, 2703 (2014). The result is
flagged unreliable when that point is closer than 3.5 Å to an atom or the potential varies by more
than 0.05 eV inside the sphere. Dense or narrow-pore frameworks then need a slab calculation instead.

### Effective masses

At the VBM and CBM, a parabola `E = E0 + c|Δk|²` is fit to the extremum and the next three path
points in every direction that leaves it, giving `m* = ħ²/(2mₑc) = 3.810/c` (c in eV Å²). Flat
bands give large masses; directions where the band is not parabolic over three points should be
refined with a denser path.

## QuantumATK instead of VASP

Where only QuantumATK is available, `framegap bundle-atk` converts a VASP bundle into
QuantumATK scripts with the same structures, k-mesh and band path (needs reticore ≥ 0.3.1):

```bash
framegap bundle-atk hse_bundle -o atk_bundle [--relax] [--tier1-max-atoms 220] [--cluster atk_cluster.json]
```

Each structure gets `atk_pbe/` (PBE SCF and band gap) and `atk_hse/` (HSE06 SCF and band gap,
LCAO with the PseudoDojo Medium basis); `--relax` adds a PBE cell relaxation first and both
single points start from its result. `submit_all.sh 1` runs the cells up to the atom limit and
`submit_all.sh 2` the larger ones. Run the `smoke/` jobs once on a new installation:
`atk_api.log` in each shows which QuantumATK API spelling was used. `framegap collect` reads
`atk_hse/atk_result.json` (gap, VBM and CBM relative to the Fermi level). There is no vacuum
alignment and no effective mass in this route.
