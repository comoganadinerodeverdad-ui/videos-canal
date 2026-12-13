#!/bin/bash
# Prueba de monigotes (10 s): fotogramas + música + efectos + ambiente → prueba_monigotes.mp4
set -e; cd "$(dirname "$0")"
node capturar.js
python3 sfx.py 10 eventos.json sfx.wav
python3 ambiente.py 10 ambiente.wav
python3 musica.py 10 musica.wav alegre
ffmpeg -y -loglevel error -framerate 30 -i frames/f_%05d.jpg -i musica.wav -i sfx.wav -i ambiente.wav \
  -filter_complex "[1:a]volume=0.30[m];[2:a]volume=1.4[s];[3:a]volume=0.8[a];[m][s][a]amix=inputs=3:normalize=0,afade=t=out:st=9.3:d=0.7,alimiter=limit=0.82:level=disabled,aresample=48000[o]" \
  -map 0:v -map "[o]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart prueba_monigotes.mp4
