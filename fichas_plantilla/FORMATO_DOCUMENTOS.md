# Documentos descargables para el alumnado y el profesorado (formato fijo)

Referencia: los PDF de `docs/materiales/` (Lengua retos 1-5, Conocimiento del Medio experimentos 1-5 y las guías generales).

## Cómo debe ser cada ficha (para entregar al alumno real)
- A4 vertical, PDF generado con HTML + Chromium (Playwright), tipografía clara y tamaño grande.
- Cabecera de cada hoja: «Reto N · Tipo · Hoja X de Y: <paso>», título del reto, y línea **Nombre: ____ Fecha: ____**.
- Recuadro «El reto» (la situación real en una o dos frases), «En qué consiste» y «En qué nos vamos a fijar» (con ✓).
- «Necesitas:» con los materiales (bolígrafo, lápiz, compañero...).
- Pasos numerados, **con instrucciones muy claras en cada hoja** y **espacios en blanco amplios** para que el alumno escriba, dibuje o marque
  (líneas, cajas, tablas con Sí / A mejorar, fichas de revisión con un compañero).
- Una hoja = un paso (planifico, escribo, reviso con un compañero, versión final...). Nunca texto largo sin espacio para responder.
- Pie de página: «La pizarra de Nico · @la.pizarra.de.nico · Criterio: Decreto 66/2022 (Cantabria), BOC n.º 135» y el círculo NV.
- Colores de marca: verde #2D3E36, dorado #C4A470, crema #F1EAD6, coral #E5836F, amarillo #F0CD5A, menta #8FCFAE, azul #8DBBD6.
- Nada de datos de alumnado, centro ni tutor. Nombres de ejemplo inventados.

## Guía para el maestro (una por criterio)
- Hoja o PDF aparte «guía general»: el criterio literal, qué observar, cómo usar los retos, qué mirar en cada paso. Pensada para descargar y usar tal cual.

## Entrega
- Guardar en `docs/materiales/<area>-<tipo><n>-<nombre>.pdf`, enlazar en el visor de actividades de la web (flechas + botón de descarga).
- Solo se crean tras el «ok» de Nico; entran en el lote web del lunes o jueves.

## Estructura exacta de los PDF ya publicados en la web (obligatoria)
Cada RETO es un PDF de 7 hojas A4: 4 para el alumnado + 3 «Guía del maestro» del mismo reto.
**Hojas del alumno (una por paso):**
- Banda superior verde oscuro (#2D3E36) con etiqueta coral «Reto N · Tipo · Hoja X de 4: <paso>», título del reto en grande (serif) e ilustración
  del tema + Pizarrín (la mascota) a la derecha. Línea coral bajo la banda.
- «Nombre: ____ Fecha: ____».
- Hoja 1: recuadro «El reto» (situación real), «En qué consiste», «En qué nos vamos a fijar» (✓), «Necesitas:» (chips: bolígrafo, lápiz, compañero)
  y el paso 1 con cajas grandes con título («¿Qué voy a contar?», «¿En qué orden?», «¿Qué le voy a preguntar?»).
- Hoja 2: el borrador (renglones a toda la hoja). Hoja 3: ficha de revisión con un compañero (tabla «Mira y marca / Sí / A mejorar / Lo que dice mi compañero»)
  + «Lo que voy a cambiar». Hoja 4: versión final (renglones) + panel oscuro «Antes de entregar» con casillas.
- Pie: «La pizarra de Nico · @la.pizarra.de.nico · Criterio: Decreto 66/2022 (Cantabria), BOC n.º 135» y círculo NV.
**Hojas del maestro (3):** «Guía del maestro · 1 de 3: Preparación» (de qué va, duración, agrupamiento, impresión, material, preparación previa numerada, normas
de revisión), «2 de 3: Paso a paso» (cada paso con minutos y sesión; Tú / El alumnado / Ojo), «3 de 3: Qué observar y cómo ayudar» (tabla por pieza con
«Nivel 3 (lo consigue) se ve así» y «Necesita ayuda si…», ejemplo de buen texto y «Si algo no sale»).
**Guía general del criterio (2 hojas):** portada con las 6 piezas, «Cuenta el reto / Deja trabajar / Observa», lista de los retos con las piezas que trabaja cada uno, y
**rúbrica de 4 niveles** (1 Empiezo, 2 Avanzo, 3 Lo consigo, 4 Brillo) con una fila por pieza y las actividades en las que se observa.
**Conocimiento del medio:** mismo esquema (5 experimentos + guía general).
Nombres de archivo: `docs/materiales/<area>-reto<n>-<nombre>.pdf`, `<area>-exp<n>-<nombre>.pdf`, `<area>-<criterio>-guia-general.pdf`.

## Reels con material en la web
- Cuando un reel se pueda reforzar con documentos (ficha, guía o rúbrica), proponerlos igual que en un carrusel y añadir al guion una frase corta de
  remate, sin dígitos y antes del crédito, por ejemplo: «Lo tienes para descargar en mi web, enlace en mi perfil.», «Lo puedes ver en la web, enlace en
  la descripción.» o «Está en la web, enlace en mi perfil.» Variar la frase entre reels.
- La descripción (caption) de ese reel incluye el texto `lapizarradenico.netlify.app` y la misma idea. Si no hay material para la web, no se pone la frase.
- El documento se crea solo tras el «ok» de Nico y entra en el lote web del lunes o jueves; el reel se programa igualmente en su fecha.

## Colores (decidido por Nico, 11-dic)
Nada de rosa ni coral en los documentos descargables: las etiquetas, bordes, números de paso y cabeceras de tabla van en dorado `#C4A470` (con menta, azul y amarillo de la marca si hace falta distinguir niveles). Fondo verde oscuro y crema como siempre.

## Renglones y cuadrículas (12-dic)
Nunca con fondos repetidos ni degradados de CSS (`repeating-linear-gradient`, `linear-gradient`): en el visor de PDF del móvil se ven como un bloque rosa.
Dibujar cada línea con un borde (ver `produccion/cola/2026-12-16/fichas/gen.py`).
