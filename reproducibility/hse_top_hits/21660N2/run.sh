#!/bin/bash
#SBATCH --job-name=21660N2
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=64
#SBATCH --time=48:00:00

# ---- site setup (edit cluster.json or this block) ----
# module load vasp/6.4.3
VASP_CMD="${VASP_CMD:-mpirun vasp_std}"

set -euo pipefail
# under SLURM $0 is a spooled copy, so use the folder the job was submitted from
cd "${SLURM_SUBMIT_DIR:-$(dirname "$0")}"
ROOT=$PWD
PP="${VASP_PP_PATH:?set VASP_PP_PATH to the folder that holds potpaw_PBE}/potpaw_PBE"

make_potcar() {  # $1 = destination folder
  : > "$1/POTCAR"
  while read -r p; do
    [ -z "$p" ] && continue
    cat "$PP/$p/POTCAR" >> "$1/POTCAR"
  done < "$ROOT/POTCAR.spec"
}

done_ok() {  # VASP finished cleanly?
  [ -f "$1/OUTCAR" ] && grep -q "General timing and accounting" "$1/OUTCAR"
}

# ---- 01: PBE single point (WAVECAR, CHGCAR, IBZKPT) ----------------------------
if ! done_ok 01_pbe; then
  make_potcar 01_pbe
  (cd 01_pbe && $VASP_CMD > vasp.out 2>&1)
fi

# ---- 02: hybrid single point ---------------------------------------------------
if ! done_ok 02_hse; then
  cp 01_pbe/POSCAR 01_pbe/POTCAR 01_pbe/WAVECAR 02_hse/
  nibz=$(awk 'NR==2{print $1}' 01_pbe/IBZKPT)
  npath=$(grep -c . KPOINTS.path)
  {
    echo "IBZ mesh + zero-weight path"
    echo $((nibz + npath))
    echo "Reciprocal lattice"
    awk -v n="$nibz" 'NR>3 && NR<=3+n {print $1, $2, $3, $4}' 01_pbe/IBZKPT
    awk '{print $1, $2, $3, 0}' KPOINTS.path
  } > 02_hse/KPOINTS
  (cd 02_hse && $VASP_CMD > vasp.out 2>&1)
  rm -f 02_hse/WAVECAR
fi

# ---- 03: PBE band structure along the path (for effective masses) -------------
if ! done_ok 03_pbe_bands; then
  cp 01_pbe/POSCAR 01_pbe/POTCAR 01_pbe/CHGCAR 03_pbe_bands/
  (cd 03_pbe_bands && $VASP_CMD > vasp.out 2>&1)
  rm -f 03_pbe_bands/CHGCAR
fi
rm -f 01_pbe/CHGCAR
rm -f 01_pbe/WAVECAR
echo "done: $(date)" > FINISHED
