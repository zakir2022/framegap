# QuantumATK job written by reticore. Run: atkpython atk.py > atk.log
# (or mpiexec -n N atkpython atk.py). Results: atk_result.json
SETTINGS = {'basis': 'Medium',
 'density_mesh_cutoff_ha': 105.0,
 'pw_cutoff_ha': 40.0,
 'smearing_ev': 0.05,
 'scf_tolerance': 1e-05,
 'scf_max_steps': 200,
 'scf_damping': 0.1,
 'fmax': 0.03,
 'max_steps': 300,
 'symbols': ['C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'N',
             'N',
             'N',
             'N',
             'S',
             'S',
             'S',
             'S',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'H',
             'Ni'],
 'element_names': ['Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Sulfur',
                   'Sulfur',
                   'Sulfur',
                   'Sulfur',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Nickel'],
 'positions': [[3.72670375, 1.22062808, 12.45674388],
               [0.14829625, 18.14827192, 12.45674388],
               [3.72670375, 18.14827192, 18.11945612],
               [0.14829625, 1.22062808, 18.11945612],
               [3.7820775, 1.23147466, 13.87058737],
               [0.0929225, 18.13742534, 13.87058737],
               [3.7820775, 18.13742534, 16.70561263],
               [0.0929225, 1.23147466, 16.70561263],
               [3.75499125, 2.42382415, 14.60686226],
               [0.12000875, 16.94507585, 14.60686226],
               [3.75499125, 16.94507585, 15.96933774],
               [0.12000875, 2.42382415, 15.96933774],
               [3.52256875, 2.41820717, 11.58409913],
               [0.35243125, 16.95069283, 11.58409913],
               [3.52256875, 16.95069283, 18.99210087],
               [0.35243125, 2.41820717, 18.99210087],
               [3.5157875, 3.6237275, 18.82668363],
               [0.3592125, 15.7451725, 18.82668363],
               [3.5157875, 15.7451725, 11.74982214],
               [0.3592125, 3.6237275, 11.74982214],
               [3.61091875, 4.64272533, 19.7803553],
               [0.26408125, 14.72617467, 19.7803553],
               [3.61091875, 14.72617467, 10.7958447],
               [0.26408125, 4.64272533, 10.7958447],
               [0.452135, 4.43644654, 20.96365424],
               [3.422865, 14.93245346, 20.96365424],
               [0.452135, 14.93245346, 9.61254576],
               [3.422865, 4.43644654, 9.61254576],
               [1.1897025, 3.25203831, 21.11775829],
               [2.6852975, 16.11686169, 21.11775829],
               [1.1897025, 16.11686169, 9.45844171],
               [2.6852975, 3.25203831, 9.45844171],
               [1.1537425, 2.27255304, 20.13962565],
               [2.7212575, 17.09634696, 20.13962565],
               [1.1537425, 17.09634696, 10.43657435],
               [2.7212575, 2.27255304, 10.43657435],
               [3.8124575, 9.0082817, 3.04814138],
               [0.0625425, 10.3606183, 3.04814138],
               [3.8124575, 10.3606183, 27.52805862],
               [0.0625425, 9.0082817, 27.52805862],
               [0.2483875, 11.26611437, 4.22685389],
               [3.6266125, 8.10278563, 4.22685389],
               [0.2483875, 8.10278563, 26.34934611],
               [3.6266125, 11.26611437, 26.34934611],
               [1.0288125, 12.42999158, 4.05685022],
               [2.8461875, 6.93890843, 4.05685022],
               [1.0288125, 6.93890843, 26.51934978],
               [2.8461875, 12.42999158, 26.51934978],
               [1.1270825, 13.38526572, 5.05974958],
               [2.7479175, 5.98363428, 5.05974958],
               [1.1270825, 5.98363428, 25.51645042],
               [2.7479175, 13.38526572, 25.51645042],
               [0.51022125, 13.17356365, 6.29258196],
               [3.36477875, 6.19533635, 6.29258196],
               [0.51022125, 6.19533635, 24.28361804],
               [3.36477875, 13.17356365, 24.28361804],
               [3.628085, 12.01414129, 6.49560793],
               [0.246915, 7.35475871, 6.49560793],
               [3.628085, 7.35475871, 24.08059207],
               [0.246915, 12.01414129, 24.08059207],
               [3.45475625, 11.10477144, 5.45112494],
               [0.42024375, 8.26412856, 5.45112494],
               [3.45475625, 8.26412856, 25.12507506],
               [0.42024375, 11.10477144, 25.12507506],
               [0.63894875, 5.16568563, 23.25503467],
               [3.23605125, 14.20321437, 23.25503467],
               [0.63894875, 14.20321437, 7.32116533],
               [3.23605125, 5.16568563, 7.32116533],
               [0.0, 0.0, 14.57689759],
               [0.0, 0.0, 15.99930241],
               [0.0, 0.0, 11.79476915],
               [0.0, 0.0, 18.78112509],
               [3.52055375, 5.40934639, 8.56408786],
               [0.35444625, 13.95955361, 8.56408786],
               [3.52055375, 13.95955361, 22.0124179],
               [0.35444625, 5.40934639, 22.0124179],
               [3.8519825, 11.27599251, 1.48844942],
               [0.0230175, 8.09290749, 1.48844942],
               [3.8519825, 8.09290749, 29.08775058],
               [0.0230175, 11.27599251, 29.08775058],
               [3.576315, 3.38219732, 14.15494603],
               [0.298685, 15.98670268, 14.15494603],
               [3.576315, 15.98670268, 16.42125397],
               [0.298685, 3.38219732, 16.42125397],
               [2.79577375, 3.74555788, 18.02925633],
               [1.07922625, 15.62334212, 18.02925633],
               [2.79577375, 15.62334212, 12.54663791],
               [1.07922625, 3.74555788, 12.54663791],
               [3.02664625, 5.54589714, 19.65376984],
               [0.84835375, 13.82300286, 19.65376984],
               [3.02664625, 13.82300286, 10.92243016],
               [0.84835375, 5.54589714, 10.92243016],
               [1.82345875, 3.07810559, 21.97450342],
               [2.05154125, 16.29079441, 21.97450342],
               [1.82345875, 16.29079441, 8.60169658],
               [2.05154125, 3.07810559, 8.60169658],
               [1.7467725, 1.3804215, 20.29525851],
               [2.1282275, 17.9884785, 20.29525851],
               [1.7467725, 17.9884785, 10.28094149],
               [2.1282275, 1.3804215, 10.28094149],
               [1.57778375, 12.61302768, 3.14323336],
               [2.29721625, 6.75587232, 3.14323336],
               [1.57778375, 6.75587232, 27.43296664],
               [2.29721625, 12.61302768, 27.43296664],
               [1.721275, 14.27429823, 4.8833249],
               [2.153725, 5.09460177, 4.8833249],
               [1.721275, 5.09460177, 25.69256934],
               [2.153725, 14.27429823, 25.69256934],
               [3.10949375, 11.846794, 7.43123965],
               [0.76550625, 7.522106, 7.43123965],
               [3.10949375, 7.522106, 23.14496035],
               [0.76550625, 11.846794, 23.14496035],
               [2.77546875, 10.2990252, 5.60278289],
               [1.09953125, 9.0698748, 5.60278289],
               [2.77546875, 9.0698748, 24.97341711],
               [1.09953125, 10.2990252, 24.97341711],
               [0.9570475, 4.18484453, 23.57791934],
               [2.9179525, 15.18405547, 23.57791934],
               [0.9570475, 15.18405547, 6.99828066],
               [2.9179525, 4.18484453, 6.99828066],
               [0.0, 0.0, 10.71267743],
               [0.0, 0.0, 19.86352257],
               [0.0, 9.68445, 30.5762]],
 'cell': [[3.875, 0.0, 0.0], [0.0, 19.3689, 0.0], [0.0, 0.0, 30.5762]],
 'periodic': True,
 'kpts': [6, 2, 1],
 'mode': 'lcao',
 'functional': 'HSE06',
 'task': 'scf',
 'spin': True,
 'scaled_spins': [0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.5],
 'unpaired': None,
 'hubbard': {},
 'hubbard_shell_index': {},
 'dispersion': False,
 'charge': 0,
 'fixed': [],
 'band_gap': True,
 'structure_from': None,
 'slab': False,
 'band_gap_kpoints': [[0.0, 0.0, 0.0],
                      [0.0, 0.5, 0.0],
                      [0.166667, 0.0, 0.0],
                      [0.166667, 0.5, 0.0],
                      [0.333333, 0.0, 0.0],
                      [0.333333, 0.5, 0.0],
                      [0.5, 0.0, 0.0],
                      [0.5, 0.5, 0.0],
                      [0.666667, 0.0, 0.0],
                      [0.666667, 0.5, 0.0],
                      [0.833333, 0.0, 0.0],
                      [0.833333, 0.5, 0.0],
                      [0.0, 0.0, 0.0],
                      [0.055556, 0.0, 0.0],
                      [0.111111, 0.0, 0.0],
                      [0.166667, 0.0, 0.0],
                      [0.222222, 0.0, 0.0],
                      [0.277778, 0.0, 0.0],
                      [0.333333, 0.0, 0.0],
                      [0.388889, 0.0, 0.0],
                      [0.444444, 0.0, 0.0],
                      [0.5, 0.0, 0.0],
                      [0.5, 0.0, 0.0],
                      [0.5, 0.166667, 0.0],
                      [0.5, 0.333333, 0.0],
                      [0.5, 0.5, 0.0],
                      [0.5, 0.5, 0.0],
                      [0.444444, 0.5, 0.0],
                      [0.388889, 0.5, 0.0],
                      [0.333333, 0.5, 0.0],
                      [0.277778, 0.5, 0.0],
                      [0.222222, 0.5, 0.0],
                      [0.166667, 0.5, 0.0],
                      [0.111111, 0.5, 0.0],
                      [0.055556, 0.5, 0.0],
                      [0.0, 0.5, 0.0],
                      [0.0, 0.5, 0.0],
                      [0.0, 0.333333, 0.0],
                      [0.0, 0.166667, 0.0],
                      [0.0, 0.0, 0.0],
                      [0.0, 0.0, 0.0],
                      [0.0, 0.0, 0.166667],
                      [0.0, 0.0, 0.333333],
                      [0.0, 0.0, 0.5],
                      [0.0, 0.0, 0.5],
                      [0.055556, 0.0, 0.5],
                      [0.111111, 0.0, 0.5],
                      [0.166667, 0.0, 0.5],
                      [0.222222, 0.0, 0.5],
                      [0.277778, 0.0, 0.5],
                      [0.333333, 0.0, 0.5],
                      [0.388889, 0.0, 0.5],
                      [0.444444, 0.0, 0.5],
                      [0.5, 0.0, 0.5],
                      [0.5, 0.0, 0.5],
                      [0.5, 0.166667, 0.5],
                      [0.5, 0.333333, 0.5],
                      [0.5, 0.5, 0.5],
                      [0.5, 0.5, 0.5],
                      [0.444444, 0.5, 0.5],
                      [0.388889, 0.5, 0.5],
                      [0.333333, 0.5, 0.5],
                      [0.277778, 0.5, 0.5],
                      [0.222222, 0.5, 0.5],
                      [0.166667, 0.5, 0.5],
                      [0.111111, 0.5, 0.5],
                      [0.055556, 0.5, 0.5],
                      [0.0, 0.5, 0.5],
                      [0.0, 0.5, 0.5],
                      [0.0, 0.333333, 0.5],
                      [0.0, 0.166667, 0.5],
                      [0.0, 0.0, 0.5],
                      [0.0, 0.5, 0.0],
                      [0.0, 0.5, 0.166667],
                      [0.0, 0.5, 0.333333],
                      [0.0, 0.5, 0.5],
                      [0.5, 0.0, 0.5],
                      [0.5, 0.0, 0.333333],
                      [0.5, 0.0, 0.166667],
                      [0.5, 0.0, 0.0],
                      [0.5, 0.5, 0.0],
                      [0.5, 0.5, 0.166667],
                      [0.5, 0.5, 0.333333],
                      [0.5, 0.5, 0.5]]}
SETTINGS['positions'] = __import__('numpy').array(SETTINGS['positions'])
SETTINGS['cell'] = SETTINGS['cell'] and __import__('numpy').array(SETTINGS['cell'])
SETTINGS['fixed'] = SETTINGS['fixed'] or []

"""Runner part of a reticore QuantumATK job script (run with ``atkpython``).

reticore writes ``atk.py`` as ``SETTINGS = {...}`` followed by this file. It is
plain atkpython: it builds the configuration, the LCAO or plane-wave
calculator (PBE or HSE06, spin, DFT+U, D3), relaxes or runs an SCF, and
writes ``atk_result.json`` (energy in eV, forces, moments, convergence) for
reticore to parse. Calls whose spelling changed between QuantumATK versions
go through small helpers that try the known spellings and log which one
worked (``atk_api.log``); run ``smoke_test.py`` once on a new installation.
"""

import json
import math
import time
import traceback

S = SETTINGS
_API_LOG = []


def _log(msg):
    _API_LOG.append(msg)
    print("[reticore] " + msg)


def _first(label, *options):
    """Return the first option (a zero-argument callable) that does not raise."""
    errors = []
    for k, opt in enumerate(options):
        try:
            out = opt()
            _log("%s: variant %d ok" % (label, k))
            return out
        except Exception as e:  # noqa: BLE001 - version differences
            errors.append("variant %d: %s" % (k, e))
    raise RuntimeError("%s failed in every known spelling:\n  " % label + "\n  ".join(errors))


def _element(symbol, name):
    el = getattr(PeriodicTable, name, None)
    if el is not None:
        return el
    for attr in dir(PeriodicTable):
        cand = getattr(PeriodicTable, attr)
        try:
            if cand.symbol() == symbol:
                return cand
        except Exception:
            pass
    raise KeyError("QuantumATK has no element %s (%s)" % (name, symbol))


# --------------------------------------------------------------------- structure
if S.get("structure_from"):
    # continue from an earlier step's relaxed structure (e.g. ../atk_relax/atk_result.json)
    import os

    if os.path.exists(S["structure_from"]):
        with open(S["structure_from"]) as fh:
            prev = json.load(fh)
        if prev.get("positions") and prev.get("converged"):
            S["positions"] = __import__("numpy").array(prev["positions"])
            if prev.get("cell") is not None:
                S["cell"] = __import__("numpy").array(prev["cell"])
            print("[reticore] structure taken from " + S["structure_from"])
        else:
            raise RuntimeError(S["structure_from"] + " is not a converged run")
elements = [_element(s, n) for s, n in zip(S["symbols"], S["element_names"])]
coords = S["positions"] * Angstrom
if S["periodic"]:
    cell = S["cell"]
    lattice = UnitCell(cell[0] * Angstrom, cell[1] * Angstrom, cell[2] * Angstrom)
    configuration = BulkConfiguration(
        bravais_lattice=lattice, elements=elements, cartesian_coordinates=coords
    )
else:
    configuration = MoleculeConfiguration(elements=elements, cartesian_coordinates=coords)

# --------------------------------------------------------------------- exchange-correlation
spin = S["spin"]
functional = S["functional"].upper()
hubbard = S["hubbard"]  # {symbol: U in eV}, Dudarev U_eff on the d (or f) shell


def _xc():
    if functional == "HSE06":
        return _first(
            "HSE06 exchange-correlation",
            lambda: SHybridGGA.HSE06 if spin else HybridGGA.HSE06,
            lambda: ExchangeCorrelation(
                exchange=HSE06Exchange, correlation=PerdewBurkeErnzerhofCorrelation,
                number_of_spins=2 if spin else 1),
            lambda: HybridGGA.HSE06,
        )
    if hubbard:
        return _first(
            "PBE+U exchange-correlation",
            lambda: ExchangeCorrelation(
                exchange=PerdewBurkeErnzerhofExchange,
                correlation=PerdewBurkeErnzerhofCorrelation,
                hubbard_term=Dual, number_of_spins=2 if spin else 1),
            lambda: (SGGA.PBE if spin else GGA.PBE)(hubbard_term=Dual),
        )
    return SGGA.PBE if spin else GGA.PBE


exchange_correlation = _xc()

# --------------------------------------------------------------------- numerical settings
na, nb, nc = S["kpts"]
k_point_sampling = MonkhorstPackGrid(na=na, nb=nb, nc=nc)
occupation = _first(
    "occupation method",
    lambda: GaussianSmearing(S["smearing_ev"] * eV),
    lambda: FermiDirac(S["smearing_ev"] * eV),
)
if S["mode"] == "lcao":
    numerical_accuracy_parameters = NumericalAccuracyParameters(
        density_mesh_cutoff=S["density_mesh_cutoff_ha"] * Hartree,
        k_point_sampling=k_point_sampling,
        occupation_method=occupation,
    )
else:
    numerical_accuracy_parameters = _first(
        "plane-wave numerical accuracy",
        lambda: NumericalAccuracyParameters(
            k_point_sampling=k_point_sampling, occupation_method=occupation,
            wave_function_cutoff=S["pw_cutoff_ha"] * Hartree),
        lambda: NumericalAccuracyParameters(
            k_point_sampling=k_point_sampling, occupation_method=occupation),
    )
iteration_control_parameters = IterationControlParameters(
    tolerance=S["scf_tolerance"], max_steps=S["scf_max_steps"],
    damping_factor=S["scf_damping"],
)


def _basis_with_u(basis_set):
    """LCAO basis set with U_eff on the d shell of each element in ``hubbard``."""
    if not hubbard:
        return basis_set
    sym_of = {}
    for el in set(elements):
        sym_of[el] = el.symbol()
    shell_indices, atom_u = {}, {}
    for el, sym in sym_of.items():
        if sym in hubbard:
            shell_indices[el] = [S["hubbard_shell_index"].get(sym, 3)]
    for i, sym in enumerate(S["symbols"]):
        if sym in hubbard:
            atom_u[i] = hubbard[sym] * eV
    u_list = [atom_u.get(i, 0.0 * eV) for i in range(len(S["symbols"]))]

    def local(values):
        global configuration
        cfg, new_basis = createLocalDFTUBasisSet(
            configuration=configuration, basis_set=basis_set,
            shell_indices=shell_indices, atom_u_values=values)
        configuration = cfg
        return new_basis

    return _first("DFT+U basis set", lambda: local(atom_u), lambda: local(u_list))


def _dispersion():
    if not S["dispersion"]:
        return None
    return _first(
        "D3(BJ) dispersion",
        lambda: GrimmeDFTD3(exchange_correlation=exchange_correlation, damping="BJ"),
        lambda: GrimmeDFTD3(exchange_correlation=exchange_correlation),
        lambda: GrimmeDFTD3(),
    )


def _slab_poisson_solver():
    """Slab along z: Neumann (zero field) at both vacuum ends, the QuantumATK
    counterpart of a dipole correction. None for bulk or when unavailable."""
    if not S.get("slab"):
        return None
    try:
        return _first(
            "slab Poisson solver (Neumann along z)",
            lambda: MultigridSolver(boundary_conditions=[
                [PeriodicBoundaryCondition(), PeriodicBoundaryCondition()],
                [PeriodicBoundaryCondition(), PeriodicBoundaryCondition()],
                [NeumannBoundaryCondition(), NeumannBoundaryCondition()]]),
            lambda: MultigridSolver(boundary_conditions=[
                [PeriodicBoundaryCondition, PeriodicBoundaryCondition],
                [PeriodicBoundaryCondition, PeriodicBoundaryCondition],
                [NeumannBoundaryCondition, NeumannBoundaryCondition]]),
        )
    except RuntimeError as e:
        _log("no slab boundary conditions, running fully periodic: %s" % e)
        return None


def _calculator():
    disp = _dispersion()
    extra = {}
    if S["charge"]:
        extra["charge"] = S["charge"]
    if S["mode"] == "lcao":
        basis_set = _basis_with_u(getattr(BasisGGAPseudoDojo, S["basis"]))
        kw = dict(exchange_correlation=exchange_correlation, basis_set=basis_set,
                  numerical_accuracy_parameters=numerical_accuracy_parameters,
                  iteration_control_parameters=iteration_control_parameters, **extra)
        solver = _slab_poisson_solver()
        if solver is not None:
            kw["poisson_solver"] = solver
        if disp is None:
            return LCAOCalculator(**kw)
        return _first("LCAO calculator with dispersion",
                      lambda: LCAOCalculator(correction_extension=disp, **kw),
                      lambda: LCAOCalculator(dispersion_correction=disp, **kw))
    kw = dict(exchange_correlation=exchange_correlation,
              numerical_accuracy_parameters=numerical_accuracy_parameters,
              iteration_control_parameters=iteration_control_parameters, **extra)
    if hubbard:
        _log("DFT+U is set up for LCAO only; the plane-wave run ignores it")
    calc = _first(
        "plane-wave calculator",
        lambda: PlaneWaveCalculator(wave_function_cutoff=S["pw_cutoff_ha"] * Hartree,
                                    **dict(kw, **({"correction_extension": disp} if disp else {}))),
        lambda: PlaneWaveCalculator(**dict(kw, **({"correction_extension": disp} if disp else {}))),
        lambda: PlaneWaveCalculator(**kw),
    )
    return calc


calculator = _calculator()
initial_spin = None
if spin:
    initial_spin = InitialSpin(scaled_spins=S["scaled_spins"])
if initial_spin is not None:
    configuration.setCalculator(calculator, initial_spin=initial_spin)
else:
    configuration.setCalculator(calculator)


def _gap_from_bands(bs):
    """Gap (eV), VBM and CBM relative to the Fermi level from a Bandstructure."""
    spins = [Spin.Up, Spin.Down] if spin else [Spin.All]
    vbm, cbm = -1e9, 1e9
    for sp in spins:
        try:
            e = bs.evaluate(spin=sp).inUnitsOf(eV)
        except Exception:
            e = bs.evaluate().inUnitsOf(eV)
        try:
            ef = float(bs.fermiLevel(spin=sp).inUnitsOf(eV))
        except Exception:
            ef = float(bs.fermiLevel().inUnitsOf(eV))
        for row in e:
            for x in row:
                x = float(x) - ef
                if x <= 0.0:
                    vbm = max(vbm, x)
                else:
                    cbm = min(cbm, x)
    return cbm - vbm, vbm, cbm


def _band_gap(cfg, result):
    """Band gap on the SCF k-mesh plus any extra k-points (FrameGap band path)."""
    kpts = S["band_gap_kpoints"]
    try:
        bs = _first(
            "band structure on explicit k-points",
            lambda: Bandstructure(configuration=cfg, kpoints=kpts, bands_above_fermi_level=8),
            lambda: Bandstructure(cfg, kpoints=kpts),
        )
        gap, vbm, cbm = _gap_from_bands(bs)
        result.update(band_gap_ev=gap, vbm_ev=vbm, cbm_ev=cbm, band_gap_method="eigenvalues")
        nlsave("atk.hdf5", bs)
        return
    except Exception as e:
        result["messages"].append("band structure: %s" % e)
    try:
        dos = DensityOfStates(cfg, kpoints=k_point_sampling)
        result["band_gap_ev"] = _first("DOS band gap",
                                       lambda: float(dos.bandGap().inUnitsOf(eV)),
                                       lambda: float(dos.bandGap(spin=Spin.All).inUnitsOf(eV)))
        result["band_gap_method"] = "dos"
    except Exception as e:
        result["messages"].append("band gap: %s" % e)


# --------------------------------------------------------------------- run
result = {"code": "atk", "settings": {k: v for k, v in S.items() if k not in ("positions", "cell")},
          "converged": False, "energy_ev": None, "messages": []}
t0 = time.time()
try:
    result["version"] = _first("version", lambda: str(QuantumATK.__version__),
                               lambda: str(version))
except Exception:
    result["version"] = None
try:
    configuration.update()
    task = S["task"]
    if task in ("relax", "cellrelax"):
        constraints = []
        if S["fixed"]:
            constraints = _first("fixed-atom constraint",
                                 lambda: [FixAtomConstraints(S["fixed"])],
                                 lambda: list(S["fixed"]))
        kwargs = dict(max_forces=S["fmax"] * eV / Ang, max_steps=S["max_steps"],
                      max_step_length=0.2 * Ang, constraints=constraints,
                      trajectory_filename="atk_trajectory.hdf5",
                      optimizer_method=LBFGS(), disable_stress=(task != "cellrelax"))
        if task == "cellrelax":
            kwargs["max_stress"] = 0.1 * GPa
            kwargs.pop("disable_stress")
            if S.get("slab"):
                # in-plane cell only: keep the vacuum (c axis) fixed
                try:
                    constraints = constraints + [_first(
                        "fixed c axis (FixStrain)",
                        lambda: FixStrain(x=False, y=False, z=True),
                        lambda: FixStrain(False, False, True))]
                    kwargs["constraints"] = constraints
                except RuntimeError as e:
                    _log("cannot fix the c axis, the vacuum may change: %s" % e)
        configuration = _first("OptimizeGeometry",
                               lambda: OptimizeGeometry(configuration, **kwargs),
                               lambda: OptimizeGeometry(configuration, **{
                                   k: v for k, v in kwargs.items() if k != "disable_stress"}))
    nlsave("atk.hdf5", configuration)
    total_energy = TotalEnergy(configuration)
    nlsave("atk.hdf5", total_energy)
    result["energy_ev"] = float(total_energy.evaluate().inUnitsOf(eV))
    try:
        forces = Forces(configuration)
        f = forces.evaluate().inUnitsOf(eV / Ang)
        fmax = max(math.sqrt(sum(float(x) ** 2 for x in row)) for row in f)
        movable = [i for i in range(len(f)) if i not in set(S["fixed"] or [])]
        fmax = max(math.sqrt(sum(float(x) ** 2 for x in f[i])) for i in movable) if movable else fmax
        result["max_force"] = fmax
    except Exception as e:
        result["messages"].append("forces: %s" % e)
    if spin:
        try:
            mp = MullikenPopulation(configuration)
            up = mp.atoms(spin=Spin.Up)
            dn = mp.atoms(spin=Spin.Down)
            mom = [float(u) - float(d) for u, d in zip(up, dn)]
            result["magmoms"] = mom
            result["magnetization"] = sum(mom)
        except Exception as e:
            result["messages"].append("moments: %s" % e)
    if S.get("band_gap"):
        _band_gap(configuration, result)
    pos = configuration.cartesianCoordinates().inUnitsOf(Angstrom)
    result["positions"] = [[float(x) for x in p] for p in pos]
    if S["periodic"]:
        vec = configuration.bravaisLattice().primitiveVectors().inUnitsOf(Angstrom)
        result["cell"] = [[float(x) for x in v] for v in vec]
    result["symbols"] = S["symbols"]
    ok = result.get("max_force") is None or task == "scf" or result["max_force"] <= S["fmax"] * 1.05
    result["converged"] = bool(ok)
    if not ok:
        result["messages"].append("forces above fmax: geometry not converged")
except Exception as e:
    result["messages"].append("run failed: %s" % e)
    result["traceback"] = traceback.format_exc()
result["wall_seconds"] = time.time() - t0
result["api"] = _API_LOG
try:
    _master = processIsMaster()
except NameError:
    _master = True
if _master:
    with open("atk_result.json", "w") as fh:
        json.dump(result, fh, indent=1)
    with open("atk_api.log", "w") as fh:
        fh.write("\n".join(_API_LOG) + "\n")
