"""Example structures shipped with FrameGap (from CURATED COFs, MIT license).

==========  ==================  ==========================================
ID          Name                Why it is here
==========  ==================  ==========================================
05001N2     COF-5               boronate-ester 2D COF, eclipsed stacking
09000N3     COF-300             3D imine COF with sp3 nodes (no conjugated net)
11010N2     2D-NiPc-BTDA-COF    Ni-phthalocyanine COF (conductive-COF class)
11030N2     COF-366             porphyrin imine COF
12000N2     TpPa-1              beta-ketoenamine COF
12061N2     CuPc-COF            Cu-phthalocyanine boronate COF
==========  ==================  ==========================================

Source: Ongari et al., ACS Cent. Sci. 5, 1663 (2019),
https://github.com/danieleongari/CURATED-COFs (MIT license, (c) 2023 Daniele Ongari).
"""

from __future__ import annotations

from importlib import resources
from pathlib import Path

EXAMPLES = {
    "05001N2": "COF-5",
    "09000N3": "COF-300",
    "11010N2": "2D-NiPc-BTDA-COF",
    "11030N2": "COF-366",
    "12000N2": "TpPa-1",
    "12061N2": "CuPc-COF",
}


def example_dir() -> Path:
    """Folder that holds the example CIFs."""
    return Path(str(resources.files("framegap.data.examples")))


def example_path(cof_id: str) -> Path:
    if cof_id not in EXAMPLES:
        raise KeyError(f"unknown example {cof_id!r}; choose from {sorted(EXAMPLES)}")
    return example_dir() / f"{cof_id}.cif"
