# Análisis de las referencias de estilo (13-dic) y qué aplicamos

Fuente: `produccion/COLA.md` (rama `entregas`), sección «REFERENCIAS DE ESTILO», y `produccion/referencias/2026-12-13/LEEME.md`.

## Referencia 1: personaje de dibujos que explica con tarjetas
- **Qué se ve:** un personaje de dibujos con gorra roja habla abajo. Arriba entran tarjetas de interfaz flotantes, de una en una.
  El título mezcla una palo seco negrita con una palabra clave en cursiva con serifa. Arriba hay guiones de progreso. Cambia de gesto
  en cada idea. El fondo es claro y limpio.
- **Qué dice:** un tutorial rápido de herramientas (lista de pasos), con un cierre «escríbeme si comentas SKILL».
- **Por qué funciona:** una idea por pantalla, el título se lee en medio segundo, la tarjeta *demuestra* la idea (no la escribe en
  párrafo), la barra dice «queda poco» (retención) y el gesto nuevo reengancha la vista cada 1–2 s.
- **Lo que cogemos:** título mixto (Poppins 800 + palabra clave en Lora cursiva de color), tarjetas crema flotantes con lista que se
  marca, barra de progreso fina por bloques, un cambio de gesto del avatar en cada idea (con rebote).
- **Lo que NO cogemos:** el fondo claro (nuestra marca es verde `#2D3E36`), su vocabulario tecnológico (nunca «IA»), y la llamada
  «comenta X y te lo mando» hasta que Nico active ManyChat.

## Referencia 2: web 3D de hotel con desplazamiento
- **Qué se ve:** la cámara avanza sin cortes por varias escenas 3D; en cada parada, una frase corta; un título fijo arriba.
- **Qué dice:** un recorrido por estancias, una frase por estancia.
- **Por qué funciona:** sensación de viaje continuo (sin cortes, el ojo no descansa ni se pierde) y cada parada = una idea.
- **Lo que cogemos:** en la escena de Three.js, un recorrido continuo por 2–3 «estaciones» (un objeto-metáfora en cada una) con una
  frase corta por parada y el título fijo arriba con banda verde para que se lea.

## Cómo se usa en el próximo reel (sin tocar voz ni marca)
- Código: `reel_feedback/referencias.js` (`tituloMix`, `setTitulo`, `barraProgreso`, `setBarra`, `tarjeta`, `setTarjeta`, `gesto`).
- Ejemplo completo de 9 s: `demo_referencias/demo.html` → `demo_referencias.mp4`.
- Los textos de los títulos, tarjetas y frases son SIEMPRE palabras del guion (no se inventa texto).
