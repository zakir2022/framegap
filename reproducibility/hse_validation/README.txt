HSE job bundle: 12 structures, HSE06.
Rough cost estimate: 110,104 core-hours (see manifest.json; treat as an order of magnitude).

On the server
  1. export VASP_PP_PATH=/path/to/your/paw   (folder that contains potpaw_PBE/)
  2. edit the #SBATCH lines and module block at the top of each run.sh
     (or regenerate the bundle with --cluster cluster.json)
  3. ./submit_all.sh        (re-running it skips finished jobs; run.sh resumes finished steps)
  4. optional: test one job first with  cd <job> && sbatch run.sh

After the runs (anywhere FrameGap is installed)
  framegap collect <this folder> -o hse_results.csv
  framegap compare screen.csv hse_results.csv

Each job folder: structure.cif, POTCAR.spec, KPOINTS.path, path.json, meta.json, run.sh,
00_relax/ (if requested), 01_pbe/ (PBE single point), 02_hse/ (hybrid + LOCPOT; plus the
zero-weight band path for small cells), 03_pbe_bands/ (PBE band path for effective masses).
