# Vídeos de «La pizarra de Nico» — estándar de calidad

Este es el estándar aprobado por Nico (reel «¿Y si la nota no es lo que más ayuda a aprender?», diciembre 2026:
«está de putísima madre»). Todo reel animado nuevo debe alcanzar este nivel. **Plantilla de referencia:
`reel_feedback/`**: copia la carpeta, cambia el guion, las escenas y las tomas de voz, y reutiliza todo lo demás.

## LO MÁS IMPORTANTE (Nico, 13-dic)
**Al fin y al cabo, lo que importa es transmitir la información del guion de forma viral, que se entienda y con vitalidad.**
Todas las herramientas (personajes, tiza, monigotes, Blender, Three.js, Manim, Rough.js…) están al servicio de eso, nunca al revés.
- **Análisis del guion ANTES de montar nada** (obligatorio en cada reel). Escribe `analisis.md` en la carpeta del reel con:
  1. El mensaje central en una frase y lo que el espectador tiene que llevarse.
  2. El gancho: qué se ve en el primer segundo para que no deslice.
  3. Frase a frase: la idea, la palabra clave (y el instante en que se dice), y **el recurso visual que mejor la explica** y por qué
     (personajes/avatar, tiza, monigotes, Blender, Three.js, Manim, Rough.js, captura de la web…).
  4. El ritmo: dónde sube la energía, dónde hay un giro o sorpresa, y el remate final.
  5. Qué podría no entenderse, y cómo se refuerza con la imagen (sin añadir texto de más ni cambiar el guion).
- Al revisar el reel, la pregunta final es: **¿se entiende a la primera, engancha y tiene vida?** Si algo no ayuda a eso, se quita.

## Crecer en seguidores sin gastar tiempo de Nico (Nico, 13-dic: «quiero aumentar seguidores», «guarda esto»)
- **Nada de comentar ni seguir de forma automática** (Instagram lo trata como spam y puede cerrar la cuenta).
- En cada reel y cada carrusel, sin trabajo para Nico:
  - **Ganchos para compartir y guardar:** una frase que un maestro quiera reenviar a un compañero y un cierre del tipo «guárdalo
    para…». En el reel, solo si el guion lo dice (la voz no se cambia). En el carrusel (diapositiva 10) y en el caption, siempre.
  - **Series con nombre fijo** cuando encaje (por ejemplo «Criterio de la semana»), para que sigan esperando la siguiente.
- **«Comenta FICHA y te la mando»** (ManyChat, socio oficial de Instagram, versión gratuita): PENDIENTE de que Nico lo active una vez.
  Hasta entonces NO se pone en pantalla ni en el caption. Cuando esté activo: palabra clave por pieza y mensaje con el enlace de la web.
- **Colaboraciones con otros maestros** (post compartido en los dos perfiles): yo preparo la pieza y el mensaje de propuesta; Nico solo lo envía.
- **Números:** cuando Nico mande capturas de las estadísticas («Seguidores» de cada publicación), ver qué temas y formatos traen
  seguidores y hacer más de eso. Apuntarlo en `PLAN_MEJORAS.md`.

## Cómo trabajamos (reglas fijas de Nico para todos los vídeos)
- Nico manda **el guion y el enlace a su voz grabada**. Con eso se monta el reel completo, **siempre con el mismo nivel
  de detalle que el reel de referencia**: mismas escenas trabajadas, personajes 3D, sincronía de palabras clave,
  efectos de sonido, cámara viva, transiciones y control de calidad. Nunca una versión más simple.
- **La voz es su grabación tal cual. No se cambia ni una palabra del guion**, ni en el audio ni en el texto en pantalla.
  Solo se quitan las tomas repetidas (se queda la última) y los silencios largos.
- Vertical 1080×1920, **unos 45 s**, H.264 + AAC.
- **La portada NO es el primer fotograma del vídeo** (Nico, 31-dic/2-ene: «la portada solo es para verlo desde fuera, desde el perfil; una vez dentro, el vídeo engancha desde el principio»). El vídeo empieza ya con el gancho (segundo 0). La portada es solo la miniatura (`portada_miniatura.png`), que sale de la vista `reel.html?portada` (`montar.sh` la genera con `capturar.js --query portada`). Marca NV pequeña abajo a la derecha.
- **PORTADA CON TÍTULO GRANDE** (regla de Nico, 12-dic; reels y carruseles nuevos): ver la sección «Portada» más abajo.
- Mucho movimiento, ilustraciones o personajes 3D de dibujos, poco texto en pantalla y música propia suave por
  debajo de la voz.
