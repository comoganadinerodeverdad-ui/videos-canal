# Biblioteca de escenas de Blender (regla de Nico, 12-dic)

«Las escenas de Blender también guárdalas y reutilízalas para otras veces. Cuando haya que crear nuevas, crea nuevas,
pero si hay algo que se puede repetir, pues eso.»

**Aclaración de Nico (12-dic): lo que mejora siempre es la innovación.** Casi siempre se hacen escenas NUEVAS. Esta
biblioteca es para reutilizar solo de forma muy puntual y, sobre todo, para partir de un código que ya funciona y hacer
cosas nuevas y mejores.

## Cómo se usa
1. **Por defecto, cada reel lleva escenas de Blender nuevas**, con objetos, metáforas y movimientos que no se hayan visto.
   Para no repetirse sin querer, mira antes qué hay en el catálogo.
2. **Reutilizar una escena tal cual es la excepción:** SOLO si de verdad hace falta (si no, no) y muy de vez en cuando, como mucho una en ese reel, nunca en reels
   seguidos y nunca como norma. Se copia `clip.webm` y se sincroniza su momento clave con la palabra
   (`clipMap(GT, inicio, 0, segundo_de_la_palabra, MOMENTO_CLAVE)`, como en `reel_2026-12-17/reel.html`).
3. El código `escena.py` sí se aprovecha siempre: sirve de punto de partida para escenas nuevas (`comun.py` y `logo_nv.png`
   están aquí al lado). En las nuevas usa `realismo()` y `mat_real()`.
4. **Cada escena nueva se añade aquí al entregar el reel:** una carpeta con `clip.webm` (VP9, 1080×1920, todos los
   fotogramas clave), `clip.mp4`, `escena.py`, `tira.jpg` (2 fps) y una fila en la tabla.
5. Nada de texto dentro de las escenas, con el fondo `#2D3E36` y la paleta de la marca.

`tira.jpg` = 2 fotogramas por segundo, para verla de un vistazo:
`ffmpeg -i clip.mp4 -vf "fps=2,scale=135:-1,tile=10x1" -frames:v 1 tira.jpg`

