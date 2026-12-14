#!/usr/bin/env bash
# Renderiza una escena 3D en tandas de 14 fotogramas (≈ 7 min, por debajo de 9), saltando los ya hechos.
#   ./render_tandas.sh <escena.py> <carpeta> <primero> <último> [resolución_%] [muestras]
# Renderiza SOLO los fotogramas que se ven en el reel (calcúlalos antes con los tiempos de la voz).
# Si una tanda se corta, vuelve a lanzarlo: sigue donde se quedó.
set -uo pipefail
cd "$(dirname "$0")"
ESC=$1; OUT=$2; A=$3; B=$4; PCT=${5:-65}; SPL=${6:-32}
mkdir -p "$OUT"
for pase in 1 2; do
  for a in $(seq "$A" 14 "$B"); do
    b=$((a + 13)); [ $b -gt "$B" ] && b=$B
    falta=""; for f in $(seq $a $b); do [ -f "$OUT/f_$(printf %04d $f).png" ] || { falta=$f; break; }; done
    [ -z "$falta" ] && continue
    echo "tanda $falta-$b"; timeout 530 python3 "$ESC" "$OUT" "$PCT" "$SPL" "$falta" "$b" > /dev/null 2>&1 || echo "tanda $falta-$b cortada"
  done
done
n=0; for f in $(seq "$A" "$B"); do [ -f "$OUT/f_$(printf %04d $f).png" ] && n=$((n+1)); done
echo "$OUT: $n/$((B - A + 1)) fotogramas"
