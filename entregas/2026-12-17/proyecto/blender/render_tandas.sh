#!/usr/bin/env bash
# Renderiza una escena 3D en tandas de 16 fotogramas (< 9 min cada una), saltando las ya hechas.
#   ./render_tandas.sh <escena.py> <carpeta> <n_fotogramas> [resolución_%] [muestras]
set -uo pipefail
cd "$(dirname "$0")"
ESC=$1; OUT=$2; N=$3; PCT=${4:-65}; SPL=${5:-32}
mkdir -p "$OUT"
for a in $(seq 1 16 "$N"); do
  b=$((a + 15)); [ $b -gt "$N" ] && b=$N
  falta=""; for f in $(seq $a $b); do [ -f "$OUT/f_$(printf %04d $f).png" ] || { falta=$f; break; }; done
  [ -z "$falta" ] && continue
  echo "tanda $falta-$b"; timeout 530 python3 "$ESC" "$OUT" "$PCT" "$SPL" "$falta" "$b" > /dev/null 2>&1 || echo "tanda $falta-$b cortada"
done
echo "$OUT: $(ls "$OUT" | wc -l)/$N"
