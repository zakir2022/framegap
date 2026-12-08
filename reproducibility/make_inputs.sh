#!/bin/bash
# Regenerate every committed input in this folder from the public datasets.
# Needs: git, and FrameGap installed (pip install "framegap[symmetry]", or pip install -e ".[symmetry]" from the repo root).
# Usage: bash reproducibility/make_inputs.sh [workdir]
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${1:-$HERE/_work}"
CURATED_COMMIT=fddfde12e43787755e99be9238058fba475ca048   # CURATED COFs, 22 Oct 2023 (984 COFs)
mkdir -p "$WORK"

# 1. CURATED COFs at a fixed commit
if [ ! -d "$WORK/CURATED-COFs" ]; then
  git clone https://github.com/danieleongari/CURATED-COFs "$WORK/CURATED-COFs"
fi
git -C "$WORK/CURATED-COFs" checkout -q "$CURATED_COMMIT"

# 2. Pathways and descriptors for all 984 COFs (about 4 min on 4 cores)
framegap featurize "$WORK/CURATED-COFs/cifs" -o "$WORK/raw_features.csv"
python "$HERE/postprocess_screen.py" "$WORK/raw_features.csv" \
  "$WORK/CURATED-COFs/cof-frameworks.csv" "$HERE/cof_screen"

# 3. HSE06 inputs for the validation set (structures listed in validation_set.csv)
NAMES=$(tail -n +2 "$HERE/validation_set.csv" | cut -d, -f1 | tr '\n' ' ')
rm -rf "$HERE/hse_validation"
framegap bundle "$HERE/cof_screen/curated_cofs_pathways.csv" --structures "$WORK/CURATED-COFs/cifs" \
  --names $NAMES --primitive -o "$HERE/hse_validation"
cp "$HERE/bundle.gitignore" "$HERE/hse_validation/.gitignore"
rm -rf "$HERE/atk_validation"
framegap bundle-atk "$HERE/hse_validation" -o "$HERE/atk_validation"
# 4. ML screen and top-hit bundle with the committed HSE06 model
framegap screen "$WORK/raw_features.csv" --model "$HERE/qmof_model/qmof_hse06.joblib" --compact \
  -o "$WORK/screen.csv"
python - "$WORK/screen.csv" "$HERE/cof_screen/curated_cofs_screen_hse06.csv" <<'PY'
import csv, sys
rows = list(csv.reader(open(sys.argv[1], newline="")))
i = rows[0].index("seconds")
csv.writer(open(sys.argv[2], "w", newline=""), lineterminator="\n").writerows([r[:i] + r[i + 1:] for r in rows])
PY
rm -rf "$HERE/hse_top_hits"
framegap bundle "$HERE/cof_screen/curated_cofs_screen_hse06.csv" --structures "$WORK/CURATED-COFs/cifs" \
  -n 12 --primitive -o "$HERE/hse_top_hits"
cp "$HERE/bundle.gitignore" "$HERE/hse_top_hits/.gitignore"
echo "inputs regenerated; compare with: git status reproducibility/"
