# Plan de mejoras de los reels (acordado con Nico, 11-dic)

**Regla de fondo: no perder nunca la identidad de Nico.** Mismo avatar, misma voz tal cual, misma marca (verde,
dorado, crema, Lora/Poppins, logo NV, Pizarrín), mismo tono de maestro. Las mejoras se suman a lo aprobado; no lo sustituyen.
Cada mejora nueva se prueba primero en un reel y se queda en el estándar (CLAUDE.md) solo si a Nico le gusta.

## 1. Imágenes que Nico pide a Gemini (él las va mandando)
Siempre en una hoja 2×2 sobre fondo blanco liso, mismo estilo 3D, sin texto, adjuntando la imagen del personaje o del aula.

| # | Petición | Estado | Qué haré con ella |
|---|---|---|---|
| 1 | Cabeza del avatar de frente: boca cerrada, entreabierta, muy abierta y ojos cerrados | **hecho (11-dic)** | Boca que se mueve con la voz y parpadeo en las poses de frente. Antes, comprobar que las 4 cabezas coinciden en tamaño y posición; si no, pedir otra versión |
| 2 | Avatar: con un móvil hacia la cámara, señalando arriba, pensando, celebrando | **hecho (11-dic)** | Recortar con `recortar2.py` (umbral estricto: viste de blanco) y añadir a `POSES2` |
| 3 | Niño y niña: levantando la mano, mirando una tableta con sorpresa, pensando, saltando | **hecho (11-dic)** | Igual: recortes nuevos para cada niño |
| 4 | Fondos 9:16 sin personas ni texto: rincón de lectura, pasillo, patio y mesa de maestro en casa | **hecho (11-dic)** | Nuevas vistas como `aula(...)`, con franja oscura arriba y deriva lenta; un sitio distinto por reel según el guion |

Textos exactos para copiar en Gemini: ver el final de este archivo.

## 2. Mejoras que hago yo sin que Nico haga nada (hechas el 11-dic, en la plantilla `reel_feedback/`)
- **Escenas de Blender:** más cortas y centradas en el momento clave, para llegar a 3 por reel (mínimo siguen siendo 2,
  repartidas). Renderizar solo los fotogramas que se ven y tandas de 14 fotogramas para no pasar de 9 minutos.
- **Música:** una melodía y un ritmo distintos en cada reel (semilla, tonalidad y tempo en `musica.py`), siempre suave y propia.
- **Fondos:** cuando lleguen los de la petición 4, un sitio distinto por reel.

## 3. Datos (cuando Nico diga sí)
- Leer en vidIQ las estadísticas de los reels publicados (Instagram/TikTok): segundo en que se va la gente, qué gancho
  funcionó mejor y cuáles se guardan más. Ajustar gancho y ritmo con esos datos.

## 4. Ideas de Nico para probar (11-dic, a partir de un carrusel de trucos «virales» que vio)
Son sobre todo **para los carruseles** (ver `carrusel_plantilla/LEEME.md`; «sigue la línea» ya va en la plantilla).
Si alguna sirve, también en los reels. Se adaptan a la marca de Nico (verde, tiza, Pizarrín y su avatar). No se copia el estilo, los textos ni la
estética de ninguna cuenta: se toma solo la mecánica. Usar una por reel, cuando el guion lo pida, y anotar cuál funcionó.

| Idea | Cómo la uso en un reel | Cuándo encaja |
|---|---|---|
| Caminar entre pantallas | Pizarrín (o el avatar) cruza de una escena a la siguiente andando: la transición la hace él | Presentaciones y vídeos de «quién soy» |
| Objeto viajero | Una tiza, una estrella o una nota recorre una línea de tiza a través de las escenas y llega al mensaje final | Cierres con una idea principal |
| Sigue la línea | Líneas de tiza de colores que unen los pasos; cada paso se enciende cuando la voz lo dice | Guiones de paso a paso |
| Descubrir poco a poco | Un sobre o una caja que se abre un poco en cada escena, y dentro está la idea final. Buena escena de Blender | Ganchos con misterio («te cuento el truco al final») |
| Zoom hasta el detalle | La cámara se acerca escena a escena a un cuaderno o a una ficha hasta que se lee el detalle clave | Mostrar una ficha o un truco concreto |
| Revelar lo borroso | La palabra o la imagen clave empieza pixelada o borrosa y se aclara justo cuando la voz la dice | Palabra clave del gancho; retiene hasta el final |
| Historia con giro | El gancho es una situación graciosa inventada («Pablo, no has hecho los deberes…») y luego «tranquilo, no existe ningún Pablo» y llega la idea. Siempre ficticia, sin datos de alumnos | Solo si el guion de Nico la trae: el guion no se cambia |

También se puede valorar, si Nico quiere, sacar de cada reel un **carrusel** de 6 a 9 imágenes con los mismos dibujos
y la misma marca (la portada con el gancho, un paso por imagen y la tarjeta final). Pendiente de su sí.