- Final: tarjeta de crédito «Me inspiro en …» (ver Reglas de contenido).

## Formato
- 1080×1920, 30 fps, MP4 (H.264 crf 18, yuv420p, +faststart) con audio AAC 192k a 48 kHz. Duración: unos 45 s.
- Se monta con código: una página HTML + SVG + JS en la que cada fotograma es una función pura del tiempo
  (`window.renderAt(t)`), capturada fotograma a fotograma con Playwright (`capturar.js`, 4 workers, espera
  `document.fonts.ready` y `window.listo` con las imágenes cargadas) y unida con ffmpeg (`montar.sh`).
- Entrega siempre el MP4, el HTML y los scripts dentro de la carpeta del proyecto, y envía el MP4 al chat
  (SendUserFile) para que lo vea en el móvil.
- **Guárdalo todo siempre, pero solo en la rama de trabajo.** Haz commit y push de todo lo que hagas a la rama de
  trabajo. **Nunca hagas push a `main`**: cada subida a `main` cuesta 15 créditos de Netlify, y Nico pasa lo necesario
  a `main` él mismo los lunes y jueves. Lo generado (frames/, previas/, wav temporales) sigue fuera por `.gitignore`.
- Los mensajes de entrega a Nico van listos para copiar.

## Estilo de marca (idéntico en todos los reels)
- Fondo verde oscuro `#2D3E36`. Paleta: dorado `#C4A470`, crema `#F1EAD6`, coral `#E5836F`, amarillo `#F0CD5A`,
  menta `#8FCFAE` y azul `#8DBBD6`. Contornos `#1B261F` y rojo de nota `#D9453B`.
- Tipografías: Lora para títulos y palabras clave, Poppins para los textos. Se incluyen en `fonts/` con su licencia OFL.
- La portada (miniatura del perfil) es la tarjeta crema con el título; NO aparece en los primeros segundos del vídeo. La voz empieza en el segundo 0 y el gancho engancha desde el principio. Arriba va la etiqueta «LA PIZARRA DE NICO» (solo en la miniatura).
- La marca NV es **el logo real del perfil**: la imagen `produccion/assets/logo_nv.png` (copiada en `assets/` de cada reel),
  de unos 110 px, centrada en (977, 1620), por encima de todo (z-index 100) y en todos los fotogramas. Nunca una «NV»
  dibujada con texto. (Regla de Nico, 11-dic.)
- **Enlace de la web en pantalla:** cuando el guion diga «lo puedes ver en la web», `lapizarradenico.netlify.app` aparece
  GRANDE en una tarjeta crema redondeada con letra Lora, dentro de las zonas seguras, con entrada animada y sonido,
  durante toda esa frase y no antes. Si el audio no trae esa frase, no se pone en pantalla.
- **Descripción (caption.txt):** el enlace de la web va en un bloque aparte y visible, entre líneas separadoras
  (ver `produccion/COLA.md`). En YouTube, además con https:// para que sea clicable.
- Zonas seguras: nada importante en el 8,5 % superior, a la derecha del 87 % ni por debajo del 78 %.
- Texto en pantalla corto, de tamaño pequeño o mediano, sin párrafos ni subtítulos grandes.
- La mascota **Pizarrín** (una pizarra con ojos, brazos y piernas, dibujada en SVG) aparece en todas las escenas: mira,
  salta, camina y saluda.

## Portada con título grande (regla de Nico, 12-dic; vale para todos los reels y carruseles nuevos)
En el perfil la portada se ve diminuta y la gente no leía el título. En el primer fotograma del reel y en la diapositiva 1
del carrusel:
- **El gancho es lo más grande de la pantalla:** casi todo el ancho de la tarjeta, Lora negrita, mínimo unos 120 px de letra
  (en 1080×1920 y en 1080×1350), con un máximo de 6 a 8 palabras en 2 a 4 líneas. Si el gancho es más largo, pon una versión
  corta SOLO en la portada; la frase completa la dice la voz. Es la única excepción a «no cambiar el texto en pantalla».
