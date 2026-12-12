# Plantilla de carruseles (la hace Code desde el 11-dic)

Norma completa: `produccion/carruseles/LEEME.md` en la rama `entregas`. Ejemplos aprobados: Lengua 5.1 y CM 2.3
(`produccion/carruseles/ejemplos/`). Esta plantilla los iguala en código, con ilustraciones 3D propias.

## Pasos
1. Copia `carrusel_demo_lengua/` a `carrusel_<fecha>/` y rellena `contenido.json` con la ficha de la cola
   (`produccion/cola/<fecha>/carrusel.md`). **El texto literal del criterio va tal cual**: en `claves` pones las
   expresiones que se resaltan, copiadas letra por letra.
2. `python3 carrusel_plantilla/gen.py carrusel_<fecha>` → `slides.html`.
3. `node carrusel_plantilla/capturar.js carrusel_<fecha>` → `carrusel/01.jpg … 10.jpg` (1080×1350, JPG).
   Con `--solo 3,7` solo rehace esas diapositivas.
4. Hoja de contactos: `ffmpeg -pattern_type glob -i "carrusel/*.jpg" -vf "scale=432:-1,tile=5x2" hoja.jpg`.
   Revisa el texto cortado, el contraste, la NV en las 10 y que no aparezca «IA».
5. Entrega en `entregas/<fecha>/carrusel/` + `caption.txt` (rama `entregas`, nunca `main`). Pon la fila en `entregado`.

## Piezas
- `iconos/`: más de 25 iconos 3D (Blender, fondo transparente y sombra de pegatina) con la paleta de la marca:
  lápiz, hojas, lupa, documento con lupa, diana, portátil, libro abierto, bombilla, engranaje, bocadillos, sobre,
  sobre cerrado, libros, cuaderno, gráfica, regla, matraz, planta, reloj, termómetro, estrella, tiza, bandera de meta,
  trofeo, calendario, móvil y piezas de puzle de 4 colores.
  Para crear uno nuevo, añade una función `i_<nombre>` en `blender/iconos.py` y ejecuta
  `blender/render_iconos.sh iconos <nombre>` (unos 45 s por icono; salta los que ya existen).
- `assets/`: textura de pizarra, grano de papel, logo NV real, Pizarrín (`mascot.png`) y poses del avatar de Nico.
- `estilo.css`: todos los estilos. Lora para títulos y Poppins para textos (en `fonts/`, licencia OFL).
- Los campos opcionales de `contenido.json` (`tam`, `alto`, `top_pildora` y `oro`) sirven para ajustar textos largos.

## Identidad y trucos para que deslicen (ideas de Nico, 11-dic)
- Portada con el avatar 3D de Nico señalando la pregunta, Pizarrín y la píldora «DESLIZA →».
- **Sigue la línea:** una línea de tiza dorada cruza las 10 diapositivas sin cortarse. Al deslizar, continúa en la
  siguiente; Pizarrín sale en la 1 y llega en la 10.
- Otros trucos posibles, cuando el tema lo pida: un objeto que va cambiando un poco en cada diapositiva (un sobre
  que se abre), un icono que viaja por la línea, una palabra borrosa que se aclara al final o el zoom hacia un detalle.
- Nunca: logotipos de marcas, personas reales (salvo el avatar de Nico), datos de alumnado o del centro, ni la palabra «IA».


## Portada con título grande (regla de Nico, 12-dic)
- En `contenido.json`, `portada.pregunta` lleva el gancho en 2 a 4 líneas, con un máximo de 6 a 8 palabras. Si es largo,
  pon una versión corta. `portada.oro` marca la línea que va en rojo.
- El título va oscuro sobre una tarjeta crema, centrado, con la letra ajustada sola (60–86 px CSS, es decir, 120–172 px
  reales). Debajo va la píldora del área, el curso y el criterio. El avatar y Pizarrín van pequeños abajo.
- `capturar.js` genera `portada_miniatura.png`, con la portada a 200 px y el recorte 3:4 de la cuadrícula. Se la enseñas a
  Nico al entregar. Si sale el aviso «PORTADA: el título no cabe», acorta el título o pártelo en más líneas.
- Área, curso y criterio: SIEMPRE grandes, en la píldora de dos líneas bajo el título (regla de Nico, 12-dic).

## Enlace de la web grande (regla de Nico, 12-dic)
- La diapositiva 9 lleva `lapizarradenico.netlify.app` en una píldora crema, en Lora 28 px CSS, debajo de la tarjeta amarilla.
  `contenido.json` puede cambiar el enlace con `web` y la altura con `mas.top_enlace` (566 por defecto).
