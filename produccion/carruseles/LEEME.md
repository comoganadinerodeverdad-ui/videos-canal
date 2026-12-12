# Carruseles de «La pizarra de Nico» — los hace Claude Code (desde el 11-dic)

Decisión de Nico (11-dic 19:05): los carruseles los monta Code, igual que los reels. Mismo cuidado y mismo nivel de detalle que los ya publicados.
Referencias reales: `ejemplos/lengua/` (Lengua 6.º, criterio 5.1; 10 diapositivas, hecho con Canva en estilo ilustrado) y `ejemplos/conocimiento_medio/` (CM 6.º, criterio 2.3). Plantilla en código: `herramientas/gen2.py` (HTML+CSS que genera `slides2.html`; se captura cada `.s` de 540×675 con Playwright a escala 2 = 1080×1350, JPG). `mascot.png` = Pizarrín. `logo_nv.png` = símbolo NV real.

## Formato
- 10 diapositivas JPG, 4:5 (1080×1350), una carpeta `entregas/<fecha>/carrusel/01.jpg … 10.jpg` + `caption.txt` + `audio` no (los carruseles no llevan voz).
- **Siempre JPG** (Instagram rechaza PNG y PDF).
- Fondo verde oscuro `#2D3E36`, tarjetas crema `#F1EAD6` con contorno `#1B261F` y esquinas redondeadas, títulos en Lora, textos en Poppins. Dorado `#C4A470`, amarillo `#F0CD5A`, menta `#8FCFAE`, azul `#8DBBD6`. Coral `#E5836F` solo en detalles pequeños del carrusel (en las **fichas PDF, sin rosa/coral: dorado**).
- Marca NV: el logo real (`logo_nv.png`), ~64 px (a 540 de ancho) abajo a la derecha en TODAS las diapositivas, siempre encima. No dibujar las letras.
- Zonas seguras: texto importante lejos de los bordes; poco texto, tamaño legible en móvil.
- Imágenes: ilustraciones propias (SVG/iconos, Pizarrín). Nada de personas reales, nada de datos de alumnado, centro ni tutor. Nunca la palabra «IA» en las diapositivas.

## Estructura de 10 diapositivas (la del carrusel aprobado de Lengua)
1. **Portada (título MUY grande, ver sección «PORTADA CON TÍTULO GRANDE» de COLA.md):** pregunta-gancho grande + «Lengua 6.º · Criterio 5.1» (área, curso, criterio). Primer vistazo = lo que hace que paren.
2. **Texto literal** del criterio (Decreto 66/2022, Cantabria, BOC n.º 135; verificado en el BOC CVE-2022-5545) con las palabras clave subrayadas y la fuente.
3. **«Desmontado en seis piezas»**: seis tarjetas de colores numeradas con icono.
4. **La clave está en dos palabras** (las dos expresiones del criterio que más pesan, explicadas).
5. **Lo dice el propio decreto** (cita corta del texto oficial + flujo planificar → revisar → editar) y una advertencia («si solo corriges el texto final no evalúas todo el criterio»).
6. **Cómo trabajarlo en clase:** 5 pasos con flechas.
7. **Una actividad que evalúa justo lo que pide** (la actividad principal, con lista de lo que se observa).
8. **Qué miras en cada pieza** (las seis piezas, una línea cada una).
9. **Dos actividades más** + «Los iré subiendo a la web (enlace en mi perfil)».
10. **Cierre:** pregunta para comentarios («¿Qué parte del criterio no estabas evaluando?») + «Criterio: Decreto 66/2022 (Cantabria)».
Puedes adaptar el orden si el criterio lo pide, pero siempre: gancho → texto literal → desmontar → clave → cómo trabajarlo → actividades → pregunta de cierre.

## Herramientas: usa TODAS las que tengas para que quede lo mejor posible (orden de Nico, 11-dic 19:18)
Calidad máxima, al nivel del carrusel de Lengua (ilustrado, colorido, con iconos y personajes). No te limites a la plantilla HTML.
- **Canva** (conector, si lo tienes en tu chat): pruébalo primero para el diseño y las ilustraciones; el de Lengua se hizo así. Exporta en JPG. Si no tienes el conector de Canva en tu sesión, dilo en tu mensaje a Nico y sigue con el resto.
- **HTML/SVG + Playwright** (`herramientas/gen2.py`) para maquetar, tablas, iconos y todo lo que quieras controlar al píxel.
- **Blender (`bpy`)**: renderiza objetos 3D (un libro, un lápiz, una regla, un reloj, la tableta sin logotipo...) y úsalos como ilustración en alguna diapositiva (al menos una, cuando encaje).
- **Personajes y fondos de Nico**: avatar de Nico, niño y niña, aula, rincón de lectura, pasillo, patio y escritorio (`produccion/assets/`); Pizarrín (`herramientas/mascot.png`).
- Cualquier otra herramienta o skill que tengas y mejore el resultado (imágenes, iconos, composición). Nunca texto «IA» en las diapositivas, ni logotipos de marcas, ni datos de nadie.
Antes de entregar, mira una hoja de contactos de las 10 diapositivas y compara con `ejemplos/lengua/`: tiene que verse igual de trabajado o más.

## Qué recibes de la cola (`produccion/cola/<fecha>/carrusel.md`)
Lo escribe el análisis nocturno y Nico elige A/B/C: área, curso, criterio, texto literal verificado, enfoque, las seis piezas, gancho de portada, 2 actividades (una principal y dos más) y las fichas PDF (que hace el asistente: guía general + retos, formato en `FORMATO_DOCUMENTOS.md`). **No cambies el texto del criterio ni las ideas aprobadas por Nico.**

## Qué entregas
`entregas/<fecha de publicación>/carrusel/01.jpg…10.jpg` + `caption.txt` en la rama `entregas` (nunca `main`), y pon el estado de la fila de COLA.md en `entregado`. Enséñaselo a Nico. Cuando él diga «ok», el asistente de publicación lo recoge (estado `aprobado`) y lo publica en Instagram y TikTok (fotos) y crea el Short de YouTube con las diapositivas (`herramientas/build_short.py`: `python3 build_short.py <carpeta> <prefijo> <salida.mp4> <semilla>`).
Comprueba antes de entregar: 10 JPG de 1080×1350, NV visible en todas, sin texto cortado, texto literal exacto, ninguna palabra «IA», contraste legible en móvil (mira una hoja de contactos).

## Descripción (caption.txt)
Gancho/pregunta (no repitas lo que dicen las diapositivas), línea «Criterio: Decreto 66/2022 (Cantabria).» y «Las actividades las iré subiendo a la web (enlace en mi perfil)», 3–5 hashtags. Si las fichas ya están en la web, bloque de enlace aparte y visible (líneas `━━━`, «👉 FICHAS PARA DESCARGAR, GRATIS 👈», `🌐 lapizarradenico.netlify.app`, «(enlace también en mi perfil)»). Los documentos importantes van a la web ANTES de publicar.