- Contraste alto: texto oscuro `#1B261F` sobre tarjeta crema, y la palabra clave en coral o rojo.
- Centrado: la cuadrícula del perfil recorta a 3:4. Al reel le quita unos 240 px arriba y abajo, y al carrusel unos 34 px
  por cada lado. El título va en el centro, lejos de los bordes, respetando las zonas seguras.
- Pocos adornos: Pizarrín y el personaje, pequeños y a un lado. El sello del gancho, pequeño y debajo de la tarjeta.
- **Carrusel: área, curso y criterio SIEMPRE grandes** (Nico, 12-dic: «tiene que ser siempre más grande», que se lea desde el
  perfil). Van en una píldora coral bajo el título, en dos líneas («MATES 5.º Y 6.º» / «CRITERIO 7.2»), Poppins 800 a 34 px
  CSS (68 px en el JPG). Nunca más pequeña.
- Cómo está hecho:
  - Reel: clase `.portada` con `portada([líneas])` en `reel_feedback/reel.html`. `fitPortada()` ajusta la letra entre
    120 y 170 px.
  - Carrusel: `.portada` en `carrusel_plantilla/gen.py`. El script AJUSTE la deja entre 60 y 86 px CSS, que son 120–172 px
    en el JPG.
  - Las dos avisan si el título no cabe.
- **Comprobación obligatoria:** `produccion/herramientas/miniatura.py portada.jpg` hace la portada a 200 px y el recorte 3:4.
  `montar.sh` y el `capturar.js` del carrusel la generan solos: `portada_miniatura.png`. Si no se lee a 200 px, es pequeña.
  **Al entregar, enséñale a Nico la miniatura junto al vídeo o el carrusel** (SendUserFile).

## Personajes y aula (versión 3: la aprobada)
- Fondo: foto del aula generada con Gemini (`personaje/aula.jpg`), con tres planos: `aula` (general), `pizarra`
  (acercado, para escribir con tiza) y `cerca` (desenfocado, para primeros planos). Lleva una franja verde oscura
  arriba para que el texto se lea, y deriva lenta para que nunca esté quieta.
- El maestro es **el avatar 3D de Nico** (hecho con Gemini, con su consentimiento): poses saludo, explica, libro,
  bienvenida, entrega, escribe, agachado y sorpresa. Flota suavemente y «habla» siguiendo la envolvente de la voz.
- Alumnos de 4.º de primaria en el mismo estilo 3D: niño de camiseta coral y niña de coleta con camiseta azul. Cada uno
  tiene 4 poses (triste sentado leyendo, mirando de lado, contento leyendo y saludando).
- Los recortes salen de las hojas de Gemini con fondo blanco (`personaje/recortar2.py`, GrabCut + relleno desde el
  borde). Llevan el contorno oscuro horneado, como pegatinas. Si el personaje viste de blanco, hay que usar un umbral
  más estricto para no comerse la ropa.
- Para animar personajes nuevos: pídele a Nico hojas de Gemini con 4 poses en cuadrícula 2×2 sobre fondo blanco.

### Versión 4 (11-dic): cara que habla, poses nuevas y fondos nuevos (ya en la plantilla `reel_feedback/`)
- **Cara que habla y parpadea** (la boca está DESACTIVADA desde el 12-dic, ver «Más reales»; el parpadeo sigue): en las poses de frente (saludo, explica, bienvenida, libro, entrega, movil y senala),
  `maestro()` pone encima tres parches con borde suave: `boca_habla`, `boca_abierta` y `ojos_cerrados`. `setMaestro()`
  abre la boca según la envolvente de la voz, a un ritmo de unas 5 sílabas por segundo, y parpadea cada ~3,3 s.
  Solo se cambian la boca y los ojos, para no deformar el pelo ni la silueta de cada pose.
  - Las posiciones salen de `personaje_v4/` (`ajuste_caras.json` y `parches_caras.json`, obtenidos con
    `recortar_v4.py`) y se guardan en `personaje/poses.js` (`CARAS` y `PARCHES`).
  - En sorpresa, celebra y piensa no hay parches: ya tienen su propia expresión.
- **Poses nuevas del maestro:** movil (enseña un móvil; ideal para reels de la web), senala (señala arriba), piensa y
  celebra. Si se enseña la web en su móvil, superpón una captura en la pantalla.
- **Poses nuevas de los alumnos:** nino_/nina_ saluda2, tableta, piensa y salta. Al recortar se borró el logotipo de
  marca de las tabletas, que quedan en gris liso. Nunca enseñes logotipos de marcas.
