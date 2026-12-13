# -*- coding: utf-8 -*-
"""Control de calidad de las fichas (guía general + retos). Uso: python3 revisar.py <carpeta_con_pdfs> [salida.jpg]
- Cuenta hojas: guía general = 2, reto o experimento = 7.
- Busca rosa o coral (prohibido en los descargables: norma de Nico, 11-dic).
- Comprueba que cada hoja tiene el pie verde y el círculo NV dorado abajo a la derecha.
- Hace la hoja de contactos (todas las hojas a 60 ppp) para mirarla entera antes de entregar."""
import sys, glob, os, subprocess, tempfile
from PIL import Image
D = sys.argv[1]; SAL = sys.argv[2] if len(sys.argv) > 2 else os.path.join(D, 'hoja_contactos.jpg')
pdfs = sorted(glob.glob(os.path.join(D, '*.pdf')), key=lambda p: ('guia-general' not in p, p))
mal = 0; filas = []
for pdf in pdfs:
    n = os.path.basename(pdf)[:-4]
    tmp = tempfile.mkdtemp()
    subprocess.run(['pdftoppm', '-r', '60', '-png', pdf, os.path.join(tmp, 'h')], check=True)
    hojas = [Image.open(f).convert('RGB') for f in sorted(glob.glob(os.path.join(tmp, 'h-*.png')))]
    esperado = 2 if 'guia-general' in n else 7
    avisos = []
    if len(hojas) != esperado: avisos.append(f'{len(hojas)} hojas (deberían ser {esperado})')
    for i, im in enumerate(hojas, 1):
        w, h = im.size; px = im.load()
        rosa = sum(1 for x in range(0, w, 2) for y in range(0, h, 2)
                   if (lambda r, g, b: r > 200 and 90 < g < 175 and 80 < b < 170 and r - g > 55)(*px[x, y]))
        if rosa > 30: avisos.append(f'hoja {i}: {rosa} píxeles rosa/coral')
        r, g, b = px[w // 2, h - 8]
        if not (abs(r - 0x2D) < 25 and abs(g - 0x3E) < 25 and abs(b - 0x36) < 25): avisos.append(f'hoja {i}: sin pie verde')
        dor = sum(1 for x in range(w - 60, w - 10) for y in range(h - 26, h) if abs(px[x, y][0] - 0xC4) < 30 and abs(px[x, y][1] - 0xA4) < 30 and abs(px[x, y][2] - 0x70) < 35)
        if dor < 15: avisos.append(f'hoja {i}: no se ve el círculo NV')
    print(('OK   ' if not avisos else 'MAL  ') + n + (': ' + '; '.join(avisos) if avisos else f' ({len(hojas)} hojas)'))
    mal += bool(avisos); filas.append(hojas)
if filas:
    w, h = filas[0][0].size; cols = max(len(f) for f in filas)
    c = Image.new('RGB', (cols * (w + 6), len(filas) * (h + 6)), 'white')
    for j, f in enumerate(filas):
        for i, im in enumerate(f): c.paste(im.resize((w, h)), (i * (w + 6), j * (h + 6)))
    c.save(SAL, quality=82); print('hoja de contactos:', SAL)
sys.exit(1 if mal else 0)
