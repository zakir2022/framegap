QuantumATK HSE06 job bundle: 12 structures (LCAO, PseudoDojo Medium basis).
Converted from the VASP bundle hse_validation (same structures, k-mesh and band path).

On the server
  1. edit atk_cluster.json and regenerate, or the #SBATCH/module lines in each run.sh
  2. run the smoke tests once: cd smoke && sbatch submit.sh   (minutes)
  3. ./submit_all.sh 1      tier 1: the 8 cells with up to 220 atoms
     ./submit_all.sh 2      tier 2: the 4 larger cells, once tier 1 looks right
  Re-running skips finished jobs (FINISHED marker).

After the runs (anywhere FrameGap is installed)
  framegap collect <this folder> -o atk_results.csv

Gaps, VBM and CBM come from atk_hse/atk_result.json (relative to the Fermi level).
There is no vacuum alignment and no effective mass here; the VASP bundle has both.
