# Biblioteca de escenas de Blender (regla de Nico, 12-dic)

«Las escenas de Blender también guárdalas y reutilízalas para otras veces. Cuando haya que crear nuevas, crea nuevas,
pero si hay algo que se puede repetir, pues eso.»

## Cómo se usa
1. **Antes de crear una escena nueva para un reel, mira este catálogo.** Si una escena encaja con lo que dice la voz,
   reutilízala: copia `clip.webm` a `blender/` del reel y sincroniza su momento clave con la palabra
   (`clipMap(GT, inicio, 0, segundo_de_la_palabra, MOMENTO_CLAVE)`, como en `reel_2026-12-17/reel.html`).
2. Si encaja pero no del todo, por ejemplo con otro color u otro objeto, copia `escena.py`, cámbialo y renderízalo como
   escena nueva (`comun.py` y `logo_nv.png` están aquí al lado). En las versiones nuevas usa `realismo()` y `mat_real()`.
3. **Cada escena nueva que hagas, añádela aquí al entregar el reel:** una carpeta con `clip.webm` (VP9, 1080×1920, todos
   los fotogramas clave, para el HTML), `clip.mp4`, `escena.py`, `tira.jpg` (2 fps) y una fila en la tabla.
4. **No repetir la misma escena en reels seguidos**, y como mucho una escena reutilizada por reel, para que cada vídeo
   tenga algo nuevo. Al reutilizar, anota el reel en la columna «Usada en».
5. Nada de texto dentro de las escenas, con el fondo `#2D3E36` y la paleta de la marca.

`tira.jpg` = 2 fotogramas por segundo, para verla de un vistazo:
`ffmpeg -i clip.mp4 -vf "fps=2,scale=135:-1,tile=10x1" -frames:v 1 tira.jpg`

## Catálogo
| Carpeta | Qué se ve | Sirve para (metáforas) | Duración | Momento clave | Usada en |
|---|---|---|---|---|---|
| `fichas_caen_descarga/` | Caen cinco fichas de colores (cabecera de materias y renglones, sin texto), se apilan con rebote y baja una flecha dorada que «descarga» sobre el montón | fichas, materiales, descargar, imprimir, preparar la clase, «todo listo», organizar | 4,0 s | 3,27 s (`TAP = 98/30`: la flecha toca el montón) | 17-dic «Cómo funciona mi web» |
| `movil_app_nv/` | Un móvil sube y se endereza, se enciende la pantalla de inicio (iconos de colores, sin texto) y el icono NV vuela a su hueco | la web en el móvil, instalar la app, «tenerlo a mano», familias, avisos | 4,0 s (webm) / 3,4 s (mp4) | 2,8 s (`ATERRIZA = 84/30`: el icono NV aterriza) | 17-dic «Cómo funciona mi web» |
| `libro_entrada_cine/` | Un libro se abre, pasan tres páginas y sale una entrada de cine con troquel y estrella | leer por placer, libros, cine, historias, «salir de la lectura», recompensa, invitación | 5,0 s | 2,2 s (`TICKET`: asoma la entrada) | 15-dic «¿Seguirías yendo al cine?» |

## Ideas para las siguientes (cuando el guion las pida, se crean y se añaden aquí)
Reloj de arena o reloj de pared (tiempo, rutinas), llave que abre un candado (motivación, «la clave»), escalera que se
construye (progreso, pasos), bombilla que se enciende (idea), lupa sobre una hoja (revisar, el error), semilla que crece
(aprendizaje lento), puzle que encaja (cooperativo), balanza (evaluar), sobre que se abre (familias, mensaje).
