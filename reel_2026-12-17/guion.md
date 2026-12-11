# Reel «Cómo funciona mi web» — jueves 17-dic-2026
Aprobado por Nico el 11-dic 12:15. NO cambiar ni una palabra.

Portada: «Todo lo que subo aquí, también lo tienes en mi web.»

1. Todo lo que subo aquí, también lo tienes en mi web.
2. Fichas para el aula, listas para descargar e imprimir.
3. Hay una zona para cada materia: Lengua, Matemáticas y Conocimiento del medio.
4. Entras, eliges la que te interesa y descargas la ficha.
5. Es gratis y no hace falta registrarse.
6. ¿Quieres tenerla siempre a mano? Ábrela en el móvil y pulsa «Añadir a pantalla de inicio».
7. Y ya la tienes como una app.
8. Voy subiendo material nuevo cada semana.
9. El enlace está en mi perfil.
10. ¿Qué ficha te gustaría que preparase? Te leo en comentarios.

## Crédito final
Sin autor citado (idea propia de Nico). No poner tarjeta «Me inspiro en…». En su lugar, en la frase 10 termina el vídeo con la web en grande: `lapizarradenico.netlify.app` en tarjeta crema redondeada (Lora), regla «enlace de la web en pantalla».

## Estrategia
- Gancho: promesa de utilidad inmediata («todo lo que subo… en mi web») + portada con esa frase.
- Retención: cada 4-5 s cambia la escena (móvil con la web abriéndose, zonas de Lengua/Mates/CM, ficha que baja, icono que se añade a la pantalla de inicio, pop de «app»).
- Giro: frases 6-7, la web se convierte en app en el móvil.
- Cierre: pregunta «¿Qué ficha te gustaría?» para generar comentarios (se responden con ideas para los próximos lotes).
- Compartible/guardable: «cómo instalarla» (guardar para hacerlo después).
- Visual para Code: personajes 3D de siempre, mucho movimiento, poco texto, música propia suave; mínimo 2 escenas Blender (p. ej. un móvil 3D en el que se abre la web y el icono NV que aterriza en la pantalla de inicio; un montón de fichas que baja del móvil).
- La web enseñada en pantalla: usar capturas/maqueta con SU diseño (aula verde y dorado), nunca datos reales de nadie.

## Capturas de la web para el vídeo (orden de Nico, 11-dic 13:46)
Nico pide: usa pantallazos de su página web. Están hechos en `capturas/` (móvil 390×844 a doble resolución, de docs/index.html, estilo real de la web; los scripts Playwright `shot2.py` y `shot3.py` por si hace falta rehacer o hacer otras, sirviendo `docs/` con `python3 -m http.server`; la web publicada no es accesible desde el entorno del asistente):
- `01_portada.png` → frases 1 y 9 (portada con «Entrar en el aula» y «Sígueme en»).
- `02_aula_zonas.png` → frase 3 (las zonas: Lengua, Matemáticas, Conocimiento del medio…).
- `03_menu.png` → frase 3 o 4 (menú abierto).
- `04_lengua.png` y `05_lengua_ciclo.png` → frase 4 (entras y eliges).
- `06_ficha_descargar_pdf.png` → frases 2 y 4 (la ficha con el botón «Descargar PDF»).
Frases 6 y 7 («Añadir a pantalla de inicio» y «ya la tienes como una app»): haz una maqueta tuya del menú del móvil y de la pantalla de inicio con el icono NV (`assets/logo_nv.png`), SIN capturar el navegador real. Movimiento de cámara sobre las capturas (zoom, desplazamiento), dedos 3D pulsando los botones, y mínimo 2 escenas de Blender. Última pantalla: `lapizarradenico.netlify.app` grande en tarjeta crema (Lora).
Todo el texto de pantalla debe ser real de la web; nada de datos de alumnado ni del centro.
