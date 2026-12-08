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
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'N',
             'Co',
             'Co'],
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
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Cobalt',
                   'Cobalt'],
 'positions': [[1.4094994, 20.49300875, 26.10840142],
               [1.4094994, 11.91059125, 14.99359858],
               [3.2605006, 20.49300875, 14.99359858],
               [3.2605006, 11.91059125, 26.10840142],
               [3.2605006, 28.11239125, 35.54459858],
               [3.2605006, 4.29120875, 5.55740142],
               [1.4094994, 28.11239125, 5.55740142],
               [1.4094994, 4.29120875, 35.54459858],
               [1.350097, 19.67384574, 24.95138012],
               [1.350097, 12.72975426, 16.15061988],
               [3.319903, 19.67384574, 16.15061988],
               [3.319903, 12.72975426, 24.95138012],
               [3.319903, 28.93155426, 36.70161988],
               [3.319903, 3.47204574, 4.40038012],
               [1.350097, 28.93155426, 4.40038012],
               [1.350097, 3.47204574, 36.70161988],
               [0.7796098, 5.1567089, 5.07116476],
               [0.7796098, 27.2468911, 36.03083524],
               [3.8903902, 5.1567089, 36.03083524],
               [3.8903902, 27.2468911, 5.07116476],
               [3.8903902, 11.0450911, 15.47983524],
               [3.8903902, 21.3585089, 25.62216476],
               [0.7796098, 11.0450911, 25.62216476],
               [0.7796098, 21.3585089, 15.47983524],
               [0.8300458, 4.3456468, 3.89071532],
               [0.8300458, 28.0579532, 37.21128468],
               [3.8399542, 4.3456468, 37.21128468],
               [3.8399542, 28.0579532, 3.89071532],
               [3.8399542, 11.8561532, 16.66028468],
               [3.8399542, 20.5474468, 24.44171532],
               [0.8300458, 11.8561532, 24.44171532],
               [0.8300458, 20.5474468, 16.66028468],
               [0.44832, 25.6996192, 33.34892974],
               [0.44832, 6.7039808, 7.75307026],
               [4.22168, 25.6996192, 7.75307026],
               [4.22168, 6.7039808, 33.34892974],
               [4.22168, 22.9057808, 28.30407026],
               [4.22168, 9.4978192, 12.79792974],
               [0.44832, 22.9057808, 12.79792974],
               [0.44832, 9.4978192, 28.30407026],
               [0.2014638, 25.01428306, 32.0924416],
               [0.2014638, 7.38931694, 9.0095584],
               [4.4685362, 25.01428306, 9.0095584],
               [4.4685362, 7.38931694, 32.0924416],
               [4.4685362, 23.59111694, 29.5605584],
               [4.4685362, 8.81248306, 11.5414416],
               [0.2014638, 23.59111694, 11.5414416],
               [0.2014638, 8.81248306, 29.5605584],
               [3.6592252, 25.1092256, 31.3711015],
               [3.6592252, 7.2943744, 9.7308985],
               [1.0107748, 25.1092256, 9.7308985],
               [1.0107748, 7.2943744, 31.3711015],
               [1.0107748, 23.4961744, 30.2818985],
               [1.0107748, 8.9074256, 10.8201015],
               [3.6592252, 23.4961744, 10.8201015],
               [3.6592252, 8.9074256, 30.2818985],
               [1.2047666, 24.1892874, 31.5129034],
               [1.2047666, 8.2143126, 9.5890966],
               [3.4652334, 24.1892874, 9.5890966],
               [3.4652334, 8.2143126, 31.5129034],
               [3.4652334, 24.4161126, 30.1400966],
               [3.4652334, 7.9874874, 10.9619034],
               [1.2047666, 24.4161126, 10.9619034],
               [1.2047666, 7.9874874, 30.1400966],
               [0.0265256, 19.03549482, 21.6504785],
               [0.0265256, 13.36810518, 19.4515215],
               [4.6434744, 19.03549482, 19.4515215],
               [4.6434744, 13.36810518, 21.6504785],
               [4.6434744, 29.56990518, 40.0025215],
               [4.6434744, 2.83369482, 1.0994785],
               [0.0265256, 29.56990518, 1.0994785],
               [0.0265256, 2.83369482, 40.0025215],
               [0.2248138, 19.66218044, 24.09029322],
               [0.2248138, 12.74141956, 17.01170678],
               [4.4451862, 19.66218044, 17.01170678],
               [4.4451862, 12.74141956, 24.09029322],
               [4.4451862, 28.94321956, 37.56270678],
               [4.4451862, 3.46038044, 3.53929322],
               [0.2248138, 28.94321956, 3.53929322],
               [0.2248138, 3.46038044, 37.56270678],
               [0.1053552, 18.66123324, 23.0212302],
               [0.1053552, 13.74236676, 18.0807698],
               [4.5646448, 18.66123324, 18.0807698],
               [4.5646448, 13.74236676, 23.0212302],
               [4.5646448, 29.94416676, 38.6317698],
               [4.5646448, 2.45943324, 2.4702302],
               [0.1053552, 29.94416676, 2.4702302],
               [0.1053552, 2.45943324, 38.6317698],
               [0.343712, 21.33485428, 26.49352716],
               [0.343712, 11.06874572, 14.60847284],
               [4.326288, 21.33485428, 14.60847284],
               [4.326288, 11.06874572, 26.49352716],
               [4.326288, 27.27054572, 35.15947284],
               [4.326288, 5.13305428, 5.94252716],
               [0.343712, 27.27054572, 5.94252716],
               [0.343712, 5.13305428, 35.15947284],
               [0.0731322, 17.29120903, 23.3767625],
               [0.0731322, 15.11239097, 17.7252375],
               [4.5968678, 17.29120903, 17.7252375],
               [4.5968678, 15.11239097, 23.3767625],
               [4.5968678, 31.31419097, 38.2762375],
               [4.5968678, 1.08940903, 2.8257625],
               [0.0731322, 31.31419097, 2.8257625],
               [0.0731322, 1.08940903, 38.2762375],
               [0.0237236, 20.36015399, 21.25096706],
               [0.0237236, 12.04344601, 19.85103294],
               [4.6462764, 20.36015399, 19.85103294],
               [4.6462764, 12.04344601, 21.25096706],
               [4.6462764, 28.24524601, 40.40203294],
               [4.6462764, 4.15835399, 0.69996706],
               [0.0237236, 28.24524601, 0.69996706],
               [0.0237236, 4.15835399, 40.40203294],
               [0.034558, 16.89264475, 24.70271302],
               [0.034558, 15.51095525, 16.39928698],
               [4.635442, 16.89264475, 16.39928698],
               [4.635442, 15.51095525, 24.70271302],
               [4.635442, 31.71275525, 36.95028698],
               [4.635442, 0.69084475, 4.15171302],
               [0.034558, 31.71275525, 4.15171302],
               [0.034558, 0.69084475, 36.95028698],
               [2.2942776, 20.44278317, 26.73109672],
               [2.2942776, 11.96081683, 14.37090328],
               [2.3757224, 20.44278317, 14.37090328],
               [2.3757224, 11.96081683, 26.73109672],
               [2.3757224, 28.16261683, 34.92190328],
               [2.3757224, 4.24098317, 6.18009672],
               [2.2942776, 28.16261683, 6.18009672],
               [2.2942776, 4.24098317, 34.92190328],
               [2.1870544, 19.01896898, 24.74011584],
               [2.1870544, 13.38463102, 16.36188416],
               [2.4829456, 19.01896898, 16.36188416],
               [2.4829456, 13.38463102, 24.74011584],
               [2.4829456, 29.58643102, 36.91288416],
               [2.4829456, 2.81716898, 4.18911584],
               [2.1870544, 29.58643102, 4.18911584],
               [2.1870544, 2.81716898, 36.91288416],
               [1.631698, 5.78177435, 5.29722576],
               [1.631698, 26.62182565, 35.80477424],
               [3.038302, 5.78177435, 35.80477424],
               [3.038302, 26.62182565, 5.29722576],
               [3.038302, 10.42002565, 15.25377424],
               [3.038302, 21.98357435, 25.84822576],
               [1.631698, 10.42002565, 25.84822576],
               [1.631698, 21.98357435, 15.25377424],
               [1.7275264, 4.36703317, 3.28528286],
               [1.7275264, 28.03656683, 37.81671714],
               [2.9424736, 4.36703317, 37.81671714],
               [2.9424736, 28.03656683, 3.28528286],
               [2.9424736, 11.83476683, 17.26571714],
               [2.9424736, 20.56883317, 23.83628286],
               [1.7275264, 11.83476683, 23.83628286],
               [1.7275264, 20.56883317, 17.26571714],
               [1.412675, 25.54310981, 33.81379336],
               [1.412675, 6.86049019, 7.28820664],
               [3.257325, 25.54310981, 7.28820664],
               [3.257325, 6.86049019, 33.81379336],
               [3.257325, 23.06229019, 27.83920664],
               [3.257325, 9.34130981, 13.26279336],
               [1.412675, 23.06229019, 13.26279336],
               [1.412675, 9.34130981, 27.83920664],
               [2.8511284, 25.71906136, 31.75622724],
               [2.8511284, 6.68453864, 9.34577276],
               [1.8188716, 25.71906136, 9.34577276],
               [1.8188716, 6.68453864, 31.75622724],
               [1.8188716, 22.88633864, 29.89677276],
               [1.8188716, 9.51726136, 11.20522724],
               [2.8511284, 22.88633864, 11.20522724],
               [2.8511284, 9.51726136, 29.89677276],
               [2.1581938, 24.07749498, 32.01516984],
               [2.1581938, 8.32610502, 9.08683016],
               [2.5118062, 24.07749498, 9.08683016],
               [2.5118062, 8.32610502, 32.01516984],
               [2.5118062, 24.52790502, 29.63783016],
               [2.5118062, 7.87569498, 11.46416984],
               [2.1581938, 24.52790502, 11.46416984],
               [2.1581938, 7.87569498, 29.63783016],
               [0.0599628, 21.24153191, 21.87695052],
               [0.0599628, 11.16206809, 19.22504948],
               [4.6100372, 21.24153191, 19.22504948],
               [4.6100372, 11.16206809, 21.87695052],
               [4.6100372, 27.36386809, 39.77604948],
               [4.608356, 5.08833731, 1.37403986],
               [0.0599628, 27.36386809, 1.32595052],
               [0.0599628, 5.03973191, 39.77604948],
               [0.082192, 1.31137369, 36.06947112],
               [4.592011, 1.11760016, 5.15090264],
               [4.6603798, 31.06371114, 5.0185542],
               [4.6608468, 30.83105329, 36.27498112],
               [0.003736, 15.0307339, 15.37543616],
               [4.6431942, 17.44156174, 15.51764908],
               [0.0628582, 17.3485634, 25.59873662],
               [4.6366562, 15.18951154, 25.65258024],
               [4.2185044, 26.54567719, 33.970803],
               [4.2185044, 5.85792281, 7.131197],
               [0.4514956, 26.54567719, 7.131197],
               [0.4514956, 5.85792281, 33.970803],
               [0.4514956, 22.05972281, 27.682197],
               [0.4514956, 10.34387719, 13.419803],
               [4.2185044, 22.05972281, 13.419803],
               [4.2185044, 10.34387719, 27.682197],
               [0.0, 16.2018, 22.53581558],
               [0.0, 16.2018, 18.56618442],
               [0.0, 0.0, 39.11718442],
               [0.0, 0.0, 1.98481558],
               [0.0, 14.20703438, 20.551],
               [0.0, 18.19656562, 20.551],
               [0.0, 1.99476562, 0.0],
               [0.0, 30.40883438, 0.0],
               [0.0, 16.2018, 20.551],
               [0.0, 0.0, 0.0]],
 'cell': [[4.67, 0.0, 0.0], [0.0, 32.4036, 0.0], [0.0, 0.0, 41.102]],
 'periodic': True,
 'kpts': [5, 1, 1],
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
                  0.7,
                  0.7],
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
                      [0.2, 0.0, 0.0],
                      [0.4, 0.0, 0.0],
                      [0.6, 0.0, 0.0],
                      [0.8, 0.0, 0.0],
                      [0.0, 0.0, 0.0],
                      [0.071429, 0.0, 0.0],
                      [0.142857, 0.0, 0.0],
                      [0.214286, 0.0, 0.0],
                      [0.285714, 0.0, 0.0],
                      [0.357143, 0.0, 0.0],
                      [0.428571, 0.0, 0.0],
                      [0.5, 0.0, 0.0],
                      [0.5, 0.0, 0.0],
                      [0.5, 0.166667, 0.0],
                      [0.5, 0.333333, 0.0],
                      [0.5, 0.5, 0.0],
                      [0.5, 0.5, 0.0],
                      [0.428571, 0.5, 0.0],
                      [0.357143, 0.5, 0.0],
                      [0.285714, 0.5, 0.0],
                      [0.214286, 0.5, 0.0],
                      [0.142857, 0.5, 0.0],
                      [0.071429, 0.5, 0.0],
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
                      [0.071429, 0.0, 0.5],
                      [0.142857, 0.0, 0.5],
                      [0.214286, 0.0, 0.5],
                      [0.285714, 0.0, 0.5],
                      [0.357143, 0.0, 0.5],
                      [0.428571, 0.0, 0.5],
                      [0.5, 0.0, 0.5],
                      [0.5, 0.0, 0.5],
                      [0.5, 0.166667, 0.5],
                      [0.5, 0.333333, 0.5],
                      [0.5, 0.5, 0.5],
                      [0.5, 0.5, 0.5],
                      [0.428571, 0.5, 0.5],
                      [0.357143, 0.5, 0.5],
                      [0.285714, 0.5, 0.5],
                      [0.214286, 0.5, 0.5],
                      [0.142857, 0.5, 0.5],
                      [0.071429, 0.5, 0.5],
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
