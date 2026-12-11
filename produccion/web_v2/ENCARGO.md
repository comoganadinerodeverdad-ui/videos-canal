# Encargo para Code: «web nueva» (v2) de La pizarra de Nico — 11-dic 19:27
Aprobado por Nico. Web actual: https://lapizarradenico.netlify.app (código en `docs/` de la rama `main`; vista local con `python3 -m http.server` dentro de `docs/`). Estilo y estructura actuales: un aula con áreas (Lengua, Matemáticas, Conocimiento del medio, Mi forma de enseñar, Vídeos), criterios en desplegables con visor de actividades y botón «Descargar PDF».

## 1. Analiza antes de diseñar (te lo pide Nico)
Abre y estudia https://fichasadaptadas.com/ (si no puedes abrirla, dilo): cómo organiza el contenido, qué ve la persona en cada pantalla, cómo se descarga, qué la hace fácil y confiable. **Aprende de la estructura, no copies diseño, textos ni marca.** Escribe en `produccion/web_v2/ANALISIS.md` 10-15 líneas con lo que merece la pena tomar y lo que no encaja con nosotros.
Lo que ya vio Claude en esa web (solo texto, no diseño): portada con promesa clara y dos botones («Elegir curso», «Cómo funciona»); franja de cifras (nº de fichas, usos, 0 €); entrada por curso (Infantil, 1.º–6.º) → contenido → versiones; ficha de muestra en PDF sin registro; «Novedades» de temporada; «Cómo funciona» en tres pasos; tarjetas con portada, título y descripción; buscador; modo pizarra digital en pantalla; versiones adaptadas por necesidad de cada alumno; menú jerárquico y pie con atribuciones.

## 2. Qué hacer en nuestra web (todo GRATIS; sin precios, sin «Pro», sin cuentas, sin pagos)
1. **Portada con promesa clara:** p. ej. «Ideas y fichas gratis para evaluar mejor en primaria» y dos botones grandes («Elegir curso» / «Cómo funciona»). Mantén el aula y a Pizarrín.
2. **Entrar por curso:** acceso «¿Qué curso das?» 1.º–6.º que lleve a lo de ese curso (los ciclos actuales se mantienen; los cursos apuntan a su ciclo y su criterio).
3. **Ficha de muestra:** botón «Descarga una ficha de muestra (PDF)» sin registro.
4. **Cifras visibles** reales (nº de fichas, criterios analizados, «0 €» gratis): que se calculen de lo que hay, no inventadas.
5. **Miniaturas de portada** de cada ficha PDF (genéralas de la primera hoja) en las tarjetas del visor.
6. **«Novedades»:** franja con lo último subido (carrusel, reel, fichas), manual (un array en JS que yo actualizo).
7. **Buscador** sencillo por título y área.
8. **«Cómo funciona» en tres pasos** (elige curso → descarga → úsala en clase).
9. **Instalable como app (PWA):** ya hecha (`manifest.webmanifest`, `sw.js`, iconos); no la rompas.
10. **Fichas adaptadas** (ver 3): sección y selector de versión en cada ficha.
Mantén: colores y tipografías de marca (verde `#2D3E36`, dorado `#C4A470`, crema, Lora/Poppins), logo NV, botón «← Pizarra», móvil primero, nada de datos de alumnado, de centro ni de tutor.

## 3. Idea de Nico: fichas adaptadas a cada tipo de alumno
Cada reto tendría varias versiones del mismo contenido, para que un maestro descargue la que necesita (sin datos personales, sin diagnósticos; son versiones por tipo de apoyo). Propuesta inicial, a validar con Nico antes de producir:
- **Estándar** (la actual).
- **Lectura fácil / dislexia:** letra grande y sin serifa, interlineado amplio, frases cortas, menos texto por hoja.
- **Apoyos visuales / TEA:** secuencia de pasos con pictogramas y espacios claros, anticipación («primero… después…»).
- **TDAH:** una tarea por hoja, pasos muy cortos, casillas para marcar lo hecho, tiempos orientativos.
- **Ampliación / altas capacidades:** el mismo reto con una pregunta más abierta o una vuelta más.
Pictogramas: solo con licencia que lo permita y con atribución en el pie (p. ej. ARASAAC es CC BY-NC-SA; verifica la licencia vigente y que un sitio gratuito la cumple), o ilustraciones propias. Nunca imágenes copiadas de otras webs.
Las fichas PDF las sigue haciendo el asistente (`FORMATO_DOCUMENTOS.md`); tú preparas en la web el selector de versión y la tarjeta de cada versión.

## 4. Cómo entregar (no gastar créditos de Netlify)
- Trabaja SOLO en la rama `entregas`: copia de `docs/` en `produccion/web_v2/docs/` con vista previa (capturas móvil y ordenador en `produccion/web_v2/capturas/`) y pon el estado en COLA.md.
- **Nunca push a `main`** (cada subida cuesta 15 créditos de Netlify; quedan unos 150 y reparto con mucho cuidado). Cuando Nico diga «aprobado a la web», Claude la lleva a `main` en el lote del lunes o jueves.
- Prueba con Playwright en móvil y ordenador; comprueba que la PWA, los PDF, los enlaces a Instagram/TikTok/YouTube y el visor siguen funcionando.
