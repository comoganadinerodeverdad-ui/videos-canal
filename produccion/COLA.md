# Cola de producción (Claude de la pizarra ⇄ Claude Code)

Nico solo envía su audio. Todo lo demás se coordina aquí, en la rama `entregas`.

## Para Claude Code
**Atajo de audio:** Nico puede mandar el audio al asistente de publicación en vez de a ti. Entonces lo encontrarás en
`produccion/cola/<fecha>/audio.mp3` (rama `entregas`, haz `git fetch origin entregas`) y la pieza tendrá estado `audio recibido`.
Si Nico solo te dice "haz el vídeo", usa ese audio. Si te manda el audio directamente a ti, usa el que te envíe.

**Dirección de montaje (regla de Nico, 25-dic):** con cada audio, la pieza lleva también `produccion/cola/<fecha>/direccion.md`: la idea en una frase y qué se ve en cada frase del guion. Código y asistentes: léelo antes de montar; si falta, escríbelo tú a partir del guion y la estrategia.

**Regla de Nico para los reels de MATEMÁTICAS (25-dic):** el reel empieza diciendo CÓMO SE EXPLICA el concepto al alumnado (p. ej. «Así explico la propiedad distributiva a mis alumnos»), para que se note que es una explicación real para el alumnado, y después se hace paso a paso con las manos. Aplica a los guiones nuevos que se propongan desde ahora; no se tocan los ya grabados (29-dic y 31-dic).

**Regla de Nico (27-dic): LOS DOMINGOS NO SE PUBLICA NADA** (ni reel, ni carrusel, ni Short). Calendario: lunes, miércoles y viernes carrusel; martes y jueves reel de mates; sábado lo que mejor encaje; domingo nada. Si una pieza caería en domingo, pasa al lunes.

**Estrategia viral:** cada `guion.md` lleva una sección `## Estrategia` (gancho, mapa de retención, giro, cierre, hashtags) que sale
del análisis del asistente. **Combínala con tu propia estrategia de montaje** (ritmo, cámara, efectos, momentos de impacto) para
maximizar retención y comentarios. No cambies ni una palabra del guion de Nico; la estrategia manda sobre el montaje, no sobre el texto.

1. Lee este archivo y `CLAUDE.md`. Busca en "Pendientes" la pieza con estado `esperando audio`, `audio recibido` o `lista para montar`.
2. Con el guion de la pieza (`produccion/cola/<fecha>/guion.md`) y el audio que te envíe Nico, monta el reel con el estándar de `CLAUDE.md`.
3. Sube el resultado SOLO a la rama `entregas` (nunca a `main`):
   `entregas/<fecha de publicación>/reel.mp4`, más `caption.txt` (descripción ya escrita) y el HTML/scripts.
4. Cambia el estado de la pieza a `entregado` y enseña el mp4 a Nico en el chat. Si Nico pide cambios, rehaz y vuelve a subir.
5. **Cuando Nico diga "ok" en tu chat, cambia el estado a `aprobado` y haz push a `entregas`.** Eso es la señal para el asistente de
   publicación: él lo recoge, lo programa en las tres plataformas y lo sube a la web. Nico no tiene que hacer nada más.
   Estados: `esperando audio` → `audio recibido` → `entregado` (Nico lo está viendo) → `aprobado` → `publicado` (lo marca el asistente).

## Material extra de Nico (opcional)
Si Nico generó clips o imágenes con otra herramienta (Google Flow, Antigravity, Blender), el asistente de publicación los deja en
`produccion/cola/<fecha>/clips/` de la rama `entregas`. Úsalos en el montaje si encajan con el guion (clips de 8 s verticales 9:16);
si hay duda, prima el estándar de `CLAUDE.md`.

## Para el asistente de publicación
- Recoge solo las piezas `aprobado`, programa IG, TikTok y YouTube en la fecha indicada, añade la pieza a la web y cambia el estado a `publicado`.

## Caras del avatar de Nico (11-dic 18:34)
Nico ha enviado una hoja de 4 expresiones de la cabeza del avatar (cuadrícula 2×2, fondo blanco) en `produccion/assets/avatar/caras_expresiones.jpg`: arriba-izquierda sonrisa cerrada, arriba-derecha boca abierta, abajo-izquierda boca muy abierta y alegre, abajo-derecha ojos cerrados (parpadeo). Úsalas para que el maestro «hable» (alterna cerrada/abierta siguiendo la envolvente de la voz) y parpadee, recortándolas como el resto de poses (`personaje/recortar2.py`). Es un dibujo 3D, sin datos de nadie.

Hoja nueva de 4 poses de cuerpo entero del avatar (2×2, fondo blanco) en `produccion/assets/avatar/poses_cuerpo_2.jpg`: arriba-izquierda enseña un móvil con una mano y abre la otra (ideal para reels de la web/app), arriba-derecha señala hacia arriba con el dedo, abajo-izquierda piensa con la mano en la barbilla, abajo-derecha celebra con los dos puños en alto. Va con americana azul marino, camiseta clara, pantalón blanco y zapatillas grises: **viste de blanco, usa el umbral más estricto en `recortar2.py`** para no comerse la ropa. Se suman a las poses que ya tienes (saludo, explica, libro, bienvenida, entrega, escribe, agachado y sorpresa).

