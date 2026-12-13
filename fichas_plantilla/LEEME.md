# Fichas descargables (guía general + retos en PDF): las hago yo desde el 13-dic

Norma de Nico (13-dic): con cada carrusel (o reel con material) hago también las fichas, **con el mismo nivel que los ejemplos de
Mates 7.2 y Lengua 7.2**. Normas completas: `NORMA_entregas.md` (copia de `produccion/fichas/LEEME.md` de `entregas`) y
`FORMATO_DOCUMENTOS.md`. Si cambian en `entregas`, manda lo de `entregas`.

## Qué hay aquí
- `ejemplos/gen_mates_7_2.py`, `ejemplos/gen_lengua_7_2.py` y `ejemplos/gen_lengua_ce3.py` (18-dic, con hojas de dibujo): generadores
  HTML + Chromium. Encuentran solos la raíz del repo (fuentes en `reel_feedback/fonts`, logo en `produccion/assets/logo_nv.png`) y usan el
  Chromium de `/opt/pw-browsers` si está. Hace falta `pip install playwright --break-system-packages`.
- `ejemplos/*.pdf`: resultado de referencia (guía general de 2 hojas + reto de 7 hojas).
- `revisar.py <carpeta>`: cuenta hojas (guía 2, reto 7), busca rosa o coral, comprueba el pie y el círculo NV en cada hoja y hace la hoja
  de contactos. Sale con error si algo falla.

## Cómo se hace una pieza
1. Lee la spec `produccion/cola/<fecha>/carrusel.md` (texto literal, seis piezas, actividades aprobadas) en `entregas`.
2. Copia el generador más parecido a `fichas_<fecha>/gen.py` en la rama de trabajo y cambia contenido, ilustraciones (SVG del tema) y textos:
   - guía general (2 hojas: texto literal, qué es, las 6 piezas, «Cuenta el reto / Deja trabajar / Observa», los retos con sus piezas
     y la rúbrica de 4 niveles «Empiezo / Avanzo / Lo consigo / Brillo» con una fila por pieza);
   - de 2 a 5 retos de 7 hojas (4 del alumnado, un paso por hoja, con espacios amplios; 3 de «Guía del maestro»: preparación,
     paso a paso y qué observar). Los retos son las actividades del carrusel: el principal y los dos de «Dos actividades más».
3. El texto literal del criterio o la competencia, sin cambiar ni una letra. Sin rosa ni coral, solo dorado, menta, azul y amarillo.
   Renglones dibujados con bordes, nunca con degradados. Nombres inventados. Sin «IA», sin logotipos y sin datos de alumnado ni de centro.
   Crédito del autor como en el carrusel.
4. `python3 gen.py` (avisa de desbordes) y `python3 fichas_plantilla/revisar.py fichas_<fecha>`. Mira la hoja de contactos entera.
5. Entrega en `entregas`: `produccion/cola/<fecha>/fichas/` (PDF + `gen.py`). En la fila de `produccion/COLA.md` pon «fichas entregadas,
   esperando ok de Nico». Envíale los PDF y la hoja de contactos. Nunca a `main`: el asistente las pasa a la web tras su «ok».
6. Las fichas adaptadas (dislexia, TEA, TDAH, altas capacidades) están en pausa hasta que Nico las pida.
