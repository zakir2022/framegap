"""Regenerate src/framegap/data/elements.json from the mendeleev package.

Run once when the table needs updating:  pip install mendeleev; python scripts/make_elements_table.py
"""

import json
import math
from pathlib import Path

import mendeleev
from mendeleev import element
from mendeleev.fetch import fetch_ionization_energies, fetch_table


def _c(v):
    return None if v is None or (isinstance(v, float) and math.isnan(v)) else float(v)


def main() -> None:
    t = fetch_table("elements").set_index("atomic_number")
    ie = fetch_ionization_energies(degree=1)
    out = {}
    for z in range(1, 87):
        r = t.loc[z]
        try:
            nval = int(element(int(z)).nvalence())
        except Exception:
            nval = None
        out[r.symbol] = {
            "Z": int(z),
            "period": int(r.period),
            "group": None if r.group_id != r.group_id else int(r.group_id),
            "block": r.block,
            "en_pauling": _c(r.en_pauling),
            "en_allen": _c(r.en_allen),
            "ie1": _c(ie.loc[z].iloc[0]),
            "electron_affinity": _c(r.electron_affinity),
            "covalent_radius": _c(r.covalent_radius_pyykko) / 100,
            "vdw_radius": None if _c(r.vdw_radius) is None else _c(r.vdw_radius) / 100,
            "polarizability": _c(r.dipole_polarizability),
            "mendeleev_number": None if r.mendeleev_number != r.mendeleev_number else int(r.mendeleev_number),
            "atomic_weight": _c(r.atomic_weight),
            "n_valence": nval,
        }
    dest = Path(__file__).resolve().parents[1] / "src" / "framegap" / "data" / "elements.json"
    payload = {"source": f"mendeleev {mendeleev.__version__} (units: eV, Angstrom, bohr^3)", "elements": out}
    dest.write_text(json.dumps(payload, indent=0))


if __name__ == "__main__":
    main()
