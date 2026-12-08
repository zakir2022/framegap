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
 'positions': [[7.777602, 0.203336, 2.920972],
               [7.193011, 0.864178, 3.997771],
               [5.795076, 0.838761, 4.195803],
               [11.844322, 1.092931, 1.831796],
               [4.956315, 0.228753, 3.279905],
               [3.482129, 0.177919, 3.490314],
               [5.540906, 24.984911, 2.091713],
               [6.913424, 24.90866, 1.943189],
               [9.887213, 24.984911, 1.906058],
               [12.20016, 24.120733, 1.807042],
               [11.310565, 25.213664, 1.831796],
               [2.846704, 24.273235, 3.564576],
               [3.55838, 23.078636, 3.58933],
               [1.397935, 22.671964, 3.539822],
               [2.643368, 22.061956, 3.539822],
               [25.213664, 7.777602, 2.920972],
               [24.552822, 7.193011, 3.997771],
               [24.578239, 5.795076, 4.195803],
               [24.324069, 11.844322, 1.831796],
               [25.188247, 4.956315, 3.279905],
               [25.239081, 3.482129, 3.490314],
               [0.432089, 5.540906, 2.091713],
               [0.50834, 6.913424, 1.943189],
               [0.432089, 9.887213, 1.906058],
               [1.296267, 12.20016, 1.807042],
               [0.203336, 11.310565, 1.831796],
               [1.143765, 2.846704, 3.564576],
               [2.338364, 3.55838, 3.58933],
               [2.745036, 1.397935, 3.539822],
               [3.355044, 2.643368, 3.539822],
               [17.639398, 25.213664, 9.456028],
               [18.223989, 24.552822, 8.379229],
               [19.621924, 24.578239, 8.181197],
               [13.572678, 24.324069, 10.545204],
               [20.460685, 25.188247, 9.097095],
               [21.934871, 25.239081, 8.886686],
               [19.876094, 0.432089, 10.285287],
               [18.503576, 0.50834, 10.433811],
               [15.529787, 0.432089, 10.470942],
               [13.21684, 1.296267, 10.569958],
               [14.106435, 0.203336, 10.545204],
               [22.570296, 1.143765, 8.812424],
               [21.85862, 2.338364, 8.78767],
               [24.019065, 2.745036, 8.837178],
               [22.773632, 3.355044, 8.837178],
               [0.203336, 17.639398, 9.456028],
               [0.864178, 18.223989, 8.379229],
               [0.838761, 19.621924, 8.181197],
               [1.092931, 13.572678, 10.545204],
               [0.228753, 20.460685, 9.097095],
               [0.177919, 21.934871, 8.886686],
               [24.984911, 19.876094, 10.285287],
               [24.90866, 18.503576, 10.433811],
               [24.984911, 15.529787, 10.470942],
               [24.120733, 13.21684, 10.569958],
               [25.213664, 14.106435, 10.545204],
               [24.273235, 22.570296, 8.812424],
               [23.078636, 21.85862, 8.78767],
               [22.671964, 24.019065, 8.837178],
               [22.061956, 22.773632, 8.837178],
               [17.639398, 25.213664, 2.920972],
               [18.223989, 24.552822, 3.997771],
               [19.621924, 24.578239, 4.195803],
               [13.572678, 24.324069, 1.831796],
               [20.460685, 25.188247, 3.279905],
               [21.934871, 25.239081, 3.490314],
               [19.876094, 0.432089, 2.091713],
               [18.503576, 0.50834, 1.943189],
               [15.529787, 0.432089, 1.906058],
               [13.21684, 1.296267, 1.807042],
               [14.106435, 0.203336, 1.831796],
               [22.570296, 1.143765, 3.564576],
               [21.85862, 2.338364, 3.58933],
               [24.019065, 2.745036, 3.539822],
               [22.773632, 3.355044, 3.539822],
               [0.203336, 17.639398, 2.920972],
               [0.864178, 18.223989, 3.997771],
               [0.838761, 19.621924, 4.195803],
               [1.092931, 13.572678, 1.831796],
               [0.228753, 20.460685, 3.279905],
               [0.177919, 21.934871, 3.490314],
               [24.984911, 19.876094, 2.091713],
               [24.90866, 18.503576, 1.943189],
               [24.984911, 15.529787, 1.906058],
               [24.120733, 13.21684, 1.807042],
               [25.213664, 14.106435, 1.831796],
               [24.273235, 22.570296, 3.564576],
               [23.078636, 21.85862, 3.58933],
               [22.671964, 24.019065, 3.539822],
               [22.061956, 22.773632, 3.539822],
               [7.777602, 0.203336, 9.456028],
               [7.193011, 0.864178, 8.379229],
               [5.795076, 0.838761, 8.181197],
               [11.844322, 1.092931, 10.545204],
               [4.956315, 0.228753, 9.097095],
               [3.482129, 0.177919, 8.886686],
               [5.540906, 24.984911, 10.285287],
               [6.913424, 24.90866, 10.433811],
               [9.887213, 24.984911, 10.470942],
               [12.20016, 24.120733, 10.569958],
               [11.310565, 25.213664, 10.545204],
               [2.846704, 24.273235, 8.812424],
               [3.55838, 23.078636, 8.78767],
               [1.397935, 22.671964, 8.837178],
               [2.643368, 22.061956, 8.837178],
               [25.213664, 7.777602, 9.456028],
               [24.552822, 7.193011, 8.379229],
               [24.578239, 5.795076, 8.181197],
               [24.324069, 11.844322, 10.545204],
               [25.188247, 4.956315, 9.097095],
               [25.239081, 3.482129, 8.886686],
               [0.432089, 5.540906, 10.285287],
               [0.50834, 6.913424, 10.433811],
               [0.432089, 9.887213, 10.470942],
               [1.296267, 12.20016, 10.569958],
               [0.203336, 11.310565, 10.545204],
               [1.143765, 2.846704, 8.812424],
               [2.338364, 3.55838, 8.78767],
               [2.745036, 1.397935, 8.837178],
               [3.355044, 2.643368, 8.837178],
               [9.124703, 0.279587, 2.772448],
               [1.499603, 24.019065, 3.552199],
               [25.137413, 9.124703, 2.772448],
               [1.397935, 1.499603, 3.552199],
               [16.292297, 25.137413, 9.604552],
               [23.917397, 1.397935, 8.824801],
               [0.279587, 16.292297, 9.604552],
               [24.019065, 23.917397, 8.824801],
               [16.292297, 25.137413, 2.772448],
               [23.917397, 1.397935, 3.552199],
               [0.279587, 16.292297, 2.772448],
               [24.019065, 23.917397, 3.552199],
               [9.124703, 0.279587, 9.604552],
               [1.499603, 24.019065, 8.824801],
               [25.137413, 9.124703, 9.604552],
               [1.397935, 1.499603, 8.824801],
               [7.81521916, 1.38420982, 4.71637962],
               [5.38027056, 1.32549655, 5.06516348],
               [11.18500502, 1.95227977, 1.83092961],
               [4.89912675, 24.50554638, 1.36307901],
               [7.33966709, 24.36092365, 1.11838572],
               [9.65210575, 23.90113012, 2.00321745],
               [11.82576759, 23.10430717, 1.80035842],
               [4.63173991, 22.94773845, 3.61197991],
               [2.89372545, 21.01274224, 3.49006646],
               [24.70354481, 24.66897769, 8.90203348],
               [24.03279018, 7.81521916, 4.71637962],
               [24.09150345, 5.38027056, 5.06516348],
               [23.46472023, 11.18500502, 1.83092961],
               [0.91145362, 4.89912675, 1.36307901],
               [1.05607635, 7.33966709, 1.11838572],
               [1.51586988, 9.65210575, 2.00321745],
               [2.31269283, 11.82576759, 1.80035842],
               [2.46926155, 4.63173991, 3.61197991],
               [4.40425776, 2.89372545, 3.49006646],
               [17.60178084, 24.03279018, 7.66062038],
               [20.03672944, 24.09150345, 7.31183652],
               [14.23199498, 23.46472023, 10.54607039],
               [20.51787325, 0.91145362, 11.01392099],
               [18.07733291, 1.05607635, 11.25861428],
               [15.76489425, 1.51586988, 10.37378255],
               [13.59123241, 2.31269283, 10.57664158],
               [20.78526009, 2.46926155, 8.76502009],
               [22.52327455, 4.40425776, 8.88693354],
               [0.71345519, 0.74802231, 3.47496652],
               [1.38420982, 17.60178084, 7.66062038],
               [1.32549655, 20.03672944, 7.31183652],
               [1.95227977, 14.23199498, 10.54607039],
               [24.50554638, 20.51787325, 11.01392099],
               [24.36092365, 18.07733291, 11.25861428],
               [23.90113012, 15.76489425, 10.37378255],
               [23.10430717, 13.59123241, 10.57664158],
               [22.94773845, 20.78526009, 8.76502009],
               [21.01274224, 22.52327455, 8.88693354],
               [17.60178084, 24.03279018, 4.71637962],
               [20.03672944, 24.09150345, 5.06516348],
               [14.23199498, 23.46472023, 1.83092961],
               [20.51787325, 0.91145362, 1.36307901],
               [18.07733291, 1.05607635, 1.11838572],
               [15.76489425, 1.51586988, 2.00321745],
               [13.59123241, 2.31269283, 1.80035842],
               [20.78526009, 2.46926155, 3.61197991],
               [22.52327455, 4.40425776, 3.49006646],
               [0.71345519, 0.74802231, 8.90203348],
               [1.38420982, 17.60178084, 4.71637962],
               [1.32549655, 20.03672944, 5.06516348],
               [1.95227977, 14.23199498, 1.83092961],
               [24.50554638, 20.51787325, 1.36307901],
               [24.36092365, 18.07733291, 1.11838572],
               [23.90113012, 15.76489425, 2.00321745],
               [23.10430717, 13.59123241, 1.80035842],
               [22.94773845, 20.78526009, 3.61197991],
               [21.01274224, 22.52327455, 3.49006646],
               [7.81521916, 1.38420982, 7.66062038],
               [5.38027056, 1.32549655, 7.31183652],
               [11.18500502, 1.95227977, 10.54607039],
               [4.89912675, 24.50554638, 11.01392099],
               [7.33966709, 24.36092365, 11.25861428],
               [9.65210575, 23.90113012, 10.37378255],
               [11.82576759, 23.10430717, 10.57664158],
               [4.63173991, 22.94773845, 8.76502009],
               [2.89372545, 21.01274224, 8.88693354],
               [24.70354481, 24.66897769, 3.47496652],
               [24.03279018, 7.81521916, 7.66062038],
               [24.09150345, 5.38027056, 7.31183652],
               [23.46472023, 11.18500502, 10.54607039],
               [0.91145362, 4.89912675, 11.01392099],
               [1.05607635, 7.33966709, 11.25861428],
               [1.51586988, 9.65210575, 10.37378255],
               [2.31269283, 11.82576759, 10.57664158],
               [2.46926155, 4.63173991, 8.76502009],
               [4.40425776, 2.89372545, 8.88693354]],
 'cell': [[25.417, 0.0, 0.0], [0.0, 25.417, 0.0], [0.0, 0.0, 12.377]],
 'periodic': True,
 'kpts': [1, 1, 2],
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
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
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
                      [0.0, 0.0, 0.5],
                      [0.0, 0.0, 0.0],
                      [0.0, 0.166667, 0.0],
                      [0.0, 0.333333, 0.0],
                      [0.0, 0.5, 0.0],
                      [0.0, 0.5, 0.0],
                      [0.166667, 0.5, 0.0],
                      [0.333333, 0.5, 0.0],
                      [0.5, 0.5, 0.0],
                      [0.5, 0.5, 0.0],
                      [0.333333, 0.333333, 0.0],
                      [0.166667, 0.166667, 0.0],
                      [0.0, 0.0, 0.0],
                      [0.0, 0.0, 0.0],
                      [0.0, 0.0, 0.166667],
                      [0.0, 0.0, 0.333333],
                      [0.0, 0.0, 0.5],
                      [0.0, 0.0, 0.5],
                      [0.0, 0.166667, 0.5],
                      [0.0, 0.333333, 0.5],
                      [0.0, 0.5, 0.5],
                      [0.0, 0.5, 0.5],
                      [0.166667, 0.5, 0.5],
                      [0.333333, 0.5, 0.5],
                      [0.5, 0.5, 0.5],
                      [0.5, 0.5, 0.5],
                      [0.333333, 0.333333, 0.5],
                      [0.166667, 0.166667, 0.5],
                      [0.0, 0.0, 0.5],
                      [0.0, 0.5, 0.0],
                      [0.0, 0.5, 0.166667],
                      [0.0, 0.5, 0.333333],
                      [0.0, 0.5, 0.5],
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