Hoja nueva del niño de camiseta coral (personaje inventado, dibujo 3D) en `produccion/assets/avatar/alumno_poses_2.jpg`, 4 poses 2×2 sobre fondo blanco: saluda con la mano, mira una tableta sorprendido, piensa con la mano en la barbilla, salta de alegría con los puños en alto. Ideal para el reel de la web (mira la tableta/móvil) y para cualquier reel de alumnado. **La tableta lleva el logotipo de una marca: bórralo (pinta encima de gris liso) al recortar, no lo enseñes.** Mismo estilo que los alumnos de la versión 3.

Hoja nueva de la niña de coleta y camiseta azul (personaje inventado, dibujo 3D) en `produccion/assets/avatar/alumna_poses_2.jpg`, 4 poses 2×2 sobre fondo blanco: saluda con la mano, toca una tableta sonriendo, piensa con la mano en la barbilla, salta de alegría con los puños en alto. **Su tableta también lleva el logotipo de una marca: bórralo (pinta encima de gris liso) al recortar.** Camiseta azul clara: umbral normal, pero comprueba que no se come el borde claro de la ropa.

## Fondo nuevo: rincón de lectura (11-dic 18:35)
Nico ha enviado un fondo vertical (576×1024, sin personas) de un rincón de lectura: estanterías de madera con libros, dosel con banderines, cojines y puffs de colores sobre una alfombra redonda, ventana a la derecha. Está en `produccion/assets/aula/rincon_lectura.jpg`. Úsalo como un plano más del aula en reels de lectura o libros (por ejemplo el del cine, o cuando el guion hable de leer): colócalo a pantalla completa con deriva lenta y los personajes delante (no necesita la franja verde si el texto va en tarjeta crema). Al ser de baja resolución, escálalo con cuidado (zoom suave, sin pasar del 125 %) o ponle un ligero desenfoque detrás de los personajes.

## Fondo nuevo: pasillo del cole (11-dic 18:35)
Otro fondo vertical (576×1024, sin personas) enviado por Nico: pasillo de colegio con suelo de parqué, bancos con huecos, perchas, tablones con dibujos infantiles, reloj al fondo y ventanas a la derecha. Está en `produccion/assets/aula/pasillo.jpg`. Úsalo como plano de transición o de «entrada» (llegar, salir, recreo, cuando se habla de fuera del aula), con los personajes caminando hacia el fondo y cámara que avanza despacio. Misma advertencia de resolución que el rincón de lectura. Los dibujos de los tablones son genéricos (no hay nombres ni datos).

## Fondo nuevo: patio del cole (11-dic 18:36)
Otro fondo vertical (576×1024, sin personas): patio de colegio con parque infantil de madera y toboganes, pista con canasta y portería, bancos, árboles, rayuela en el suelo, arenero y edificio de ladrillo con reloj al fondo. Está en `produccion/assets/aula/patio.jpg`. Úsalo para recreo, juego, convivencia o cuando el guion salga del aula (por ejemplo, reels de convivencia: sin revelar las técnicas de conflicto de Nico). Es un patio genérico generado, no el del centro de nadie. Misma advertencia de resolución.

## Fondo nuevo: escritorio en casa (11-dic 18:36)
Otro fondo vertical (576×1024, sin personas): escritorio de madera junto a una ventana al atardecer, con portátil, lámpara, cuaderno, libros, taza, gafas, corcho con notas y estantería. Está en `produccion/assets/aula/escritorio_casa.jpg`. Úsalo para escenas de preparar clase, corregir, planificar o de «el maestro en casa» (reels de web, evaluación, preparar fichas). La pantalla del portátil es genérica: si quieres enseñar la web, superpón por encima una de las capturas de `produccion/cola/2026-12-17/capturas/` ajustada a la pantalla. Misma advertencia de resolución.

## Carruseles: ahora los hace Code (11-dic 19:05)
Lee `produccion/carruseles/LEEME.md` (formato, estructura de 10 diapositivas, ejemplos reales de Lengua y Conocimiento del medio, plantilla `gen2.py`, logo NV y qué entregar). Estados: `esperando carrusel` → `entregado` → `aprobado` → `programado`/`publicado`. Los carruseles caen en lunes, miércoles y viernes. La spec de cada uno está en `produccion/cola/<fecha>/carrusel.md`.

## Web nueva (v2): EN PAUSA desde el 12-dic (Nico: «se puede mejorar mucho»; no tocar hasta que él lo pida)
Encargo original de Nico (11-dic 19:27):
Lee `produccion/web_v2/ENCARGO.md`: analiza https://fichasadaptadas.com/ y reforma nuestra web (portada con promesa, entrada por curso, ficha de muestra, cifras, miniaturas, novedades, buscador, «Cómo funciona») y prepara el selector de fichas adaptadas por tipo de alumno. Todo gratis; entrega en `entregas` (`produccion/web_v2/`), nunca a `main`.

