#!/bin/bash
#SBATCH --job-name=11030N2
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=32
#SBATCH --time=48:00:00

# ---- site setup (edit atk_cluster.json or this block) ----
# module load quantumatk
ATK_CMD="${ATK_CMD:-mpiexec atkpython}"
set -uo pipefail
# under SLURM $0 is a spooled copy, so use the submit directory (submit_all.sh cds there)
cd "${SLURM_SUBMIT_DIR:-$(dirname "$0")}"
done_ok() { grep -q '"converged": true' "$1/atk_result.json" 2>/dev/null; }
done_ok atk_pbe || (cd atk_pbe && $ATK_CMD atk.py > atk.log 2>&1)
done_ok atk_hse || (cd atk_hse && $ATK_CMD atk.py > atk.log 2>&1)
done_ok atk_hse && echo "done: $(date)" > FINISHED
