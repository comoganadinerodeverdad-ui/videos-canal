#!/bin/bash
# Renderiza todos los iconos en tandas de menos de 9 minutos (salta los ya hechos). Uso: ./render_iconos.sh <salida> [lista]
cd "$(dirname "$0")"; OUT="$1"; L="${2:-todos}"
for pasada in 1 2 3 4 5; do timeout 530 python3 iconos.py "$OUT" "$L" 640 40 2>&1 | grep -E "^icono" ; done
ls "$OUT" | wc -l