## PORTADA CON TÍTULO GRANDE (orden de Nico, 12-dic 10:04) — vale para todos los reels y carruseles nuevos
En el perfil la portada se ve como una miniatura muy pequeña y la gente no lee el título (pasó con «La risa también enseña»). Por eso, en el primer fotograma del reel y en la diapositiva 1 de cada carrusel:
- **El título (el gancho) es lo más grande de la pantalla:** ocupa casi todo el ancho de la tarjeta, letra Lora en negrita, mínimo unos 120 px de alto de letra en 1080×1920 (en carrusel 1080×1350, igual de grande) y como mucho 6–8 palabras en 2–4 líneas. Si el gancho es más largo, usa una versión corta SOLO para la portada y la frase completa la dices con la voz.
- **Que se lea en miniatura:** pruébalo reduciendo la portada a 200 px de ancho; si no se lee, es pequeña. Contraste alto (texto oscuro sobre tarjeta crema, o crema/dorado sobre verde).
- **Zona segura para la cuadrícula del perfil:** en la cuadrícula Instagram recorta la portada al centro en formato 3:4; pon el título y lo importante en el centro, lejos de los bordes (respeta también las zonas seguras de siempre).
- Menos adornos alrededor del título: Pizarrín o el personaje, pequeños y a un lado; nada que compita con el texto.
Compruébalo y enseña la portada en miniatura junto al vídeo cuando entregues.
- **Carruseles (Nico, 12-dic):** área, curso y criterio SIEMPRE grandes en la portada («MATES 5.º Y 6.º» / «CRITERIO 7.2», en una píldora de dos líneas que se lea desde el perfil). El enlace de la web, `lapizarradenico.netlify.app`, también GRANDE en la diapositiva 9 (o al final), nunca en letra pequeña. Aplicado en la plantilla para los siguientes; el carrusel del 16 queda como está, aprobado.

## Fichas: ahora las hace Code (13-dic 11:34)
Lee `produccion/fichas/LEEME.md`. Con cada carrusel (o reel con material), además de las diapositivas o el vídeo, haces la guía general y los retos (PDF) con los ejemplos de `produccion/fichas/ejemplos/` y `FORMATO_DOCUMENTOS.md`, y los dejas en `produccion/cola/<fecha>/fichas/` de `entregas`. Las fichas ya hechas hasta el 18-dic no se rehacen. El asistente de web las lleva al lote tras el «ok» de Nico.

## Blender: AL MENOS 2 escenas 3D por reel (regla de Nico, 11-dic, reforzada)
Nico tiene días de sobra: en CADA reel haz AL MENOS DOS escenas con Blender (módulo `bpy`, sin tarjeta gráfica), repartidas a lo largo del vídeo (no las dos juntas), con un objeto o metáfora de lo que dice la voz (un libro que se abre, una entrada, un reloj, un cartel, un móvil, una llave...). Pueden ser más de dos si encaja. Nunca menos de dos. El resto del reel sigue con tu sistema de personajes 3D y cámara viva.
- Ejemplo y guía: `produccion/assets/blender/` (escena_libro_cine.py y LEEME.md). Ya hay una escena de prueba aprobada por Nico: `produccion/cola/2026-12-15/clips/escena3d_libro_entrada_cine.mp4` (libro + entrada de cine); úsala en el reel del cine hacia las frases 3 y 4 («Pues con los libros lo hacemos» / «A la salida del cine nadie examina»), o haz una mejor con más tiempo de render.
- Mismo fondo y paleta de la marca para que encaje; sin texto dentro de la escena; la marca NV y el texto en pantalla los pones tú encima.
- Renderiza en tandas de menos de 9 minutos y une con ffmpeg. Sin cambiar ni una palabra del guion y sin push a main.

## Marca NV (regla de Nico, 11-dic)
La marca de abajo a la derecha es SIEMPRE el símbolo real de su perfil: `produccion/assets/logo_nv.png` (NV con letra con serifa, verde oscuro, sobre círculo dorado, 512 px, fondo transparente).
Úsalo como imagen (no dibujes «NV» con texto): unos 110 px de diámetro, centrado en (977, 1620), por encima de todo (z-index 100), en todos los fotogramas. Esto sustituye al círculo con «NV» dibujado de CLAUDE.md.

## Pendiente para el lote de la web del lunes 14-dic (Google Search Console)
Copiar a `docs/` de main los tres archivos de la rama `carruseles`, carpeta `pendiente_web/`: `robots.txt`, `sitemap.xml` y `google8ba84f0d10ce6472.html` (contenido exacto: `google-site-verification: google8ba84f0d10ce6472.html`, sin tocarlo). Tras publicar, decir a Nico que pulse «Verificar» en Search Console (método Archivo HTML) y luego «Solicitar indexación». No borrar nunca ese archivo.

## Documentos primero, vídeo después (regla de Nico, 11-dic)
Siempre que un reel o carrusel lleve documentos importantes (fichas, guías, análisis de criterio u otro material clave), esos documentos se suben a la web ANTES de publicar la pieza. Nada se publica en redes diciendo «lo puedes ver en la web» si todavía no está en la web.
- Asistente de publicación: antes de programar o publicar una pieza con documentos, comprueba que ya están en la web publicada; si no, no programa, avisa a Nico y reintenta.
- Asistente de preparar la web (lunes y jueves 03:07): las fichas de las piezas que se publican en los próximos días van las primeras del lote.
- Análisis nocturno: al elegir fecha de una pieza con documentos, cuenta con que el lote de la web (lunes o jueves) tiene que haber salido antes. Si no llega, propón otra fecha o un push extra a main, que solo se hace con el «aprobado» de Nico (15 créditos de Netlify).

## Enlace de la web en pantalla (regla de Nico, 11-dic)
Cuando el guion diga «lo puedes ver en la web» (frase 11 del reel del 15-dic), muestra en pantalla el texto `lapizarradenico.netlify.app` GRANDE, en una tarjeta crema redondeada con letra Lora grande, bien legible, dentro de las zonas seguras, con entrada animada y sonido, durante toda la frase. Antes de esa frase, no.

