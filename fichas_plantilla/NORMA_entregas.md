# Fichas descargables (guía general + retos) — las hace Claude Code (desde el 13-dic)

Decisión de Nico (13-dic 11:34): las fichas también las monta Code, igual que los reels y los carruseles: con los ejemplos anteriores y toda la información, las sube a este repositorio (rama `entregas`) y el asistente de publicación las programa y las lleva a la web.

## Qué lees antes de empezar
1. `produccion/FORMATO_DOCUMENTOS.md`: formato fijo (estructura de hojas, rúbrica de 4 niveles, pie, colores, renglones). Es la norma.
2. Ejemplos publicados reales, en `docs/materiales/` (rama `main`, o su copia en esta rama): `lengua-5-1-guia-general.pdf` y `lengua-reto1-la-carta.pdf` (retos de 7 hojas), `cm-2-3-guia-general.pdf` y `cm-exp1-…` (Conocimiento del medio).
3. Ejemplos más recientes, con renglones dibujados y sin rosa: `produccion/fichas/ejemplos/` (`gen_mates_7_2.py` y `gen_lengua_7_2.py` = generadores HTML+Chromium listos para copiar; `mates-7-2-guia-general.pdf` y `mates-7-2-reto1-detectives-del-error.pdf` = resultado).
4. La spec de la pieza: `produccion/cola/<fecha>/carrusel.md` (criterio literal, las seis piezas, actividades) y su `caption.txt`. Las fichas desarrollan esas actividades; **no cambies el texto literal del criterio** ni las ideas aprobadas por Nico.

## Qué haces
- Parte de `gen_mates_7_2.py` (copia y cambia contenido, nombres, ilustraciones y textos). Una **guía general** (2 hojas) + **de 2 a 5 retos** (7 hojas cada uno: 4 del alumnado + 3 «Guía del maestro»), según lo que pida la spec.
- Genera los PDF con Playwright (Chromium, A4). Cada ficha, con las instrucciones MUY claras en cada hoja y espacios amplios para escribir.
- **Colores:** sin rosa ni coral: dorado `#C4A470`, menta, azul y amarillo de la marca. **Renglones:** dibujados con bordes, nunca con degradados ni fondos repetidos (en el móvil se ven como un bloque rosa). Círculo NV real (`assets/logo_nv.png`) en el pie.
- Nada de datos de alumnado, centro ni tutor; nombres de ejemplo inventados. Sin la palabra «IA» ni logotipos de marcas.
- Nombres: `<area>-<criterio>-guia-general.pdf`, `<area>-<criterio>-reto<n>-<nombre>.pdf`; para Conocimiento del medio, `cm-exp<n>-…`.

## Controla la calidad antes de entregar
Convierte cada hoja a imagen (`pdftoppm -r 60 -png`) y míralas todas en una hoja de contactos: sin texto cortado ni solapado, número de hojas correcto, pie y NV en todas, nada rosa, renglones visibles. Comprueba que los PDF se ven bien en el móvil.

## Qué entregas
- Los PDF en `produccion/cola/<fecha de publicación>/fichas/` (+ `gen.py`) en la rama `entregas`. **Nunca a `main`.**
- Actualiza la fila de la pieza en `produccion/COLA.md`: «fichas entregadas, esperando ok de Nico». Enséñaselas a Nico.
- Cuando Nico diga «ok», el asistente las copia a `docs/materiales/` y las enlaza en el lote web del lunes o jueves (los documentos van a la web ANTES de publicar la pieza).
- Las fichas **adaptadas por tipo de alumno** (Dislexia, TEA, TDAH, Altas capacidades) están en pausa (web v2); no las hagas hasta que Nico lo pida.
