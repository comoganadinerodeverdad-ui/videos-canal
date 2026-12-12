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

## Aula y personajes de Gemini (versión 3)
- `personaje/aula.jpg`: fondo del aula. `aula(id, { vista })` la usa en tres planos: `aula` (general), `pizarra` (acercado, para escribir con tiza) y `cerca` (desenfocado, primeros planos). Una franja verde oscura arriba mantiene legible el texto.
- `personaje/recortar2.py`: recorta las hojas `maestro_poses3.png`, `nina_poses.png` y `nino_poses.png` (4 poses cada una) y escribe `personaje/poses.js` con sus proporciones.
- `pj(id, pose, x, pies, alto)` coloca un recorte y `poseOn(t, desde, hasta)` cambia de pose con un pequeño rebote.
- `sfx.py`: efectos de sonido sintetizados a partir de `eventos.json` (los genera la captura).


## Portada con título grande (regla de Nico, 12-dic)
- La tarjeta del gancho es `O('s1_card', 510, 800, portada([...líneas]), 'portada')`: de 2 a 4 líneas, con un máximo de 6 a
  8 palabras (versión corta si el gancho es largo). `fitPortada()` ajusta la letra entre 120 y 170 px.
- El maestro, el sello y Pizarrín van pequeños y a los lados. El `reel_feedback.mp4` guardado es el de antes de esta regla.
- `montar.sh` saca `portada.jpg` y `portada_miniatura.png` (200 px y recorte 3:4). Enséñasela a Nico al entregar.

## Más reales (Nico, 12-dic)
- `camina(t, t0, d, { x, y, s })` dentro de `setPj` o `setMaestro`: el personaje llega andando (ejemplo en las escenas s3 y s6b).
- La luz de las ventanas cambia sola en `aula()` (`{ luz: false }` la quita).
- La boca del avatar es más fina. `ambiente.py` pone un ambiente de aula muy bajito (`AMBIENTE_VOL`).
- Sin textura de cámara: Nico lo descartó.