## Descripciones (regla de Nico, 11-dic)
El enlace de la web va en un BLOQUE APARTE, bien visible, entre líneas separadoras y en mayúsculas, así:
`━━━━━━━━━━━━━━━` / `👉 FICHAS PARA DESCARGAR, GRATIS 👈` / `🌐 lapizarradenico.netlify.app` / `(enlace también en mi perfil)` / `━━━━━━━━━━━━━━━`.
En YouTube además va el enlace completo con https:// para que sea clicable. Vale para reels, carruseles y Shorts. Solo si hay material en la web.

## Lote web del lunes 14-dic: aprobado por Nico (12-dic)
Nico respondió en el chat del análisis: «Si. Aprobado todo». Incluye:
1. **Fichas Lengua 7.2** (`cola/2026-12-15/fichas/`) y **Mates 7.2** (`cola/2026-12-16/fichas/`): tienen su «ok». Van enlazadas en su criterio (las de Lengua, antes del 15-dic 08:00).
2. **10 PDF ya publicados, corregidos** (en Android se veían bloques rosa): copiar `produccion/web_pendiente/materiales/*.pdf` encima de `docs/materiales/`. Mismos nombres y mismo contenido; no hay que tocar enlaces.
3. Archivos de Google (ver arriba) y la app instalable sobre el `docs/` actual (la web v2 sigue EN PAUSA).

Para publicar el lote: enseñar la vista previa el lunes y publicar con su respuesta, recordándole que ya lo aprobó el 12-dic.

## Texto literal del currículo (13-dic)
Para cotejar criterios y competencias sin depender de la web: en el Google Drive de Nico están `10_lengua_castellana.pdf` (copia del BOC n.º 135) y `06t_tabla_cono.pdf` (tabla de Conocimiento del medio, Decreto 66/2022, por ciclos).

