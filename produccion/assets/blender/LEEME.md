# Escenas 3D con Blender (sin instalar nada)

Blender se usa como módulo de Python: `pip install --break-system-packages bpy` (unos 430 MB; ya probado, funciona en el espacio de trabajo, sin tarjeta gráfica).

Ejemplo listo: `escena_libro_cine.py` (libro que se abre, pasan tres páginas y sale una entrada de cine; 4 s, 1080x1920, 30 fps, fondo #2D3E36).
Uso: `python3 escena_libro_cine.py <carpeta_frames> <resolución_%> <muestras> <frame_ini> <frame_fin>`
- Calidad de prueba: 45 % y 16 muestras → unos 7 s por fotograma (120 fotogramas ≈ 14 min).
- Calidad mayor: sube el % y las muestras; cuenta con más tiempo. Renderiza en tandas de menos de 9 minutos (frame_ini/frame_fin) para no pasar el límite del terminal.
- Une los fotogramas con ffmpeg: `ffmpeg -framerate 30 -i frames/f_%04d.png -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libx264 -crf 18 salida.mp4`
- Trucos de Blender 5: no existe `action.fcurves`; el suelo es «shadow catcher» para que se vea el fondo liso; la cámara usa TRACK_TO a un empty animado.
- Paleta de la marca (convertida a lineal en el script): fondo #2D3E36, verde tapa #1F5A43, crema #F1EAD6, coral #E5836F, amarillo #F0CD5A, dorado #C4A470, tinta #1B261F.