- **Fondos nuevos:** `fondo(id, nombre, { blur, franja })` y `drawFondo()`, con `rincon_lectura` (lectura y libros),
  `pasillo` (entradas y transiciones), `patio` (recreo y convivencia) y `escritorio_casa` (preparar clase y la web).
  - Están en `personaje/fondos/`. Son de 576×1024: deriva suave y nunca más del 125 %.
  - Usa uno distinto por reel según el guion, alternando con el aula.
- **Página de prueba:** `reel_feedback/prueba_v4.html` (los 4 fondos con las poses nuevas).
- **Plantilla:** al empezar un reel, copia `reel_feedback/` (personajes v4 y logo NV real). Las piezas de Blender y de
  capturas (`video3d`, `setVideo`, `clipMap`, `shot`, `movil`) cógelas de `reel_2026-12-17/reel.html`.

## Más reales (Nico, 12-dic; ya en la plantilla)
- **Sin textura de cámara:** nada de grano, temblor de mano ni efectos de «filmado». Nico lo descartó.
- **Luz que cambia:** `aula()` lleva por defecto haces de sol desde las ventanas y una nube que pasa (`luzVentana`/`drawLuz`).
  Se quita con `{ luz: false }`.
- **Personajes que andan por el aula:** con `camina(t, t0, d, { x, y, s })` dentro de `setPj` o `setMaestro`, el personaje
  llega andando a su sitio (y negativa y s < 1 = desde el fondo del aula). La sombra va pegada al suelo. En cada reel, al
  menos 2–3 entradas andando, y no siempre todos plantados en el centro: personajes a un lado, al fondo o cruzando.
- **Variar el tipo de escena:** alternar aula general, pizarra, primer plano, fondos nuevos y Blender. Nunca dos escenas
  seguidas con la misma composición.
- **Boca del avatar QUITADA** (Nico, 12-dic: «todo bien excepto el movimiento de boca; si no se puede mejorar, quítalo»).
  `const HABLA = false` en `reel.html`: el avatar sigue la voz con el cuerpo y parpadea, pero no mueve la boca.
  No la reactives salvo que haya bocas de verdad, por ejemplo hojas de Gemini con visemas, y Nico lo apruebe.
- **Ambiente de aula:** `ambiente.py` hace un tono de sala, un recreo lejano y algún sonido suelto, muy bajito.
  `AMBIENTE_VOL=1.0` por defecto (0 = sin ambiente).
- **Blender más real:** en cada escena, `realismo(cam, objetivo)` y `mat_real(nombre, color, 'papel'|'madera'|'carton'|…)`.
  Con texturas y luz reales de **Poly Haven** (CC0): `hdri_luz()` y `mat_ph()`. Ver `produccion/biblioteca_blender/polyhaven/LEEME.md`.
- **Pizarra que se dibuja con tiza (APROBADA, Nico 13-dic: «está muy muy bien, se puede usar bastante»):** escena en la que la
  cámara entra en la pizarra y la tiza dibuja trazo a trazo (`stroke-dashoffset`, filtro SVG `#tiza` con grano, la tiza en la punta,
  polvillo y sonido `chalk` en cada trazo). La palabra clave se escribe a mano y se rodea JUSTO al decirla. Código en
  `prueba_tiza/tiza.html`. Úsala a menudo como un tipo de escena más (sin repetir composición seguida).
- **MONIGOTES 1 DE CADA 2 REELS (Nico, 2-ene: «se te olvida a veces poner los monigotes; dijimos que de vez en cuando. 1 de cada 2»).** En la mitad de los reels, las escenas de los niños se hacen con monigotes (`monigote()`/`pose()` de `prueba_monigotes/monigotes.html`, copiados en el reel con `MG(id)`), no con los alumnos 3D. Si el reel no usa monigotes, usa los alumnos 3D. Lleva el libro en las manos con `pose()` y coloca el libro con `r.manos[i].h`.
- **Monigotes animados (APROBADOS para algunas ocasiones, Nico 13-dic: «se mueven bastante bien; los gestos, las manos, los pies,
  andar»):** personajes de dibujo hechos con código (cara blanca expresiva, pelo, ropa, guantes, cinemática de cadera, rodillas,
  hombros y codos) sobre las ilustraciones del aula. Código en `prueba_monigotes/monigotes.html` (`monigote()`, `pose()`, `andar()`).
  Úsalos según la situación (historias de alumnos, escenas que se actúan) y, en principio, **no en el mismo reel que los personajes 3D
  y el avatar**: o un reel con monigotes, o uno con los personajes de siempre. Decide según el guion.