## Catálogo
| Carpeta | Qué se ve | Sirve para (metáforas) | Duración | Momento clave | Usada en |
|---|---|---|---|---|---|
| `fichas_caen_descarga/` | Caen cinco fichas de colores (cabecera de materias y renglones, sin texto), se apilan con rebote y baja una flecha dorada que «descarga» sobre el montón | fichas, materiales, descargar, imprimir, preparar la clase, «todo listo», organizar | 4,0 s | 3,27 s (`TAP = 98/30`: la flecha toca el montón) | 17-dic «Cómo funciona mi web» |
| `movil_app_nv/` | Un móvil sube y se endereza, se enciende la pantalla de inicio (iconos de colores, sin texto) y el icono NV vuela a su hueco | la web en el móvil, instalar la app, «tenerlo a mano», familias, avisos | 4,0 s (webm) / 3,4 s (mp4) | 2,8 s (`ATERRIZA = 84/30`: el icono NV aterriza) | 17-dic «Cómo funciona mi web» |
| `libro_entrada_cine/` | Un libro se abre, pasan tres páginas y sale una entrada de cine con troquel y estrella | leer por placer, libros, cine, historias, «salir de la lectura», recompensa, invitación | 5,0 s | 2,2 s (`TICKET`: asoma la entrada) | 15-dic «¿Seguirías yendo al cine?» |
| `cuaderno_posit_comentario/` | **Poly Haven.** Cuaderno abierto sobre una mesa de madera real. El círculo rojo de la nota sale volando, un pósit coral con «trazos» de comentario se posa en la página y entra rodando un lápiz | comentario en vez de nota, feedback, corregir, «sin nota», devolver un trabajo | 3,0 s | 1,53 s (`POSA = 46/30`: el pósit se posa) | demo de mejoras 12-dic (no publicada) |
| `pizarrin3d_anda/` | **Personaje.** Pizarrín en 3D (marco de madera, pizarra verde y su cara) entra andando desde la izquierda sobre suelo de madera real y se para en el centro, mirando hacia donde anda | Pizarrín dentro de una escena de Blender, solo de vez en cuando: llega a ver el objeto, presenta algo | 3,0 s | 2,5 s (se para) | prueba 12-dic (aprobada para usar de vez en cuando) |
| `caja_carton_cohete/` | **Metáfora: imaginación, juego libre.** Una caja de cartón real tiembla, se abren las solapas y se convierte en cohete: punta coral con aro dorado, aletas, ventanilla y llama; salta con estrellas (usa `cohete.py`) | Inventar, crear con poco, juego libre, «de una caja sale un cohete» | 4,0 s | 2,53 s (salto con llama) | reel 19-dic «Me aburro» |
| `cohete_despega_pinzas/` | **Metáfora: curiosidad que despierta, despegar.** El cohete de cartón tiembla, echa humo y despega; la cámara lo sigue entre un tendedero con estrellas de papel en pinzas que se balancean y un cielo de estrellas (usa `cohete.py`; renderizado hasta el fotograma 112) | Despertar, lanzarse, ganas, motivación, vacaciones | 3,7 s | 1,0 s (se separa del suelo) | reel 19-dic «Me aburro» |
| `bocadillos_cortos/` | **Metáfora: palabras que no llegan, se quedan cortas.** Dos bocadillos de diálogo (menta y coral) saltan hacia un boletín de notas sobre suelo de madera y caen antes de alcanzarlo (usa `piezas.py`) | Frases que no bastan, mensajes que no llegan, quedarse corto | 2,7 s | 1,3 s (los bocadillos caen cortos) | reel 20-dic «Llegan las notas» |
| `estrella_cae_pedestal/` | **Metáfora: miedo a perder la etiqueta, caer del pedestal.** Una estrella dorada brilla sobre un pedestal crema con estrellitas alrededor, tiembla, resbala y cae al suelo de madera, donde queda tumbada (usa `piezas.py`) | Etiquetas («eres un genio»), presión, miedo a fallar, perder el puesto | 2,8 s | 1,7 s (empieza a caer) | reel 22-dic «Eres un genio» |
| `navidad_reloj/` | **Reloj de arena de cinco minutos** (madera de nogal, cristal y arena dorada) que se balancea al posarse y empieza a caer; pila de libros y guirnalda de luces detrás (usa `navidad.py`) | Tiempo corto, «cinco minutos», rutina diaria, cuenta atrás, Navidad | 3,2 s | 0,33 s (empieza a caer la arena) | reel 24-dic «Cinco minutos» |
| `navidad_libro/` | **Libro que se abre y suelta estrellas** doradas en dos ráfagas, sobre madera con guirnalda (usa `navidad.py`) | Leer en voz alta, cuento, magia de la lectura, descubrir | 3,0 s | 1,8 s (`LIBRO_VOZ = 54/30`: segunda ráfaga) | reel 24-dic «Cinco minutos» |
| `navidad_pausa/` | **El reloj de arena se tumba (se para la arena) y el libro abierto se cierra** (usa `navidad.py`) | Parar, pausa, «mañana seguimos», dejar con ganas, fin del rato | 3,2 s | 0,53 s se tumba · 1,6 s se cierra el libro | reel 24-dic «Cinco minutos» |

## Ideas para las siguientes (cuando el guion las pida, se crean y se añaden aquí)
Reloj de arena o reloj de pared (tiempo, rutinas), llave que abre un candado (motivación, «la clave»), escalera que se
construye (progreso, pasos), bombilla que se enciende (idea), lupa sobre una hoja (revisar, el error), semilla que crece
(aprendizaje lento), puzle que encaja (cooperativo), balanza (evaluar), sobre que se abre (familias, mensaje).
