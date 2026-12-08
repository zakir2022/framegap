# Conduction pathways

Charge can move through a framework along three kinds of network. FrameGap finds each one in
the periodic bond graph and measures how many independent lattice directions it spans.

## Bond graph

Bonds are covalent-radius contacts scaled by 1.15 (1.25 for metals, whose bonds to O and N are
long). H-H and metal-metal contacts are dropped. A bond records the lattice image of its second
atom, so walking along bonds can leave the cell.

## Dimensionality

A breadth-first walk over a connected sub-network gives every atom an image vector. Reaching an
atom again with a different image reveals a lattice translation that the network repeats along.
The **rank** of those translations is the dimensionality: 0 for a finite fragment, 1 for a chain,
2 for a layer, 3 for a 3D net (Larsen et al., *Phys. Rev. Mater.* 3, 034003 (2019), at fixed cutoffs).

## The three networks

**Through-bond (pi conjugation).** Atoms count as part of the pi system when:

* C, B or Si have at most three neighbours (sp2/sp);
* N has at most two non-metal neighbours, or three in a planar environment with at least two sp2
  neighbours (pyrrole, triarylamine, imide);
* O, S, Se or P have at most two non-metal neighbours, one of them sp2 (carbonyl, catecholate,
  thiophene, boronate);
* a metal has exactly four neighbours, all conjugated, in a square-planar arrangement (RMS out of
  plane ≤ 0.25 Å). This is the d-pi conjugation of Ni3(HITP)2, Cu3(HHTP)2, Ni-bis(dithiolene)
  polymers and metallophthalocyanine or porphyrin nodes.

**Pi-stacking.** Two conjugated atoms that are not bonded (and not within three bonds) form a
stacking contact when they are 3.0-4.0 Å apart and the line joining them is within 35° of the
local pi-plane normal at both atoms. Adding these contacts to the conjugated bonds can raise the
dimensionality: eclipsed 2D COFs go from 2D to 3D.

**Metal chains.** Metal ions joined through one-atom bridges (an N, O, S, Se, P or halide bonded to
two or more metals), as in the infinite rods of MOF-74 or the M-S chains of Fe2(DSBDC).

## Output

| Field | Meaning |
|---|---|
| `through_bond_dim` | dimensionality of the conjugated network (with d-pi metals) |
| `stacking_dim` | dimensionality of conjugated bonds plus stacking contacts |
| `metal_chain_dim` | dimensionality of the metal-bridge network |
| `overall_dim`, `dimensionality` | union of all three, as a number and as "0D"-"3D" |
| `pathway` | dominant pathway: `through-bond`, `metal-chain`, `pi-stacking` or `through-space` |
| `labels` | every network that adds an extended direction, strongest first |
| `conjugated_fraction`, `largest_conjugated_unit` | how much of the framework is conjugated |
| `dpi_metals`, `stacking_distance`, `n_stacking_contacts` | details |

## Limits

* The rules are geometric. A boronate ester counts as conjugated even though it couples the
  linkers weakly; imine and beta-ketoenamine linkages are treated the same way. The band-gap
  model sees the elements involved and learns their effect, and HSE06 checks settle the hits.
* Missing hydrogens make sp3 carbons look sp2. `framegap check` warns when a structure has carbon
  but no hydrogen.
* Disordered or partially occupied CIFs are rejected; resolve them first.
* Slipped stacking with offsets larger than about 35° from the normal is not counted.
