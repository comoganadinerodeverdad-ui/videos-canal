# Reel «¿Y si la nota no es lo que más ayuda a aprender?»

La pizarra de Nico · 1080×1920 · 30 fps · MP4 (H.264 + AAC) · 45–50 s

## Archivos

| Archivo | Qué es |
|---|---|
| `reel.html` | La animación: 7 escenas en HTML + SVG + JavaScript. Cada fotograma es una función del tiempo (`renderAt(t)`). |
| `tiempos.js` | **Duración de cada escena** y momento de cada palabra clave. Es lo único que hay que tocar para cuadrar con la voz. |
| `capturar.js` | Captura la página fotograma a fotograma con Playwright (en `frames/`). |
| `musica.py` | Música original generada con código (numpy): piano suave, acordes y bajo. Sin muestras ni descargas. |
| `preparar_voz.py` | Monta `voz.wav` desde `voz_original.mp3` con la última toma buena de cada frase (lista `TOMAS`), y escribe en `tiempos.js` la duración de cada escena y los tramos con voz. |
| `personaje/` | Poses del maestro (hoja de Gemini) y `recortar.py`, que las recorta con fondo transparente y contorno oscuro. |
| `montar.sh` | Lo une todo con ffmpeg y genera el MP4. |
| `fonts/` | Lora y Poppins (licencia OFL, incluida). |

## Montar

1. `python3 preparar_voz.py` → crea `voz.wav` con las tomas buenas y cuadra los tiempos de las escenas.
   Si regrabas una frase, cambia sus segundos en `TOMAS`. Las pausas entre frases se ajustan con `PAUSA`.
2. `./montar.sh` → genera `reel_feedback.mp4`, con la voz normalizada y la música por debajo (baja sola cuando hablas).

Para añadir una frase nueva: añade su toma a `TOMAS`, su escena en `reel.html` (lista `ESC`) y su entrada en `CLAVES`.

Si alguna palabra resaltada no cae exactamente cuando la dices, pon en `CLAVES` (en `tiempos.js`) el segundo exacto,
contado desde el inicio de su escena, y vuelve a ejecutar `./montar.sh`. Los instantes calculados de todas las palabras
clave quedan en `tiempos_calculados.json` después de cada montaje.

Volumen de la música: variable `MUSICA_VOL` al principio de `montar.sh` (0.16 por defecto).

## Revisar sin montar

- Abrir `reel.html?play` en el navegador: reproduce la animación en tiempo real.
- `reel.html?t=12.5`: congela ese instante.
- `node capturar.js --solo 0,5,12.5` guarda esos instantes en `previas/`.

Requisitos: Node con Playwright y Chromium, Python 3 con numpy y ffmpeg.
