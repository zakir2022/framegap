#!/bin/bash
# Submit every job that has not finished yet.
cd "$(dirname "$0")"
[ -f "19440N2/FINISHED" ] || (cd "19440N2" && sbatch run.sh)
[ -f "22030N2/FINISHED" ] || (cd "22030N2" && sbatch run.sh)
[ -f "19051N2/FINISHED" ] || (cd "19051N2" && sbatch run.sh)
[ -f "20240C2/FINISHED" ] || (cd "20240C2" && sbatch run.sh)
[ -f "18082N2/FINISHED" ] || (cd "18082N2" && sbatch run.sh)
[ -f "19050N2/FINISHED" ] || (cd "19050N2" && sbatch run.sh)
[ -f "21570N3/FINISHED" ] || (cd "21570N3" && sbatch run.sh)
[ -f "22031N2/FINISHED" ] || (cd "22031N2" && sbatch run.sh)
[ -f "18161N2/FINISHED" ] || (cd "18161N2" && sbatch run.sh)
[ -f "21650N2/FINISHED" ] || (cd "21650N2" && sbatch run.sh)
[ -f "20052N2/FINISHED" ] || (cd "20052N2" && sbatch run.sh)
[ -f "21660N2/FINISHED" ] || (cd "21660N2" && sbatch run.sh)
