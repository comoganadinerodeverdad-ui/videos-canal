#!/usr/bin/env bash
# Renderiza la escena 3D en tandas de 18 fotogramas (< 9 min cada una) y la une en escena3d.webm
#   ./render_tandas.sh [resolución_%] [muestras]
set -euo pipefail
cd "$(dirname "$0")"
PCT=${1:-65}; SPL=${2:-32}; OUT=frames3d
mkdir -p $OUT
for a in $(seq 1 18 150); do
  b=$((a + 17)); [ $b -gt 150 ] && b=150
  if [ -f $OUT/f_$(printf %04d $b).png ]; then continue; fi
  echo "tanda $a-$b"; timeout 530 python3 escena_libro_cine_v2.py $OUT $PCT $SPL $a $b > /dev/null 2>&1 || echo "tanda $a-$b cortada"
done
ls $OUT | wc -l