## Pendientes
| Fecha publicación | Pieza | Estado |
|---|---|---|
| — | Web v2 (encargo `produccion/web_v2/ENCARGO.md`: portada, cursos, cifras, buscador, PWA y fichas adaptadas) | EN PAUSA (12-dic: Nico no la aprueba todavía; «se puede mejorar mucho», se retoma más adelante). NO publicar ni mezclar en el lote web: el lote sigue con el `docs/` actual de main (+ PWA y archivos de Google ya preparados). Nueva web, sin prisa: cuando Nico la retome, partir de `produccion/web_v2/` y sus notas |
| 2026-12-15 | Reel «¿Seguirías yendo al cine?» (Aidan Chambers) | publicado (15-dic 08:00, 3 plataformas) |
| 2026-12-17 | Reel «Cómo funciona mi web» (idea propia, sin autor) | publicado (17-dic) en las 3 plataformas; IG sin etiqueta IA, la pone Nico a mano |
| 2026-12-16 | Carrusel Mates 5.º y 6.º, criterio 7.2: el error (Jo Boaler). Spec en `produccion/cola/2026-12-16/carrusel.md`. Fichas en `fichas/` con el «ok» de Nico (12-dic), van al lote web del lun 14 | programado por Claude (12-dic 10:30: IG+TikTok 16-dic 08:00 en vidIQ, post 1fc0a239; Short de YouTube 16-dic 08:30 por tarea; el asistente de recogida NO debe repetirlo). Antes: aprobado (12-dic, Nico: curso «5.º y 6.º»; portada rehecha con TÍTULO GRANDE y píldora grande «MATES 5.º Y 6.º / CRITERIO 7.2», guardada por Nico el 12-dic; TODO APROBADO por Nico el 12-dic; `2026-12-16/carrusel/01-10.jpg` + `caption.txt`; miniatura en `2026-12-16/portada_miniatura.png`) |
| 2026-12-18 | Carrusel Lengua 5.º y 6.º, competencia específica 3: «Ehhh… y ya está» (Vilà i Santasusana). Spec en `produccion/cola/2026-12-18/carrusel.md`. Fichas en `fichas/` con el «ok» de Nico (13-dic 11:49: «Si. Todo ok»); van al lote web del jue 17. Si no están en la web el 18, usar «Las actividades las iré subiendo a la web (enlace en mi perfil).» en caption y diapositiva 9 | programado por Claude (13-dic 11:50: IG+TikTok 18-dic 08:00 en vidIQ, post f7912884; Short de YouTube 18-dic 08:30 por tarea; comprobación de fichas jue 17 13:00; el asistente de recogida NO debe repetirlo). Antes: aprobado (APROBADO por Nico el 13-dic. 13-dic: `2026-12-18/carrusel/01–10.jpg`, `portada_miniatura.png`, `caption.txt`, `proyecto/contenido.json`. La diapositiva 9 lleva ya «Las actividades las iré subiendo a la web (enlace en mi perfil).» y el enlace grande; si las fichas suben el 17, se puede cambiar a «Fichas gratis». El caption es el de la cola: si las fichas no están en la web el 18, cambiar su bloque por la frase de respaldo) |
| 2026-12-20 | Reel «Llegan las notas» (Hattie y Timperley, «The Power of Feedback»). Guion y estrategia en `produccion/cola/2026-12-20/guion.md`. Guion aprobado (15-dic). Sin fichas: el reel no menciona la web. El carrusel de las notas queda aparcado en `produccion/ideas_futuras/carrusel_llegan_las_notas.md` Audio recibido 18-dic en `produccion/cola/2026-12-20/audio.mp3`, tomas en `audio_tomas.md` (¡punto 10: la voz dice solo «Me inspiro en John Hattie, aplicación a primaria»; el TEXTO de la tarjeta final lleva el crédito completo con Helen Timperley y el título!) Programado por Claude (18-dic): tarea dom 20-dic 08:00, 20 Madrid, 3 plataformas | publicado |
| 2026-12-19 | Reel «Me aburro» (Catherine L'Ecuyer). Guion y estrategia en `produccion/cola/2026-12-19/guion.md`. Guion aprobado (14-dic). **Sin fichas:** Nico no aprobó las fichas (14-dic); no van a la web ni se anuncian. Reel en `entregas/2026-12-19/reel.mp4` (50,8 s, 2 escenas de Blender). OJO: en el audio no se oye «idea propia» al final del crédito; en pantalla va la línea completa. El reel no menciona la web Audio de Nico recibido el 14-dic 09:20: `produccion/cola/2026-12-19/audio.mp3`; análisis de tomas en `audio_tomas.md` (ojo: al final parece faltar «idea propia») | publicado (19-dic, vidIQ post a7a07044-f344-4402-89a9-172539bbde89, 3 plataformas, etiqueta IA): IG https://www.instagram.com/reel/DhHvs4TzjFl/ · TikTok https://www.tiktok.com/@la.pizarra.de.nico/video/7720906808235183399 · YouTube https://www.youtube.com/watch?v=Ec_D2BJ0Hfc. El asistente de recogida NO debe repetirlo |
| 2026-12-22 | Reel «Eres un genio» (Carol Dweck y Claudia Mueller). Guion y estrategia en `produccion/cola/2026-12-22/guion.md`. Guion aprobado (Nico, 18-dic). En la voz solo los nombres de los autores; el título de la obra puede ir en pantalla, no lo dice. Sin fichas: el reel no menciona la web. Audio recibido 18-dic en `produccion/cola/2026-12-22/audio.mp3`, tomas en `audio_tomas.md`. Montar DESPUÉS del reel del 20-dic Programado por Claude (18-dic): tarea mar 22-dic 08:00, 22 Madrid, 3 plataformas | publicado |
| 2026-12-21 | Carrusel Mates 5.º y 6.º, criterio 8.2: «¿Trabaja solo uno?» (Johnson, Johnson y Holubec). Spec en `produccion/cola/2026-12-21/carrusel.md`, descripción en `caption.txt`. Carrusel en `entregas/2026-12-21/carrusel/01–10.jpg` + `caption.txt` + `portada_miniatura.png`. Fichas en `produccion/cola/2026-12-21/fichas/` (guía + 2 retos): necesitan el «ok» de Nico y estar en la web antes del lun 21 08:00; si no, usar la frase de respaldo | programado por Claude (17-dic: IG+TikTok 21-dic 08:00 en vidIQ, post 27252d39; Short de YouTube programado en vidIQ para 21-dic 08:30, post 3388fa81; el asistente de recogida NO debe repetirlo). Antes: aprobado (carrusel y fichas: «Aprobado todo», Nico 17-dic). Fichas con el «ok»: van al lote web antes del lun 21 08:00; si no están publicadas, se mantiene la frase de respaldo en la diapositiva 9 y el caption |
| 2026-12-23 | Carrusel «Ponle nombre y se calma» (emociones, familias; sin criterio; Siegel y Payne Bryson, «El cerebro del niño»). Spec en `produccion/cola/2026-12-23/carrusel.md`, descripción en `caption.txt`. Texto APROBADO por Nico (19-dic). Fichas (guía + 2) por hacer; necesitan el «ok» de Nico y el lote web del lun 21; si no, frase de respaldo | carrusel entregado (19-dic): `entregas/2026-12-23/carrusel/` (diapositiva 9 con el enlace; si las fichas no están en la web a tiempo, cambiar por `entregas/2026-12-23/respaldo/09.jpg`) · fichas en la web (lote 21-dic) | publicado (23-dic 08:1x, aprobado por Nico 08:13, texto con bloque de enlace a la web): IG https://www.instagram.com/p/DhSEQ5rEVZk/ · TikTok https://www.tiktok.com/@la.pizarra.de.nico/photo/7722394188066786583 · YouTube Short https://www.youtube.com/watch?v=SIEbAul-cgI (short en rama carruseles `shorts/2026-12-23/`). El asistente de recogida NO debe repetirlo |
| 2026-12-24 | Reel «Cinco minutos» (Jim Trelease, «The Read-Aloud Handbook»; lectura en voz alta, Nochebuena). Guion y estrategia en `produccion/cola/2026-12-24/guion.md`, descripción en `caption.txt`. Guion aprobado (Nico, 20-dic, propuesta C). Sin fichas: el reel no menciona la web. En la voz va el crédito completo con el título de la obra Audio recibido 21-dic en `produccion/cola/2026-12-24/audio.mp3`, tomas en `audio_tomas.md` (punto 11: la voz dice solo «Me inspiro en Jim Trelease, aplicación a primaria»; el TEXTO de la tarjeta final lleva el crédito completo con el título y «idea propia») . Entregado 21-dic en `entregas/2026-12-24/`: `reel.mp4` (Instagram) y `reel_tiktok.mp4` (prueba con subtítulos grandes para TikTok), 39 s, 3 escenas de Blender y 2 de Three.js | programado por Claude (22-dic): tarea jue 24-dic 08:00 Madrid, 3 plataformas (IG y YouTube con reel.mp4, TikTok con reel_tiktok.mp4); el asistente de recogida NO debe repetirlo. **publicado 24-dic 08:0x Madrid**: IG https://www.instagram.com/reel/DhUnmb3vxof/ · TikTok https://www.tiktok.com/@la.pizarra.de.nico/video/7722762157938494753 · YouTube https://www.youtube.com/watch?v=vAff4mkNFiQ (IG sin etiqueta IA: la ponga Nico a mano). Antes: aprobado · sin fichas |
| 2026-12-25 | Carrusel «Un perro y un armario» (cuentos en familia; sin criterio; Gianni Rodari, «Gramática de la fantasía»). Spec en `produccion/cola/2026-12-25/carrusel.md`, descripción en `caption.txt`. Texto APROBADO por Nico (21-dic). Fichas (guía + 3) por hacer; necesitan el «ok» de Nico y el lote web del jue 24; si no, frase de respaldo en la diapositiva 9 y en el caption | programado por Claude (24-dic 16:3x): IG+TikTok 25-dic 08:00 Madrid en vidIQ, post 30699ab4, con la diapositiva 9 de RESPALDO (fichas no hechas; caption con «Las actividades las iré subiendo a la web»); Short de YouTube https://www.youtube.com/watch?v=Kqc9sC2pb7Q, post 52794dad, privado y público solo el 25-dic 08:30 Madrid (short en rama carruseles `shorts/2026-12-25/`). El asistente de recogida NO debe repetirlo. Antes: carrusel aprobado por Nico (22-dic): `entregas/2026-12-25/carrusel/` (diapositiva 9 con el enlace; respaldo en `carrusel/respaldo/09.jpg`) · fichas por hacer (guía + 3, con ok de Nico) |
| 2026-12-26 | Reel «Si crees en él, mejora» (Rosenthal y Jacobson, «Pygmalion in the Classroom»). Guion y estrategia en `produccion/cola/2026-12-26/guion.md`, descripción en `caption.txt`. Guion aprobado (Nico, 22-dic, propuesta A; pidió título de portada más llamativo: «SI CREES EN ÉL, MEJORA»). Sin fichas: el reel no menciona la web | aprobado por Nico, listo para programar (26-dic, montado sin Blender): `entregas/2026-12-26/reel.mp4` con subtítulos, `caption.txt` y `portada_miniatura.png` · **programado por Claude (25-dic 13:4x, aprobado por Nico en el chat): tarea de una sola vez `trig_01N9WAH8gXSgfU3Gn8pYJfsK`, 26-dic 08:00 Madrid, 3 plataformas con `reel.mp4`. El asistente de recogida NO debe repetirlo.** · **PUBLICADO 26-dic 08:0x (Madrid) en las 3 plataformas, estado `publicado`**: [Instagram](https://www.instagram.com/reel/DhZxNNcvA8d/) · [TikTok](https://www.tiktok.com/@la.pizarra.de.nico/video/7723504251103661351) · [YouTube](https://www.youtube.com/watch?v=RwEmuqzbuLI). No repetir. |
| 2026-12-27 | Carrusel «Pensar mates de pie» (mates, aula y casa; sin criterio; Peter Liljedahl, «Building Thinking Classrooms in Mathematics»). Spec en `produccion/cola/2026-12-27/carrusel.md`, descripción en `caption.txt`. Texto APROBADO por Nico (23-dic). **SIN fichas y sin web:** Nico las quitó; no hay enlace ni bloque de web en diapositivas ni caption | programado por Claude (23-dic 16:3x: IG+TikTok 27-dic 08:00 Madrid en vidIQ, post 3550bd83; Short de YouTube subido en vidIQ, post c2960c6a, https://www.youtube.com/watch?v=acU_7lNYpig, privado y público solo el 27-dic 08:30 Madrid; short en rama carruseles `shorts/2026-12-27/`). El asistente de recogida NO debe repetirlo. Antes: aprobado por Nico (22-dic) · carrusel en `entregas/2026-12-27/carrusel/` · sin fichas ni web |
| 2026-12-28 | Carrusel «Déjalos jugar» (juego libre; familias y patio; sin criterio; Peter Gray, «Free to Learn»). Spec en `produccion/cola/2026-12-28/carrusel.md`, descripción en `caption.txt`. Texto APROBADO por Nico (25-dic, propuesta B). Fichas (guía + 3) por hacer; necesitan el «ok» de Nico y el lote web; si no, frase de respaldo en la diapositiva 10 y en el caption | carrusel entregado en `entregas/2026-12-28/carrusel/` · carrusel y fichas aprobados por Nico, listos para la web y programar (`entregas/2026-12-28/fichas/`: guía + 3 retos de 7 hojas) · **PUBLICADO 28-dic 08:2x (Madrid, con 25 min de retraso; las fichas ya estaban en la web, lote 28-dic en main)**: IG https://www.instagram.com/p/Dhe9vZ3Fp1s/ · TikTok https://www.tiktok.com/@la.pizarra.de.nico/photo/7724252929741311254 · YouTube Short https://www.youtube.com/watch?v=oS9Z16XDuSs (short en rama carruseles `shorts/2026-12-28/`). El asistente de recogida NO debe repetirlo. |
| 2026-12-29 | Reel «¿Dos por seis o seis por dos?» (propiedad conmutativa con manos y material; Àngel Alsina, «Itinerarios didácticos para la enseñanza de las matemáticas (6-12 años)»; formato nuevo «manos y material»). Guion y estrategia en `produccion/cola/2026-12-29/guion.md`, descripción en `caption.txt`. Guion aprobado (Nico, 23-dic). Sin fichas: el reel no menciona la web. En la voz va el crédito sin el título de la obra; el TEXTO de la tarjeta final lleva el crédito completo | aprobado por Nico, listo para programar (29-dic, manos y material, Three.js): `entregas/2026-12-29/reel.mp4` con subtítulos, `caption.txt` y `portada_miniatura.png` · las manos son 3D sencillas: revisar si Nico quiere grabarlas con el móvil · **programado por Claude (25-dic 13:4x, aprobado por Nico en el chat): tarea de una sola vez `trig_014WtX96ZmdFU9R4jMoagHrv`, 29-dic 08:00 Madrid, 3 plataformas con `reel.mp4`. El asistente de recogida NO debe repetirlo.** · **PUBLICADO 29-dic ~08:05 Madrid (estado: `publicado`)**: IG https://www.instagram.com/reel/Dhhfq9IPZgn/ · TikTok https://www.tiktok.com/@la.pizarra.de.nico/video/7724617676382915879 · YouTube https://www.youtube.com/watch?v=9G7Xh39ficA |
| 2026-12-31 | Reel «Parte la tableta» (propiedad distributiva con manos y material; Liping Ma, «Knowing and Teaching Elementary Mathematics»). Guion y estrategia en `produccion/cola/2026-12-31/guion.md`, descripción en `caption.txt`. Guion aprobado (Nico, 24-dic, opción B). Sin fichas: el reel no menciona la web. En la voz va el crédito sin el título de la obra; el TEXTO de la tarjeta final lleva el crédito completo. Regla de Nico (24-dic): martes y jueves, mates con manos y material; domingos sin vídeo | aprobado por Nico, listo para programar (31-dic, manos y material, Three.js, sin Blender): `entregas/2026-12-31/reel.mp4` con subtítulos, `caption.txt` y `portada_miniatura.png` · **programado por Claude (25-dic 13:4x, aprobado por Nico en el chat): tarea de una sola vez `trig_01XXgMQ96Pc6ZADrbhLiZJ2p`, 31-dic 08:00 Madrid, 3 plataformas con `reel.mp4`. El asistente de recogida NO debe repetirlo.** |
| 2026-12-30 | Carrusel «Primero adivina» (Conocimiento del medio 5.º y 6.º, criterio 2.1; White y Gunstone, «Probing Understanding»). Spec en `produccion/cola/2026-12-30/carrusel.md`, descripción en `caption.txt`. Texto APROBADO por Nico (26-dic, propuesta C). Cotejar el criterio con el BOC antes de maquetar. Fichas (guía + 3) por hacer; necesitan el «ok» de Nico y el lote web del lun 28; si no, frase de respaldo en la diapositiva 10 y en el caption | carrusel entregado en `entregas/2026-12-30/carrusel/` · carrusel y fichas aprobados por Nico, listos para la web y programar (`entregas/2026-12-30/fichas/`: guía + 3 retos de 7 hojas) · **programado por Claude (28-dic 08:3x, aprobado por Nico en el chat)**: IG+TikTok 30-dic 08:00 Madrid en vidIQ, post 755020b9; Short de YouTube https://www.youtube.com/watch?v=F_Kk3pjJ3-o, post 18484577, privado y público solo el 30-dic 08:30 Madrid (short en rama carruseles `shorts/2026-12-30/`). Fichas ya en la web (lote 28-dic). El asistente de recogida NO debe repetirlo. |
| 2027-01-01 | Carrusel «La aduana del diez» (mates, aula y casa; sin criterio; Zoltán Dienes, «Building Up Mathematics»: verificar la obra antes de citarla). Spec en `produccion/cola/2027-01-01/carrusel.md`, descripción en `caption.txt`. Texto APROBADO por Nico (27-dic, propuesta F). Fichas (guía + 2) por hacer; necesitan el «ok» de Nico y el lote web; si no, frase de respaldo en la diapositiva 10 y en el caption | NO APROBADO por Nico: no se publica (carrusel y fichas en `entregas/2027-01-01/` quedan sin usar; pendiente de qué cambiar) |
| 2027-01-02 | Reel «WOOP: que el propósito no se quede en deseo» (Gabriele Oettingen, «Rethinking Positive Thinking»; propósitos de año nuevo). Guion y estrategia en `produccion/cola/2027-01-02/guion.md`, dirección en `direccion.md`, descripción en `caption.txt`. Guion aprobado (Nico, 28-dic, propuesta A). Sin fichas: no aprobadas; el reel no menciona la web. Spec guardada en `produccion/ideas_futuras/fichas_woop_spec.md`. En la voz va el crédito sin el título de la obra; el TEXTO de la tarjeta final lleva la obra. Propuesta B guardada en `produccion/ideas_futuras/reel_una_pista_no_una_nota.md` | esperando audio |


## CLARIDAD DE LOS GUIONES (orden de Nico, 15-dic)
Los guiones de reel tienen que entenderse a la primera, desde la primera propuesta (Nico: «tienen que ser más claros»; el «boletín dado la vuelta» no se entendió). Reglas: una escena concreta y reconocible (casa, clase), cero metáforas que haya que descifrar, frases cortas que se ven en pantalla, una sola idea. Antes de proponer, léelo como si no supieras nada del tema y pregúntate si lo entiende alguien en la primera escucha. El análisis nocturno: mensaje claro y corto, sin enredarse con el análisis.

## GUIONES VIRALES (regla fija de Nico, 13-dic)
Siempre se analiza cómo hacer virales los guiones, ANTES de dar un guion por bueno (sin cambiar la voz de Nico una vez grabada):
- Gancho en la primera frase (0-2 s): pregunta o afirmación que choca, algo que el docente/familia siente suyo.
- Una sola idea por pieza, frases cortas, ritmo rápido, un giro o dato inesperado a mitad.
- Cierre con motivo para guardar, compartir o comentar (pregunta directa o "guárdalo para…").
- Portada con título grande (≥120 px). Revisar retención: sin partes lentas.
- Antes de proponer: mirar qué ha funcionado en el canal (analíticas) y en el nicho, y decir en 2 líneas por qué este guion puede funcionar.

## WEB publicada el 13-dic (aprobado por Nico)
Push a main hecho: PWA, archivos de Google, fichas Lengua 7.2 y Mates 7.2. El lote del lunes ya NO hace falta para eso. Pendiente para el lote del jueves 17: fichas Lengua CE3, entradas de vídeos publicados y novedades.

## REFERENCIAS DE ESTILO (Nico, 13-dic)
Mira `produccion/referencias/2026-12-13/LEEME.md` (y las dos hojas de contacto) antes de montar el próximo reel: títulos con palabra clave
en cursiva, tarjetas flotantes con lista que se marca, barra de progreso fina, cambios de gesto del avatar y cámara que avanza por escenas 3D.
Son vídeos de otros creadores: solo inspiración.

## Fichas Mates 2.1 (14-dic)
Pedidas por Nico el 14-dic. PDF en `produccion/cola/2026-12-13/fichas/` (+ gen.py): fichas entregadas, esperando ok de Nico. Ya están enlazadas en la rama `lote-web` (sin publicar en main).

## WEB publicada el 14-dic (aprobado por Nico: «Ok aprobado todo»)
Push a main hecho: fichas Lengua CE3 y Mates 2.1, criterio 2.1, enlaces de carruseles (Lengua, Medio, Mates, DUA), reels de Carles Caño y Mariana Morales. Fichas Mates 2.1: ok de Nico. Pendiente para el jueves 17: reel del cine (15-dic), carrusel Mates 7.2 (16-dic) y reel de la web (17-dic).

## PORTADA: TÍTULO AÚN MÁS GRANDE (Nico, 15-dic 10:22) — vale para TODOS los reels y carruseles que vengan
En los dos últimos reels (el de Mariana Morales y el del cine) el título de la portada casi no se ve desde el perfil. Hay que subirlo:
- Título de portada MUCHO más grande: ocupa al menos el 60 % del ancho útil y 3 líneas como máximo, en Lora bold, crema o amarillo sobre fondo oscuro con contorno `#1B261F` grueso. Mínimo 160 px de cuerpo en el reel (1080×1920) y 130 px en el carrusel (1080×1350); mejor más si cabe.
- Menos palabras (4-6) para poder hacerlo gigante. Centrado en la franja que se ve en la cuadrícula 3:4 del perfil.
- PRUEBA OBLIGATORIA antes de entregar: reducir la portada a 200 px de ancho (miniatura de perfil) y comprobar que el título se lee sin esfuerzo. Si no se lee, se agranda. Adjuntar esa miniatura en la entrega.
- El mismo criterio para la diapositiva 1 de los carruseles y para sus Shorts.

## WEB publicada el 17-dic (aprobado por Nico)
Push a main hecho (58a9d88): reel del cine (Lengua 7.2 y Vídeos) y carrusel Mates 7.2. Créditos Netlify estimados: unos 105. Pendiente para el próximo lote: reel «Cómo funciona mi web», carrusel Lengua CE3 (18-dic) y reel 19-dic cuando estén publicados; faltan el enlace de Instagram del reel del cine y el de YouTube del carrusel 7.2.


## Carruseles: no siempre van ligados a un criterio (Nico, 17-dic)
Un carrusel puede ser de cualquier tema útil, sin criterio de evaluación ni competencia específica. Valorarlo en cada tanda. Si no lleva criterio, se quitan de la estructura el texto literal y las seis piezas.

## WEB publicada el 18-dic (aprobado a la web por Nico, 12:07)
Push a main 8be8c25: fichas Mates 8.2 (guía + 2 retos) en Tercer ciclo, CE8, criterio 8.2. Sin bloque de vídeo hasta que el carrusel del 21-dic esté publicado (se añade en el lote del lunes). Un solo push, 15 créditos Netlify.

## HISTORIAS de Instagram (regla de Nico, 20-dic)
Los martes y jueves (días de reel), junto al aviso de publicación, el asistente manda a Nico el texto de la HISTORIA: una pregunta corta para la pegatina de «Preguntas», relacionada con ese reel. Las historias las sube Nico a mano (no hay herramienta para historias): abrir el reel > avioncito > «Añadir a tu historia». Opcional (si Nico lo pide): Code prepara una imagen vertical de historia con la portada del reel.

## WEB publicada el 21-dic (aprobado por Nico)
Push a main b410741: carruseles Lengua CE3 y Mates 8.2, reels «Cómo funciona mi web», «Me aburro» y «Llegan las notas», YouTube del carrusel 7.2, los 10 PDF corregidos del 12-dic y las **fichas de emociones del carrusel 23-dic (con el «ok» de Nico)**, en Mi forma de enseñar > Convivencia. El carrusel 23 puede decir «Fichas gratis». Créditos Netlify estimados: unos 75. Pendiente para el próximo lote: enlace de TikTok del carrusel 8.2 y las piezas publicadas desde el 22-dic.
