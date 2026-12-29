#!/usr/bin/env bash
# Monta el reel completo: fotogramas (Playwright) + música (código) + voz (voz.wav) -> MP4.
#
#   ./montar.sh
#
# Con voz.wav en esta carpeta  -> reel.mp4 (versión final)
# Sin voz.wav                  -> reel_sin_voz.mp4 (solo música, para revisar la animación)
set -euo pipefail
cd "$(dirname "$0")"

FPS=30
MUSICA_VOL=0.16   # volumen de la música bajo la voz (0.10 = más baja, 0.22 = más alta)
SFX_VOL=0.55      # volumen de los efectos de sonido (0 = sin efectos)
AMBIENTE_VOL=${AMBIENTE_VOL:-1.0}  # ambiente de aula muy bajito (0 = sin ambiente; 1.5 = algo más presente)
# MUSICA_ESTILO=lectura ./montar.sh  -> elige el estilo (calma, luz, tarde, paseo, lectura, alegre); si no, sale del nombre de la carpeta

echo "1/3 · Capturando fotogramas…"
node capturar.js --fps "$FPS" --workers "${WORKERS:-4}"
DUR=$(cat duracion.txt)

echo "2/3 · Generando música original (${DUR} s)…"
python3 musica.py "$DUR" musica.wav "${MUSICA_ESTILO:-$(basename "$PWD")}"
python3 sfx.py "$DUR" eventos.json sfx.wav
python3 ambiente.py "$DUR" ambiente.wav

VIDEO=(-framerate "$FPS" -i frames/f_%05d.jpg)
CODEC=(-c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -profile:v high -level 4.1 -r "$FPS"
       -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t "$DUR")

echo "3/3 · Uniendo con ffmpeg…"
if [ -f voz.wav ]; then
  # La voz se normaliza y la música baja sola (sidechain) cada vez que hablas.
  ffmpeg -v error -stats -y "${VIDEO[@]}" -i voz.wav -i musica.wav -i sfx.wav -i ambiente.wav -filter_complex "
    [1:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-1.5:LRA=9,apad[v];
    [v]asplit=2[voz][sc];
    [2:a]aresample=48000,aformat=channel_layouts=stereo,volume=${MUSICA_VOL}[m];
    [m][sc]sidechaincompress=threshold=0.02:ratio=6:attack=25:release=450[mb];
    [3:a]aresample=48000,volume=${SFX_VOL},apad[fx];
    [4:a]aresample=48000,volume=${AMBIENTE_VOL},apad[amb];
    [voz][mb][fx][amb]amix=inputs=4:duration=first:normalize=0,alimiter=limit=0.82:level=disabled[a]" \
    -map 0:v -map "[a]" "${CODEC[@]}" reel.mp4
  OUT=reel.mp4
else
  echo "   (no hay voz.wav: se monta solo con música)"
  ffmpeg -v error -stats -y "${VIDEO[@]}" -i musica.wav -i sfx.wav -i ambiente.wav -filter_complex \
    "[1:a]aresample=48000,volume=${MUSICA_VOL},apad[m];[2:a]aresample=48000,volume=${SFX_VOL},apad[fx];[3:a]aresample=48000,volume=${AMBIENTE_VOL},apad[amb];[m][fx][amb]amix=inputs=3:duration=first:normalize=0[a]" \
    -map 0:v -map "[a]" "${CODEC[@]}" reel_sin_voz.mp4
  OUT=reel_sin_voz.mp4
fi

ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of compact "$OUT"
echo "Hecho: $OUT"

# PORTADA CON TÍTULO GRANDE (regla de Nico, 12-dic): portada en miniatura (200 px y recorte 3:4 de la cuadrícula)
# para revisarla y enseñársela a Nico junto al vídeo.
# La portada NO es el primer fotograma del vídeo: sale de la vista ?portada (solo la miniatura del perfil)
node "$(dirname "$0")/capturar.js" --solo 0 --query portada --out portada_src >/dev/null && ffmpeg -v error -y -i portada_src/t_000.00.jpg -q:v 2 portada.jpg
python3 "$(dirname "$0")/../produccion/herramientas/miniatura.py" portada.jpg portada_miniatura.png || true
