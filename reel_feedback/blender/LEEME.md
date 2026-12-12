# Escenas 3D con Blender (plantilla)

- `comun.py`: arranque de la escena (Cycles en CPU, 1080×1920, fondo verde de la marca, luces, cámara, materiales con
  la paleta, `box`, `key`/`keyv` y `renderizar`). Cada escena nueva hace `from comun import *` y `args(n_fotogramas)`.
- Ejemplos: `escena_fichas.py` (caen fichas y una flecha dorada las «descarga») y `escena_movil.py` (móvil 3D con la
  pantalla de inicio y el icono NV que aterriza; usa `logo_nv.png`).
- Renderizar: `./render_tandas.sh escena.py frames_x <primero> <último> 65 32`. Solo los fotogramas que se ven en el reel.
- Pasar a webm (para el HTML): `ffmpeg -framerate 30 -i frames_x/f_%04d.png -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libvpx-vp9 -g 1 -crf 26 -b:v 0 -an x.webm`
  (si se empieza en un fotograma > 1, rellena los primeros con copias del primero para que el tiempo del clip cuadre).
- Velocidad orientativa: 65 % y 32 muestras ≈ 30 s por fotograma; 55 % y 28 muestras ≈ 20 s (vale para escenas de
  colores planos). Planifica 2-3 escenas cortas (2-4 s) por reel, repartidas, y lánzalas en cuanto esté el guion.

## Realismo (Nico, 12-dic)
Después de `cam, obj = camara(...)`, llama a `realismo(cam, obj)`: desenfoque suave enfocado al objeto, luz de recorte por
detrás y rebote cálido desde abajo. El fondo sigue siendo `#2D3E36`. Para los materiales usa
`mat_real('hoja', '#F1EAD6', 'papel')`, `'madera'`, `'carton'`, `'plastico'` o `'metal'` en vez de `mat(...)`, porque llevan
micro-relieve. Si hay tiempo, sube las muestras a 40–48.
