#!/bin/bash
# Submit unfinished jobs of one tier: ./submit_all.sh 1 (or 2)
cd "$(dirname "$0")"
TIER="${1:-1}"
if [ "$TIER" = 1 ]; then
  [ -f "05001N2/FINISHED" ] || (cd "05001N2" && sbatch run.sh)
  [ -f "09000N3/FINISHED" ] || (cd "09000N3" && sbatch run.sh)
  [ -f "11030N2/FINISHED" ] || (cd "11030N2" && sbatch run.sh)
  [ -f "12000N2/FINISHED" ] || (cd "12000N2" && sbatch run.sh)
  [ -f "15180N2/FINISHED" ] || (cd "15180N2" && sbatch run.sh)
  [ -f "15183N2/FINISHED" ] || (cd "15183N2" && sbatch run.sh)
  [ -f "18080N2/FINISHED" ] || (cd "18080N2" && sbatch run.sh)
  [ -f "22360N2/FINISHED" ] || (cd "22360N2" && sbatch run.sh)
fi
if [ "$TIER" = 2 ]; then
  [ -f "11010N2/FINISHED" ] || (cd "11010N2" && sbatch run.sh)
  [ -f "12060N2/FINISHED" ] || (cd "12060N2" && sbatch run.sh)
  [ -f "12061N2/FINISHED" ] || (cd "12061N2" && sbatch run.sh)
  [ -f "12062N2/FINISHED" ] || (cd "12062N2" && sbatch run.sh)
fi