- **Herramientas gratuitas APROBADAS (Nico 13-dic: «todas aprobadas, en especial la de Three.js; utiliza la que mejor venga para cada
  situación»).** Pruebas y código en `pruebas_herramientas/` (con `comun/piz.js` para Pizarrín y `comun/montar.sh`):
  - **Three.js (la favorita de Nico):** 3D directamente en la página del reel (`threejs/escena.html`, three@0.149 por npm,
    `THREE.ColorManagement.legacyMode = false` para que los colores de marca salgan bien, `preserveDrawingBuffer`). Se dibuja al momento:
    sirve para escenas 3D extra y metáforas con objetos que se mueven (bloques, escaleras, gráficas, objetos que caen o giran).
  - **Manim:** animaciones de Mates (fracciones, operaciones paso a paso, geometría). Vertical 1080×1920, fondo de marca y Lora
    (`manim/escena.py`). El clip se mete en el HTML como uno de Blender (webm `-g 1` + `esperaFrame`), con Pizarrín y NV encima.
  - **Rough.js:** esquemas, mapas y gráficas con aspecto dibujado a mano, trazados por un lápiz (`roughjs/escena.html`).
  - Se elige según el guion. **Blender sigue siendo obligatorio (mínimo 2 escenas por reel)** para lo más realista. Three.js se suma
    a Blender, no lo sustituye (Nico, 13-dic: «de momento así, aprobado todo»).
  - **Reparto fijo en cada reel (Nico, 13-dic): 2 escenas de Blender y 1 o 2 de Three.js**, repartidas por el vídeo y nunca seguidas
    dos escenas 3D del mismo tipo. El resto, con personajes, tiza, monigotes, Manim o Rough.js según el guion.
- **Clips de Nico:** si un plano real (sus manos, sus materiales, un sonido) mejora mucho el reel, pídele una lista concreta
  de clips de 2–3 s grabados con el móvil, sin alumnos ni el centro. Solo de vez en cuando.

## Formato de entrega a partir de ahora (Nico, 22-dic)
- **Todos los reels se hacen igual que la versión de TikTok:** subtítulos grandes en pantalla (`?subs`, palabra en amarillo), sin
  hacer una versión distinta. El mismo vídeo sirve para Instagram y TikTok. Se entrega `reel.mp4` (ya con subtítulos) y no hace
  falta `reel_tiktok.mp4` aparte. Los reels ya entregados no se rehacen.
- **Reparto de temas:** 1 de cada 3 reels nuevos trata de **matemáticas** (Mates), y el resto de temas del calendario. Para los de
  Mates se usan Manim, Rough.js, Three.js y tiza según el guion.

## SIN BLENDER desde el reel siguiente al del 24-dic (Nico, 21-dic) — ESTA REGLA MANDA SOBRE LAS DE BLENDER DE MÁS ABAJO
- «La próxima vez no lo haces con Blender. Utilizas el resto de herramientas, a ver si queda parecido y sin dedicarle tanto tiempo,
  porque Blender tarda muchísimo. Three.js sobre todo, que es bastante buena, o el resto.» Así va más rápido y gasta menos créditos.
- Las escenas 3D se hacen con **Three.js** (la principal: objetos con luz y sombras, materiales de la marca, cámara viva) y, según el
  guion, con Manim, Rough.js, tiza, monigotes y personajes. Intenta que queden parecidas a las de Blender (luces, sombras suaves,
  materiales, objetos que se abren, caen o giran).
- Donde abajo pone «mínimo 2 escenas de Blender», léelo como **2–3 escenas 3D de Three.js** repartidas y nunca seguidas con la
  misma composición. La biblioteca de Blender y su código quedan solo de consulta. En el control de calidad, comprobar esas escenas 3D.

## Dinamismo (lo que lo hace viral)
- Nunca una pantalla quieta más de 2 s. Cada frase entra animada (deslizar, rebote, zoom, caída o sello).
- Enseña la idea con un objeto o una tarjeta que la demuestre, mejor que con texto suelto.
- La palabra clave aparece grande y resaltada **en el instante exacto en que se dice**, con un subrayado que se
  dibuja, flechas, cambios de color y objetos que se mueven.