## 5. Más reales (Nico, 12-dic)
| Mejora | Decisión de Nico | Estado |
|---|---|---|
| Textura de cámara (grano, temblor de mano) | **NO** | descartado, no proponer más |
| Luz que cambia: haces de sol de la ventana y una nube que pasa (`luzVentana`/`drawLuz`, va sola en `aula()`) | «bien, puede estar bien» | hecho en la plantilla |
| Escenas de Blender más realistas: `realismo(cam, objetivo)` y `mat_real(...)` en `blender/comun.py` (desenfoque, luz de recorte, rebote cálido, papel, madera y cartón con relieve) | «sí» | hecho; usar en cada escena nueva |
| Ambiente de aula muy bajito (`ambiente.py`, `AMBIENTE_VOL` en `montar.sh`) | «pruébalo» | hecho; prueba para que Nico lo valide |
| Boca del avatar más fina (sílabas irregulares, fundido entre bocas y boca abierta que se estira) | «si quieres» → tras la demo: «todo bien excepto el movimiento de boca; si no se puede mejorar, quítalo» | **QUITADA** (`HABLA = false`); queda el parpadeo y el cuerpo que sigue la voz |
| Piernas articuladas al andar (`prueba_andar/`, marioneta de código) | Nico: «igual es peor» → descartado | NO usar; seguir con `camina()`. Para andar de verdad harían falta poses de lado andando (hoja de Gemini, 2–3 por personaje) |
| Pizarrín en 3D que anda (`prueba_pizarrin3d/`) | «No está mal. De vez en cuando, sí» (corregido: andaba hacia atrás) | **APROBADO** (12-dic: «este tipo de cosas con más movimientos de vez en cuando»): usar de vez en cuando y añadir movimientos nuevos (saltar, saludar, señalar…) |
| Demo de 10 s con todo (`demo_mejoras/`) | «Todo bien excepto la boca. El resto genial» | aprobado (12-dic) |
| Personajes que **andan por el aula** (`camina(t, t0, d, {x, y, s})`), no siempre plantados en el centro | idea de Nico | hecho; usar en cada reel |
| Variar el tipo de escena: no repetir siempre la misma composición (planos distintos, fondos nuevos, Blender, primer plano) | idea de Nico | regla fija |
| Pizarra que se dibuja con tiza trazo a trazo (`prueba_tiza/`, idea sacada de Stickman Video Director, hecha a nuestra manera) | «Está muy muy bien. Aprobado, se puede usar bastante» y «lo de la tiza 100 %» (13-dic) | **APROBADA**: usar a menudo, sincronizada con la palabra clave |
| Monigotes animados que actúan la idea (`prueba_monigotes/`, solo código, gratis; estilo de la captura que mandó Nico: cara blanca, pelo, ropa, guantes, sobre las ilustraciones del aula) | «Se mueven bastante bien… para distintas situaciones» (13-dic) | **APROBADOS** para algunas ocasiones, en principio no en el mismo reel que los personajes 3D |
| Herramientas gratuitas: Three.js (3D en la página), Manim (Mates) y Rough.js (dibujado a mano), en `pruebas_herramientas/` | «Muy bien, todas aprobadas, en especial la de Three.js» (13-dic) | **APROBADAS**: usar la que mejor venga en cada reel. Reparto por reel: 2 escenas de Blender + 1 o 2 de Three.js |
| Lo aprendido de la referencia del personaje con tarjetas (13-dic): una idea por pantalla, enseñar con tarjetas u objetos, cambios cada 1–2 s, sensación de avance | «Solamente quiero que te fijes para saber qué mejorar» (13-dic) | solo como ideas de mejora |
| Web con cámara que avanza por escenas 3D, como la web del hotel (referencia 2 del 13-dic) | «Lo segundo es para crear una web así igual» (13-dic) | **idea para la web futura**: no empezar hasta que Nico lo pida |
| Clips cortos que graba Nico cuando se los pida (manos, materiales, sonidos) | «en algún momento puntual» | pedir solo cuando haga falta, con una lista concreta |

## Textos para Gemini (listos para copiar)
PETICIÓN 1 — Que tu personaje hable
Usa exactamente este personaje (adjunto la imagen). Hazme una hoja 2×2 sobre fondo blanco liso, mismo estilo 3D de dibujos, con SOLO LA CABEZA de frente, idéntica en tamaño, ángulo y posición en las 4 casillas: 1) boca cerrada sonriendo, 2) boca entreabierta hablando, 3) boca muy abierta (como diciendo «a»), 4) ojos cerrados (parpadeo). Sin cuerpo, sin sombras en el suelo, sin texto.

PETICIÓN 2 — Posturas nuevas de tu personaje
Mismo personaje (adjunto), cuerpo entero, hoja 2×2 sobre fondo blanco liso, sin texto: 1) sujetando un móvil con la pantalla hacia la cámara, 2) señalando hacia arriba con el índice, 3) pensando con la mano en la barbilla, 4) celebrando con los dos brazos arriba.

