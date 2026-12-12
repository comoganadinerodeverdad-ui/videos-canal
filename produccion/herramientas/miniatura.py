#!/usr/bin/env python3
"""Comprueba la PORTADA CON TÍTULO GRANDE (regla de Nico, 12-dic).

Uso:  python3 miniatura.py portada.jpg [salida.png]
Hace una hoja con: (1) la portada a 200 px de ancho, (2) el recorte central 3:4 de la cuadrícula
del perfil, también a 200 px, y (3) ese recorte a tamaño medio (360 px), para enseñársela a Nico al entregar.
Para un reel, saca antes el primer fotograma: ffmpeg -i reel.mp4 -frames:v 1 portada.jpg
"""
import sys
from PIL import Image, ImageDraw, ImageFont

src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else src.rsplit('.', 1)[0] + '_miniatura.png'
im = Image.open(src).convert('RGB')
w, h = im.size
# recorte 3:4 centrado (cuadrícula del perfil de Instagram): al reel 9:16 le quita arriba y abajo,
# al carrusel 4:5 le quita un poco a los lados
if w / h > 3 / 4:
    cw = round(h * 3 / 4); x0 = (w - cw) // 2
    crop = im.crop((x0, 0, x0 + cw, h))
else:
    ch = round(w * 4 / 3); y0 = (h - ch) // 2
    crop = im.crop((0, y0, w, y0 + ch))

def ancho(img, a):
    return img.resize((a, round(img.height * a / img.width)), Image.LANCZOS)

piezas = [(ancho(im, 200), 'Portada a 200 px'), (ancho(crop, 200), 'Cuadrícula 3:4 a 200 px'),
          (ancho(crop, 360), 'Cuadrícula 3:4 a 360 px')]
pad, cab = 24, 40
W = sum(p.width for p, _ in piezas) + pad * (len(piezas) + 1)
H = max(p.height for p, _ in piezas) + pad * 2 + cab
hoja = Image.new('RGB', (W, H), '#F1EAD6')
d = ImageDraw.Draw(hoja)
try:
    f = ImageFont.truetype('/home/user/videos-canal/reel_feedback/fonts/Poppins-SemiBold.ttf', 15)
except OSError:
    f = ImageFont.load_default()
x = pad
for p, txt in piezas:
    d.text((x, pad), txt, fill='#1B261F', font=f)
    hoja.paste(p, (x, pad + cab - 12))
    x += p.width + pad
hoja.save(out)
print(out)
