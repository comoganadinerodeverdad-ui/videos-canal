# Poly Haven (texturas y cielos de luz reales, licencia CC0)
Origen: https://polyhaven.com. CC0 = dominio público: se pueden usar en vídeos con fines comerciales, sin atribución
obligatoria. Las descargas solo funcionan porque el entorno «videos-canal» permite `api.polyhaven.com` y `dl.polyhaven.org`
(lo aprobó Nico el 12-dic).

- Descargar: `python3 ../polyhaven.py textura <nombre>`, `python3 ../polyhaven.py hdri <nombre>` y
  `python3 ../polyhaven.py buscar <palabra>`. Los nombres van en inglés.
- Usar en Blender (`comun.py`):
  - `hdri_luz('art_studio_1k', 0.5)`: luz real de un estudio con ventana. La cámara sigue viendo el fondo `#2D3E36`.
  - `mat_ph('mesa', 'oak_veneer_01', 1.5)`: madera real.
  - `mat_ph('tapa', 'brown_leather', 1, '#E5836F', .7)`: grano real teñido con la paleta de la marca.
  - Junto a `realismo(cam, obj, luz=0.45)`, para que el papel no se queme.
- Ya descargado: `hdri/art_studio_1k.hdr`, `texturas/oak_veneer_01` (madera de mesa) y `texturas/brown_leather` (tapas de libro
  y estuches). Descarga más solo cuando una escena las necesite, a 1k (2k solo para primeros planos).
- `comparacion_antes_despues.jpg`: izquierda sin Poly Haven, derecha con madera real, tapa con grano y luz de ventana.
