# Reel 17-dic «Cómo funciona mi web» (idea propia, sin crédito de autor)

Guion: `guion.md` (copia de `produccion/cola/2026-12-17/guion.md`, rama `entregas`). Descripción: `caption.txt`.

| Escena | Frase (literal) | Qué se ve |
|---|---|---|
| s1_gancho | Todo lo que subo aquí, también lo tienes en mi web. | Portada con la frase; maestro saludando; un móvil con reels que, al decir «web», pasa a la web |
| s2_fichas | Fichas para el aula, listas para descargar e imprimir. | **Blender 1** (`blender/escena_fichas.py`): caen 5 fichas y una flecha dorada las «descarga» justo al decir «descargar» |
| s3_zonas | Hay una zona para cada materia: Lengua, Matemáticas y Conocimiento del medio. | La web en el móvil; cada zona entra al nombrarla |
| s4_descarga | Entras, eliges la que te interesa y descargas la ficha. | El cursor entra, elige Matemáticas y descarga; la ficha vuela a la niña |
| s5_gratis | Es gratis y no hace falta registrarse. | «Gratis» de sello; formulario de registro tachado; niños saludando |
| s6_instalar | ¿Quieres tenerla siempre a mano? Ábrela en el móvil y pulsa «Añadir a pantalla de inicio». | Menú del navegador con «Añadir a pantalla de inicio»; al final entra la escena 3D |
| s7_app | Y ya la tienes como una app. | **Blender 2** (`blender/escena_movil.py`): el icono NV aterriza en la pantalla de inicio justo al decir «app» |
| s8_semana | Voy subiendo material nuevo cada semana. | Calendario que pasa hojas; cae una ficha por semana |
| s9_perfil | El enlace está en mi perfil. | Tarjeta de perfil con el logo y la línea del enlace |
| s10_cierre | ¿Qué ficha te gustaría que preparase? Te leo en comentarios. | La web en grande hasta el final, pregunta y bocadillos de comentarios |

Las dos escenas de Blender van separadas (≈ 4 s y ≈ 25 s).

Renderizar: `cd blender && ./render_tandas.sh escena_fichas.py frames_fichas 120 65 32` (y `escena_movil.py frames_movil 150`).
Después pasa los PNG a webm: `ffmpeg -framerate 30 -i frames_X/f_%04d.png -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libvpx-vp9 -g 1 -crf 26 -b:v 0 -an X.webm`.
Al llegar el audio: rellena `TOMAS` en `preparar_voz.py`, ejecuta `python3 preparar_voz.py` y `./montar.sh`.
