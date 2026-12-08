# FAQ

**`check` says "contains carbon but no hydrogen".**
Hydrogens were probably stripped from the CIF, which makes sp3 carbons look sp2 and inflates the
conjugated fraction. Add hydrogens (e.g. with the CSD or `pymatgen`), unless the framework really
has none (carbon nitrides, graphdiyne).

**`partial occupancies; resolve disorder before screening`.**
Pick one ordered configuration (or use the CoRE MOF / CURATED COF version of the structure).

**A 2D COF comes out 2D, not 3D, even though it is stacked.**
Stacking contacts need 3.0-4.0 Å between conjugated atoms and a contact direction within 35° of the
ring normal. Slipped or AB-stacked models with large offsets fail that test, and that is the
intended answer: carriers then hop between layers rather than band-conduct.

**Screening is slow on huge cells.**
The cost grows with the number of atoms (a 4,000-atom COF takes about a minute). Use `-j` to run
in parallel; the CURATED COFs take about 4 minutes on 4 cores.

**`run.sh` stops with `set VASP_PP_PATH`.**
Export the folder that contains `potpaw_PBE/`: `export VASP_PP_PATH=/opt/vasp/paw`.

**VASP complains about an unknown tag HFRCUT.**
`HFRCUT` exists in VASP 6. On VASP 5.4, delete the line from `02_hse/INCAR`.

**The hybrid step does not converge.**
Start from the PBE WAVECAR (the default), keep `ALGO = All`, and lower `TIME` to 0.2. For metallic
or nearly metallic hits, set `ISMEAR = 0` with `SIGMA = 0.05`.

**`vacuum_reliable` is False.**
The largest pore is narrower than 3.5 Å in radius or the potential is not flat there. Band edges vs
vacuum are then not meaningful from the bulk calculation; build a slab with vacuum, or report gaps
and masses only.

**Effective masses look huge.**
The band is flat along that direction (common for stacked COFs in-plane vs out-of-plane). Check
`effective_masses.json` in the job folder for the per-direction values.

**How do I use QE instead of VASP?**
The HSE06 bundle writes VASP inputs only in this version. reticore's `write_qe` writes pw.x inputs
for PBE; a QE hybrid workflow is planned.

**Can I trust the ranking without HSE06?**
Use it to choose what to compute, not as a result. Report ML-vs-HSE06 metrics for the checked set
(see [Validation](validation.md)).
