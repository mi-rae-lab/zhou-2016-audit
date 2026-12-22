#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p figures results
for name in digitize masking spacing integrity thresholds speech maps grid sensitivity meta plots; do
    python analysis/"$name".py
done
Rscript analysis/check.R
python analysis/validate.py
