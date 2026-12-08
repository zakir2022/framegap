"""FrameGap: find conducting and semiconducting COFs, MOFs and framework hybrids.

FrameGap screens framework structures for electronic conduction. It combines an
ML band-gap model (with uncertainty), a conduction-pathway classifier
(through-bond, pi-stacking, metal chains or through-space, with a 0D-3D
dimensionality label), band-edge alignment against water-splitting and CO2
reduction potentials, carrier effective masses, task-specific rankings, and
ready-to-run HSE06 job bundles for verifying the top hits.
"""

from .graph import BondGraph, build_graph, periodic_dimensionality
from .pathway import PathwayResult, classify_pathway
from .structure import read_structure

__version__ = "0.1.0.dev0"

__all__ = [
    "BondGraph",
    "PathwayResult",
    "__version__",
    "build_graph",
    "classify_pathway",
    "periodic_dimensionality",
    "read_structure",
]