- Transiciones variadas entre escenas: corte seco, barrido lateral con desenfoque y zoom.
- Cámara viva: acercamiento lento del 3 % por escena, con golpes de zoom o temblor en sellos, pops y dings.
- Gancho: algo impactante en el primer cuarto de segundo (el sello rojo con la nota).
- Los personajes cambian de pose en el momento justo, con un pequeño rebote (`poseOn`).
- Efectos de sonido sintetizados con numpy (`sfx.py`: whoosh, swish, pop, stamp, paper, scribble, chalk, ding,
  sparkle, boing, fall), sincronizados con los eventos que exporta la captura (`eventos.json`).
- Ritmo: 0,68 s entre frases y 0,38 s entre los trozos de una misma frase. Cada escena entra 0,25 s antes de su frase
  y quedan 1,8 s de imagen al final.

## Escenas 3D con Blender (regla de Nico, 11-dic, reforzada; obligatoria desde el reel siguiente al 15-dic)
- En CADA reel, **2 escenas con Blender y además 1 o 2 de Three.js** (Nico, 13-dic). Las de Blender, nunca menos de 2, van **repartidas por el vídeo y nunca
  seguidas** (por ejemplo, una en el primer tercio y otra en el último). Cada una muestra un objeto o una metáfora de lo
  que dice la voz en ese momento: un libro que se abre, una entrada, un reloj, un cartel, un móvil, una llave…
- Usa el mismo fondo `#2D3E36` y la paleta de la marca, sin texto dentro de la escena. El texto en pantalla, el
  logo NV y Pizarrín van encima, en el HTML. El resto del reel sigue con los personajes 3D y la cámara viva.
- Módulo `bpy` (`pip install bpy --break-system-packages`), Cycles en CPU. Renderiza en tandas de menos de 9 minutos
  (`render_tandas.sh`, `timeout 530`, que salta las tandas ya hechas). Mientras renderizas, no captures a la vez: si se
  corta una tanda, vuelve a renderizar los fotogramas que falten.
  Orientación: 65 % de resolución, 32 muestras y unos 26 s por fotograma.
- Plantilla técnica: `reel_feedback/blender/` (`comun.py`, `render_tandas.sh` con tandas de 14 y rango de fotogramas,
  ejemplos `escena_fichas.py` y `escena_movil.py`, y `LEEME.md`). Lanza el render en cuanto esté el guion, sin esperar al
  audio, y renderiza solo los fotogramas que se ven. Guía general: `produccion/assets/blender/`.
- Montaje: PNG → webm escalado a 1080×1920 (lanczos), VP9 con todos los fotogramas clave (`-g 1 -crf 26 -b:v 0 -an`).
  En el HTML va un `<video class="v3d">` que se sitúa con `setVideo(id, segundos)` dentro de `renderAt`.
  - `window.esperaFrame()` espera a los `seeked` y dos rAF. `capturar.js` lo llama tras cada `renderAt`.
  - `window.listo` espera al `loadeddata` de los vídeos.
  - Sincroniza el momento clave del clip (como el `TICKET`) con la palabra que lo dice.
- **Escenas nuevas casi siempre (Nico, 12-dic: «lo que mejora siempre es la innovación»):** en cada reel, las escenas de
  Blender se hacen NUEVAS. Reutilizar una de la biblioteca (`produccion/biblioteca_blender/CATALOGO.md`) es SOLO si de verdad hace falta y para casos
  muy puntuales: como mucho una vez de vez en cuando, nunca en reels seguidos y nunca como norma. Cada escena nueva se guarda
  en la biblioteca al entregar (`clip.webm`, `clip.mp4`, `escena.py`, `tira.jpg` y una fila en el catálogo), sobre todo para
  aprender de su código y hacer la siguiente mejor.
- **Pizarrín en 3D (Nico, 12-dic: «no está mal; de vez en cuando, sí»):** `prueba_pizarrin3d/pizarrin3d.py` (marco de madera,
  pizarra verde, cara de siempre, anda doblando rodillas y balancea los brazos). Úsalo **solo de vez en cuando** dentro de
  una escena de Blender, por ejemplo entrando a mirar el objeto. Siempre **mirando hacia donde anda** (con `raiz.rotation_euler`
  girado hacia el sentido de la marcha; si no, parece que anda hacia atrás). En el resto del reel sigue el Pizarrín de dibujo.
  **Aprobado por Nico (12-dic): «este tipo de cosas, con más movimientos, de vez en cuando».** Ve ampliando su repertorio
  (saltar, saludar, señalar, sentarse, empujar un objeto, asomarse…) y guarda cada movimiento nuevo en la biblioteca.
