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
             'N',
             'N',
             'N',
             'N',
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
             'H'],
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
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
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
                   'Hydrogen'],
 'positions': [[0.20539469, 0.18068062, 18.53038791],
               [-0.82871854, -0.5173445, 18.94208591],
               [-1.6238647, -1.03035613, 17.98742388],
               [-0.05763503, 3.64004284, 0.42363128],
               [-3.47771044, -2.32415067, 17.47429303],
               [15.72473281, -2.73490661, 17.98344612],
               [14.88815128, -3.37877087, 17.18391666],
               [-3.20524048, 4.99493083, 15.85932309],
               [16.4016432, -3.20805585, 15.34221448],
               [17.23259484, -2.56202515, 16.13975506],
               [-9.81460864, 2.41730735, 11.30280074],
               [11.20276759, 1.34578896, 10.89110274],
               [11.70428207, 0.54334171, 11.84576477],
               [11.30561555, 1.10358161, 9.52076494],
               [12.83197935, -1.41598143, 12.35889562],
               [13.72150859, -2.28775458, 11.84974253],
               [-4.23904012, 5.43948314, 12.64927199],
               [-4.68048312, 5.32422884, 13.97386556],
               [12.90764746, -2.42813952, 14.49097417],
               [12.43029182, -1.49007348, 13.69343359],
               [8.91151447, 0.51171177, 19.72769322],
               [10.08299492, 3.87011816, 0.69610774],
               [9.00444688, 3.42036641, 1.3603934],
               [11.37380143, 3.36273926, 0.84925144],
               [8.1405666, 1.90559557, 2.88785266],
               [8.49434982, 1.1534096, 3.94593642],
               [7.53741954, 0.53640912, 4.62215536],
               [6.1991843, 0.62133335, 4.216424],
               [5.84808204, 1.42204745, 3.18220679],
               [6.80326464, 2.04034779, 2.51195448],
               [-17.55356212, 6.41914471, 10.10549544],
               [2.22538673, 5.62406334, 9.24828848],
               [3.01030309, 4.75835621, 8.58400281],
               [0.8413454, 5.71375372, 9.09514478],
               [3.14803491, 3.02000936, 7.05654356],
               [2.50797046, 2.48966625, 5.9984598],
               [3.11169161, 1.52430314, 5.32224086],
               [4.35901322, 1.03208928, 5.72797222],
               [5.0172875, 1.60749422, 6.76218943],
               [4.41570089, 2.57329061, 7.43244173],
               [0.76177161, 4.1521879, 1.35840452],
               [1.79588484, 4.85021302, 0.94670652],
               [2.591031, 5.36322465, 1.90136856],
               [1.02480133, 0.69282568, 19.46516116],
               [4.44487674, 6.65701919, 2.4144994],
               [-14.75756652, 7.06777513, 1.90534632],
               [-13.92098498, 7.71163939, 2.70487577],
               [4.17240678, -0.66206231, 4.02946935],
               [-15.4344769, 7.54092437, 4.54657795],
               [-16.26542854, 6.89489367, 3.74903737],
               [10.78177494, 1.91556117, 8.58599169],
               [-10.23560129, 2.98707956, 8.9976897],
               [-10.73711577, 3.78952681, 8.04302766],
               [-10.33844925, 3.22928691, 10.3680275],
               [-11.86481305, 5.74884995, 7.52989682],
               [-12.75434229, 6.6206231, 8.0390499],
               [5.20620642, -1.10661462, 7.23952045],
               [5.64764942, -0.99136032, 5.91492687],
               [-11.94048116, 6.76100804, 5.39781827],
               [-11.46312552, 5.822942, 6.19535884],
               [-7.94434817, 3.82115675, 0.16109922],
               [-9.11582862, 0.46275036, 19.1926847],
               [-8.03728058, 0.91250211, 18.52839903],
               [-10.40663513, 0.97012926, 19.039541],
               [-7.1734003, 2.42727294, 17.00093977],
               [-7.52718352, 3.17945892, 15.94285602],
               [-6.57025324, 3.7964594, 15.26663707],
               [-5.232018, 3.71153517, 15.67236844],
               [-4.88091574, 2.91082107, 16.70658564],
               [-5.83609835, 2.29252073, 17.37683795],
               [18.52072842, -2.08627619, 9.783297],
               [-1.25822043, -1.29119482, 10.64050395],
               [-2.04313679, -0.42548769, 11.30478962],
               [0.1258209, -1.3808852, 10.79364765],
               [-2.18086861, 1.31285916, 12.83224888],
               [-1.54080416, 1.84320227, 13.89033264],
               [-2.14452531, 2.80856537, 14.56655158],
               [-3.39184692, 3.30077924, 14.16082021],
               [-4.0501212, 2.7253743, 13.12660301],
               [-3.44853459, 1.75957791, 12.4563507],
               [5.09456343, -0.0, 4.97219811],
               [-4.12739713, 4.33286852, 14.91659433],
               [-2.63548546, -1.70065089, 18.35138878],
               [12.33483931, -0.49351372, 11.48179987],
               [9.16913802, 2.48749982, 2.20168932],
               [2.46454843, 3.9840726, 7.74270689],
               [3.60265176, 6.03351941, 1.53740366],
               [-11.36767301, 4.82638224, 8.40699256],
               [-8.20197172, 1.8453687, 17.68710311],
               [-1.49738213, 0.34879592, 12.14608554],
               [0.3857755, 0.33146444, 17.48025967],
               [-1.4299029, -0.87350629, 16.94525115],
               [-0.8450032, 3.10710001, 0.78162954],
               [15.44395091, -2.54122739, 19.00374117],
               [13.96354838, -3.62271137, 17.6115257],
               [-1.76695959, 5.30343107, 14.31197504],
               [-2.23273651, -2.26998982, 15.7141349],
               [-9.91374748, 2.63048448, 12.35292898],
               [11.5954309, 0.7677843, 12.8879375],
               [11.79161471, 0.28640261, 9.16276667],
               [14.05799927, -2.23186057, 10.82944748],
               [-3.50593615, 4.82551567, 12.22166295],
               [12.59286874, -2.45067043, 15.52121362],
               [11.72821171, -0.83754348, 14.11905375],
               [7.92723004, 0.92246771, 19.58449391],
               [8.02986122, 3.83805493, 1.20526082],
               [11.57251649, 2.60968671, 1.50160383],
               [9.517993, 1.05592006, 4.26216822],
               [7.85900846, 0.01429847, 5.4714068],
               [4.82285752, 1.55809952, 2.87989714],
               [6.4932885, 2.60535384, 1.68458072],
               [-16.48803572, 6.37234973, 10.24869474],
               [4.06999938, 4.72196011, 8.7391354],
               [0.34126131, 5.11668443, 8.44279239],
               [1.54003607, 2.83672902, 5.682228],
               [2.59860377, 1.18850583, 4.47298942],
               [6.00305163, 1.29466111, 7.06449907],
               [4.93651929, 2.9528499, 8.2598155],
               [0.5813908, 4.00140408, 2.40853276],
               [2.3970692, 5.20637481, 2.94354128],
               [1.8121695, 1.2257685, 19.10716289],
               [-14.47678461, 6.8740959, 0.88505126],
               [-12.99638208, 7.95557989, 2.27726673],
               [2.73412589, -0.97056255, 5.5768174],
               [3.19990281, 6.60285834, 4.17465753],
               [10.88091378, 1.70238404, 7.53586345],
               [-10.6282646, 3.56508422, 7.00085494],
               [-10.82444841, 4.04646591, 10.72602576],
               [-13.09083297, 6.56472909, 9.05934495],
               [4.47310245, -0.49264715, 7.66712948],
               [-11.62570244, 6.78353895, 4.36757882],
               [-10.76104541, 5.170412, 5.76973869],
               [-6.96006374, 3.41040081, 0.30429852],
               [-7.06269492, 0.49481358, 18.68353161],
               [-10.60535019, 1.72318181, 18.38718861],
               [-8.5508267, 3.27694846, 15.62662422],
               [-6.89184216, 4.31857005, 14.41738564],
               [-3.85569122, 2.774769, 17.00889529],
               [-5.5261222, 1.72751468, 18.20421172],
               [17.45520202, -2.03948121, 9.64009769],
               [-3.10283308, -0.38909159, 11.14965704],
               [0.62590499, -0.78381591, 11.44600005],
               [-0.57286977, 1.4961395, 14.20656444],
               [-1.63143747, 3.14436268, 15.41580302],
               [-5.03588533, 3.03820741, 12.82429336],
               [-3.96935299, 1.38001862, 11.62897694]],
 'cell': [[20.37825372, 0.0, 0.0],
          [-18.44392112, 8.66573704, 0.0],
          [-0.9671663, -4.33286852, 19.88879243]],
 'periodic': True,
 'kpts': [1, 1, 1],
 'mode': 'lcao',
 'functional': 'HSE06',
 'task': 'scf',
 'spin': False,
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
                  0.0],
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
                      [0.0, 0.0, 0.0],
                      [0.0, 0.0, 0.166667],
                      [0.0, 0.0, 0.333333],
                      [0.0, 0.0, 0.5],
                      [0.0, 0.0, 0.5],
                      [-0.166667, 0.166667, 0.5],
                      [-0.333333, 0.333333, 0.5],
                      [-0.5, 0.5, 0.5],
                      [-0.5, 0.5, 0.5],
                      [-0.333333, 0.333333, 0.333333],
                      [-0.166667, 0.166667, 0.166667],
                      [0.0, 0.0, 0.0],
                      [0.0, 0.0, 0.0],
                      [0.068728, 0.068728, -0.068728],
                      [0.137456, 0.137456, -0.137456],
                      [0.206185, 0.206185, -0.206185],
                      [0.274913, 0.274913, -0.274913],
                      [0.274913, 0.274913, -0.274913],
                      [0.266608, 0.266608, -0.099942],
                      [0.258304, 0.258304, 0.075029],
                      [0.25, 0.25, 0.25],
                      [0.25, 0.25, 0.25],
                      [0.166667, 0.333333, 0.166667],
                      [0.083333, 0.416667, 0.083333],
                      [0.0, 0.5, 0.0],
                      [0.0, 0.5, 0.0],
                      [-0.091638, 0.575029, 0.091638],
                      [-0.183275, 0.650058, 0.183275],
                      [-0.274913, 0.725087, 0.274913],
                      [-0.274913, 0.725087, 0.274913],
                      [-0.331185, 0.668815, 0.331185],
                      [-0.387456, 0.612544, 0.387456],
                      [-0.443728, 0.556272, 0.443728],
                      [-0.5, 0.5, 0.5],
                      [0.0, 0.0, 0.5],
                      [0.0625, 0.0625, 0.4375],
                      [0.125, 0.125, 0.375],
                      [0.1875, 0.1875, 0.3125],
                      [0.25, 0.25, 0.25]]}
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
