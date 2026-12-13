#!/bin/bash
# Prueba de la tiza (5 s): fotogramas + efectos + ambiente → prueba_tiza.mp4
set -e; cd "$(dirname "$0")"
node capturar.js
python3 sfx.py 5 eventos.json sfx.wav
python3 ambiente.py 5 ambiente.wav
ffmpeg -y -loglevel error -framerate 30 -i frames/f_%05d.jpg -i sfx.wav -i ambiente.wav \
  -filter_complex "[1:a]volume=1.6[s];[2:a]volume=0.8[a];[s][a]amix=inputs=2:normalize=0,alimiter=limit=0.82:level=disabled,aresample=48000[o]" \
  -map 0:v -map "[o]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart prueba_tiza.mp4
