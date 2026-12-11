# Web v2 de La pizarra de Nico — vista previa (11-dic)

La carpeta `docs/` es la web completa, lista para sustituir a `docs/` de `main` cuando Nico diga «aprobado a la web».
**No se ha subido nada a `main`.** Para verla en local: `cd produccion/web_v2/docs && python3 -m http.server`.
Las capturas en móvil y en ordenador están en `capturas/`. Primero va el análisis de la otra web: `ANALISIS.md`.

## Qué hay nuevo (punto por punto del encargo)
1. **Portada con promesa:** «Ideas y fichas gratis para evaluar mejor en primaria», con los botones «Elegir curso» y
   «Cómo funciona». Se mantienen la pizarra, Pizarrín, «Entrar en el aula por áreas» y las redes.
2. **¿Qué curso das?** 1.º–6.º: cada curso lleva a su ciclo y a sus criterios y abre el visor de fichas. Para 1.º–4.º
   dice con honestidad que aún no hay fichas y propone «Mi forma de enseñar» y los vídeos. La web recuerda el curso elegido.
3. **Ficha de muestra:** «Descarga una ficha de muestra (PDF)», sin registro (La carta para otra clase).
4. **Cifras reales** calculadas de lo que hay: 12 PDF, 10 retos y experimentos, 2 criterios analizados y 0 €.
5. **Miniaturas:** la primera hoja de cada PDF, en `materiales/miniaturas/` (`pdftoppm`), dentro del visor.
6. **Novedades:** franja con lo último subido. Se edita a mano en el array `NOVEDADES` del script.
7. **Buscador** (icono de lupa en la cabecera): busca por título, área y tipo (ficha, guía, vídeo o criterio), sin tildes.
8. **«Cómo funciona» en 3 pasos.**
9. **App instalable (PWA):** `manifest.webmanifest`, `sw.js` e `iconos/`. Ojo: en `main` y en las demás ramas **no
   existía**, así que la he hecho yo. La página siempre trae lo último (red primero) y los PDF abiertos se ven sin
   conexión. Si el navegador lo ofrece, aparece el enlace «Instalar como app».
10. **Fichas adaptadas:** nueva página (menú → Fichas adaptadas) con las 5 versiones (Estándar, Lectura fácil, Apoyos
    visuales, Paso a paso y Ampliación), qué cambia en cada una con su principio DUA y el aviso «esta web no diagnostica
    ni decide medidas». En cada reto, el visor tiene un **selector de versión**: las que aún no existen salen como
    «pronto» y el botón como «En preparación». Los nombres y descripciones están pendientes de que Nico los valide.

## Cómo añadir una versión adaptada cuando el asistente haga el PDF
En `SETS` (script de `index.html`), añade al reto `"v":{"lectura":"materiales/lengua-reto1-la-carta-lectura.pdf"}`
(claves: `lectura`, `visual`, `pasos`, `ampliacion`). El selector lo marca como lista y el botón la descarga.
Las miniaturas de los PDF nuevos se generan así:
`pdftoppm -f 1 -l 1 -r 60 -jpeg X.pdf m && convert m*.jpg -resize 300x materiales/miniaturas/X.jpg`.
Para un criterio nuevo, añádelo a `CRITERIOS` (área, sala, set, criterio, ciclo y título).

## Pruebas hechas (Playwright, Pixel 7 y 1366×860)
Sin errores de JavaScript. El curso 6.º abre Lengua y el visor; el selector de versión funciona; la búsqueda «agua»
da 3 fichas y abre Conocimiento del medio; el service worker queda registrado y el manifest se lee bien. Los 15 enlaces a
Instagram, TikTok y YouTube siguen igual, y existen los 12 PDF. La palabra «IA» no aparece.
`construir_v2.py` reconstruye la v2 a partir del `index.html` de main y `prueba_web.js` repite las pruebas.
