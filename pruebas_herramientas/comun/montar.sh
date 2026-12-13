#!/bin/bash
# Monta una prueba HTML: ./comun/montar.sh <carpeta> <duración> <estilo de música>  → <carpeta>/prueba.mp4
set -e; D="$(cd "$(dirname "$0")/.." && pwd)/$1"; DUR=$2; EST=${3:-luz}; C="$(cd "$(dirname "$0")" && pwd)"
cd "$D"; node capturar.js
python3 "$C/sfx.py" "$DUR" eventos.json sfx.wav; python3 "$C/ambiente.py" "$DUR" ambiente.wav >/dev/null; python3 "$C/musica.py" "$DUR" musica.wav "$EST" >/dev/null
ffmpeg -y -loglevel error -framerate 30 -i frames/f_%05d.jpg -i musica.wav -i sfx.wav -i ambiente.wav \
  -filter_complex "[1:a]volume=0.30[m];[2:a]volume=1.4[s];[3:a]volume=0.8[a];[m][s][a]amix=inputs=3:normalize=0,afade=t=out:st=$(echo "$DUR-.6"|bc):d=0.6,alimiter=limit=0.82:level=disabled,aresample=48000[o]" \
  -map 0:v -map "[o]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart prueba.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of csv=p=0 prueba.mp4