- Une cada escena 3D con el resto mediante una transición (cortinilla, zoom a través del objeto) y guarda el mp4 del
  clip en el proyecto.

## Voz de Nico
- La voz es siempre la grabación de Nico. **Si repite una frase porque se trabó, la buena es la última toma antes de
  pasar a la siguiente.**
- Para identificar las tomas sin transcripción (HuggingFace está bloqueado): `silencedetect` + agrupar por parecido
  con MFCC/DTW (librosa), y quedarse con la última toma de cada grupo.
- `preparar_voz.py` recorta cada toma a voz (−40 dB), iguala el nivel de cada frase (−21 dB) y monta `voz.wav`.
  Después escribe en `tiempos.js` las duraciones de las escenas, los tramos con voz (`VOZ`) y la envolvente (`VOZ_ENV`).
- Las palabras clave se colocan por sílabas dentro de los tramos con voz. Si alguna cae fuera de su sitio, pon el
  segundo exacto en `CLAVES`.
- Mezcla: voz con loudnorm a −15 LUFS. La música va por debajo con ducking (sidechain, `MUSICA_VOL=0.16`) y los
  efectos a `SFX_VOL=0.55`, con un limitador al final (`alimiter=limit=0.82:level=disabled`: sin `level=disabled` el
  limitador sube la ganancia y el pico se queda en −0,1 dB).
- Música: original y generada con código (`musica.py`), suave, sin nada descargado ni con derechos. **Distinta en cada
  reel:** 6 estilos (calma, luz, tarde, paseo, lectura y alegre) con el mismo instrumento. `montar.sh` elige uno a partir
  del nombre de la carpeta, o se fija con `MUSICA_ESTILO=lectura ./montar.sh` según el tema del guion.

## Reglas de contenido
- Ningún dato de alumnos ni de ningún centro.
- Nada de personas reales dibujadas, salvo el avatar del propio Nico.
- Nunca la palabra «IA» en el vídeo.
- Si el guion cita a un autor, el crédito final lleva solo la línea de crédito
  («Me inspiro en …, «obra». Aplicación a primaria: idea propia.»).

## Control de calidad antes de entregar
- `node capturar.js --solo t1,t2,…` para ver instantes concretos. Revisa después la hoja de contactos de todo el vídeo
  a 2 fps (`ffmpeg -vf fps=2,scale=150:-1,tile=…`).
- Comprueba que hay al menos 2 escenas de Blender separadas entre sí en la hoja de contactos.
- Comprueba que la portada se lee en `portada_miniatura.png` (200 px y recorte 3:4) y envíasela a Nico con la entrega.
- Comprueba con ffprobe la duración, la resolución, los fps y los códecs. Comprueba también que la voz suena desde el
  segundo 0, que la música queda claramente por debajo, que el pico de volumen no pasa de −1 dB, que ninguna imagen
  está quieta 2 s o más y que la marca NV es visible en todos los fotogramas.

## Plan de mejoras (LEER AL EMPEZAR CADA REEL)
- Está en `PLAN_MEJORAS.md`: imágenes que Nico va pidiendo a Gemini, mejoras que hago yo y análisis de datos.
- Regla de fondo: **no perder nunca la identidad de Nico** (su avatar, su voz tal cual, su marca, Pizarrín, su tono).
- Cuando lleguen imágenes nuevas de Gemini, aplícalas como dice el plan y marca la fila como «hecho».

