# Reel «¿Y si la nota no es lo que más ayuda a aprender?»

La pizarra de Nico · 1080×1920 · 30 fps · MP4 (H.264 + AAC) · 45–50 s

## Archivos

| Archivo | Qué es |
|---|---|
| `reel.html` | La animación: 7 escenas en HTML + SVG + JavaScript. Cada fotograma es una función del tiempo (`renderAt(t)`). |
| `tiempos.js` | **Duración de cada escena** y momento de cada palabra clave. Es lo único que hay que tocar para cuadrar con la voz. |
| `capturar.js` | Captura la página fotograma a fotograma con Playwright (en `frames/`). |
| `musica.py` | Música original generada con código (numpy): piano suave, acordes y bajo. Sin muestras ni descargas. |
| `ajustar_tiempos.py` | Lee `voz.wav`, detecta las pausas entre frases y reescribe las duraciones en `tiempos.js`. |
| `montar.sh` | Lo une todo con ffmpeg y genera el MP4. |
| `fonts/` | Lora y Poppins (licencia OFL, incluida). |

## Cuando tengas la voz

1. Copia tu grabación en esta carpeta con el nombre `voz.wav`. Que empiece a hablar en el segundo cero, sin silencio delante.
2. `python3 ajustar_tiempos.py` → ajusta las duraciones de las 7 escenas a tus pausas (con `--ver` solo enseña la propuesta).
3. `./montar.sh` → genera `reel_feedback.mp4`, con la voz normalizada y la música por debajo (baja sola cuando hablas).

Si alguna palabra resaltada no cae exactamente cuando la dices, pon en `CLAVES` (en `tiempos.js`) el segundo exacto,
contado desde el inicio de su escena, y vuelve a ejecutar `./montar.sh`. Los instantes calculados de todas las palabras
clave quedan en `tiempos_calculados.json` después de cada montaje.

Volumen de la música: variable `MUSICA_VOL` al principio de `montar.sh` (0.16 por defecto).

## Revisar sin montar

- Abrir `reel.html?play` en el navegador: reproduce la animación en tiempo real.
- `reel.html?t=12.5`: congela ese instante.
- `node capturar.js --solo 0,5,12.5` guarda esos instantes en `previas/`.

Requisitos: Node con Playwright y Chromium, Python 3 con numpy y ffmpeg.