PETICIÓN 3 — Posturas nuevas de los niños (una hoja por niño, adjunta su imagen)
Mismo niño o niña, cuerpo entero, hoja 2×2 sobre fondo blanco liso, sin texto: 1) levantando la mano para participar, 2) mirando una tableta con cara de sorpresa, 3) pensando con la mano en la barbilla, 4) saltando de alegría.

PETICIÓN 4 — Fondos nuevos (uno por imagen)
Mismo estilo 3D de dibujos que esta aula (adjunta aula.jpg), formato vertical 9:16, sin personas y sin texto en ninguna pared ni cartel: a) rincón de lectura con estanterías y cojines, b) pasillo del colegio con percheros, c) patio del colegio de día, d) mesa de trabajo de un maestro en casa por la tarde, con portátil y lámpara.

## 6. Crecer en seguidores (13-dic)
| Idea | Quién | Estado |
|---|---|---|
| Ganchos para compartir y guardar en cada pieza (caption y diapositiva 10 siempre; en el reel si lo dice el guion) | yo | en marcha desde la próxima pieza |
| Series con nombre fijo | yo, según el guion | cuando encaje |
| «Comenta FICHA y te la mando» con ManyChat (gratis, permitido por Instagram) | Nico lo activa una vez (unos 20 min); yo preparo palabras y mensajes | pendiente de Nico |
| Colaboraciones con otros maestros (post compartido) | yo preparo pieza y mensaje; Nico lo envía | cuando Nico quiera |
| Mirar qué publicaciones traen seguidores (capturas de «Estadísticas» de cada post) | Nico manda capturas; yo saco conclusiones | más adelante: el 13-dic hay ~20 seguidores (16 son amigos), aún no hay datos que analizar |
| Etapa actual (0–1000): llegar a gente que NO te sigue: reels con gancho fuerte en el 1.er segundo, «Reels de prueba» de Instagram (se enseñan solo a no seguidores), publicar con constancia, perfil claro (bio + destacados) y compartir las fichas en grupos de maestros | yo preparo; Nico publica | prioridad ahora |
| Comentar o seguir de forma automática | — | **NO** (Instagram lo castiga) |


## 7. Lo que aprendemos de @rinconprofe en TikTok (20-dic; Nico: «sin perder mi identidad y a quién va dirigido lo que enseño»)
Análisis con vidIQ de sus 10 últimos vídeos y, escena a escena, del más visto.
- **Qué es:** la cuenta de una empresa (4Docentes, Mi Destino Docente, preparia.cat). Sube un vídeo al día de 50 a 60 s, siempre
  con la misma plantilla, y anuncia herramientas gratis. Tiene 3.769 seguidores, muy pocos para sus visitas: se comparte, pero
  no crea comunidad.
- **Funciona** un problema urgente y concreto resuelto con algo gratis:
  - destino a 90 km: 75 mil visitas, 1.400 compartidos y 2.300 guardados;
  - la peli de fin de trimestre: 25 mil;
  - oposiciones: 19 mil.
- **No funciona** lo que no resuelve nada urgente: la curiosidad de la goma de pan (813) y la canción de los ODS (411).
- **Cómo está montado el de 75 mil:**
  - gancho en forma de pregunta con un número y un «tú» («¿Y si te dan un destino a 90 km?»);
  - después aprieta el problema y da la solución en 3 bloques (cada problema con su respuesta);
  - cierra con una prueba («gratis, 120.000 docentes») y la web en pantalla;
  - cómic 2D con onomatopeyas, un corte cada 2 o 3 s, efectos de sonido en cada acción;
  - **subtítulos grandes, palabra por palabra, durante todo el vídeo**;
  - la descripción pide «guarda esto» o «mándaselo a ese compi».
- **Qué cogemos, SIN perder la identidad de Nico** (su voz, su avatar, Pizarrín, su marca, maestros de primaria y familias, su tono):
  1. **Versión para TikTok con subtítulos grandes**, palabra a palabra. PRUEBA en el próximo reel, cuando Nico mande el audio (Nico, 20-dic: «no lo hagas hasta que te mande el audio»). El código ya está en `reel_2026-12-22/reel.html` (`?subs`, apagado por defecto) y en `capturar.js --query subs`.
     Instagram sigue con la versión de siempre. Ver si en TikTok la gente lo ve más tiempo.
  2. **Ganchos de problema urgente con un número y un «tú»**, dentro de sus temas de primaria (notas, familias, evaluar por
     criterios, rabietas, deberes…). Proponerlos en los guiones nuevos, sin tocar nunca un guion ya grabado.
  3. **La web como solución gratis** en el centro del vídeo cuando haya fichas: «ya está hecho, gratis en mi web».
  4. **Temas ligados al momento del curso:** notas, vuelta de vacaciones, reuniones con familias, primer día.
  5. **Descripción:** pedir siempre «guárdalo» y «mándaselo a ese compi o a esa familia que…».
- **Qué NO cogemos:** la voz sintética, la cuenta de empresa, los anuncios, las curiosidades sin utilidad y los temas que
  no son de primaria (oposiciones de otras comunidades, institutos).