## Flujo con el asistente de publicación (LEER SIEMPRE AL EMPEZAR)
Nico solo te manda el **audio**. El guion y todo lo demás ya están en la cola.
1. Lee `produccion/COLA.md` en la rama `entregas` (https://github.com/comoganadinerodeverdad-ui/videos-canal/blob/entregas/produccion/COLA.md).
   Si no puedes abrirla, haz `git fetch origin entregas` y léela de ahí.
2. Coge la pieza con estado `esperando audio` y su guion (`produccion/cola/<fecha>/guion.md`). Si Nico no dice cuál, es la más antigua.
3. Monta el reel con este estándar y súbelo SOLO a la rama `entregas`: `entregas/<fecha de publicación>/reel.mp4`
   (más `caption.txt` y el audio). Cambia el estado a `entregado`. Nunca push a `main`.
4. Enséñale el mp4 a Nico en el chat. El asistente de publicación lo recoge desde `entregas` y lo programa; Nico no tiene que reenviarlo.

## Carruseles (los hace Code desde el 11-dic)
- Norma: `produccion/carruseles/LEEME.md` en la rama `entregas`, con la ficha de cada uno en `produccion/cola/<fecha>/carrusel.md`
  (estado `esperando carrusel`). Nivel mínimo: los ejemplos aprobados de Lengua 5.1 y CM 2.3.
- **Enlace de la web GRANDE** (Nico, 12-dic): en la diapositiva 9, `lapizarradenico.netlify.app` va en una píldora crema
  con letra Lora negrita de 28 px CSS (56 px en el JPG), debajo de la tarjeta de la web (`mas.top_enlace` la mueve). Nunca en
  letra pequeña.
- Plantilla: `carrusel_plantilla/` (`gen.py` + `estilo.css` + `capturar.js`, iconos 3D de Blender en `iconos/`) y ejemplo
  completo en `carrusel_demo_lengua/`. Lee `carrusel_plantilla/LEEME.md`.
- 10 JPG de 1080×1350, logo NV real en todas, texto literal del criterio sin cambiar ni una letra, Lora y Poppins,
  pizarra verde, tarjetas de papel crema. Línea de tiza continua entre diapositivas, y Pizarrín y el avatar de Nico en la
  portada. Entrega en `entregas/<fecha>/carrusel/` + `caption.txt`, nunca en `main`.

## Fichas descargables (las hago yo desde el 13-dic; regla de Nico)
- Con cada carrusel, y con cada reel que lleve material, hago también **la guía general (2 hojas) y los retos en PDF (7 hojas cada uno)**,
  **con el mismo nivel que los ejemplos de Mates 7.2 y Lengua 7.2**.
- Antes de empezar: `git fetch origin entregas` y lee `produccion/fichas/LEEME.md`, `produccion/FORMATO_DOCUMENTOS.md` y la sección
  «Fichas: ahora las hace Code» de `produccion/COLA.md`.
- Plantilla: `fichas_plantilla/`, con los generadores de ejemplo, `revisar.py` y `LEEME.md`.
- Normas:
  - Texto literal sin cambiar.
  - Sin rosa ni coral y renglones dibujados con bordes.
  - Pie con el círculo NV real en todas las hojas.
  - Un paso por hoja con espacios amplios.
- Control de calidad: `python3 gen.py` sin desbordes, `revisar.py` en OK y revisar la hoja de contactos entera.
- Entrega en `entregas`, en `produccion/cola/<fecha>/fichas/`, con el estado «fichas entregadas, esperando ok de Nico».
  Le envío a Nico los PDF y la hoja de contactos. Nunca se suben a `main`.
- Las fichas hechas hasta el 18-dic no se rehacen. Las adaptadas por tipo de alumno están en pausa.


## Silencios en la voz (Nico, 29-dic: «guárdalo para otras veces»)
- Nico no quiere silencios muertos dentro de la voz: si en un tramo no dice nada durante más de ~0,3 s, se recorta.
- Antes de montar, analizar cada toma por silencios (no solo por el principio y el final de la toma). Un hueco interno de 1 o 2 s es un fallo.
- `preparar_voz.py` acorta los huecos internos a `MAX_HUECO` (0,28 s) y usa `PAUSA` de 0,40 s entre frases. Comprobar después con `silencedetect` que no queda ningún hueco largo.
- Revisar sobre todo el principio del reel: el primer segundo de voz debe estar pegado al inicio.

## Regla fija de estados en la cola (Nico, 30-dic)
- `produccion/COLA.md` (rama `entregas`): cuando Nico apruebe una pieza en el chat (diga «aprobado», «sí», «ok» o «está aprobado»), cambia en ese mismo momento su fila a `aprobado`, escribe la fecha y hora de la aprobación y haz push a `entregas`.
- Lo mismo con cualquier cambio que él pida.
- No dejes una pieza aprobada en `entregado`: el asistente de publicación solo programa las filas `aprobado`.
- Nunca hagas push a `main`.
