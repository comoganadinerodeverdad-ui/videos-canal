# -*- coding: utf-8 -*-
"""Escena 3D 3 del reel «Cinco minutos» (frase 3: «Y léeselo a tu hijo en voz alta.»).
Un libro cerrado sobre el suelo se abre solo y de sus páginas salen estrellas doradas que suben girando; al decir
«en voz alta» sale una segunda tanda más grande. 90 fotogramas a 30 fps (ABRE ≈ f10–28, VOZ ≈ f54).
Uso: python3 escena_libro.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from navidad import *
N = 90
sc = args(N)
luces_y_fondo()
M = mats_navidad()
suelo_madera(3.6)
guirnalda(z=3.4)
lib, bis = libro(M, (.0, 0, 0), 1.1, 1.5); lib.rotation_euler = (0, 0, a(4))
key(bis, 'rotation_euler', 1, 1, 0); key(bis, 'rotation_euler', 1, 10, 0); key(bis, 'rotation_euler', 1, 26, a(-182)); key(bis, 'rotation_euler', 1, 30, a(-176))
random.seed(7)
cols = ['oro_brillo', 'amarillo', 'crema', 'oro_brillo', 'brillo']
for i in range(18):
    f0 = 22 + i * 2 if i < 10 else 52 + (i - 10) * 1
    st = estrella(f'est{i}', .15 + .11 * random.random(), M[cols[i % len(cols)]], .04); st.rotation_mode = 'XYZ'
    x0, y0 = random.uniform(-.5, .5), random.uniform(-.4, .3)
    x1, z1 = x0 * 2.6 + random.uniform(-.4, .4), 2.2 + random.uniform(0, 1.6)
    oculto(st, f0)
    keyv(st, 'location', f0, (x0, y0, .2)); keyv(st, 'location', min(N, f0 + 40), (x1, y0 - .4, z1))
    keyv(st, 'scale', f0 + 1, (1, 1, 1)); keyv(st, 'scale', min(N, f0 + 34), (1, 1, 1)); keyv(st, 'scale', min(N + 6, f0 + 44), (.001, .001, .001))
    key(st, 'rotation_euler', 1, f0, 0); key(st, 'rotation_euler', 1, min(N, f0 + 40), a(random.choice([-1, 1]) * 300))
cam, obj = camara(40)
realismo(cam, obj, fstop=2.2)
keyv(cam, 'location', 1, (0, -4.6, 3.0)); keyv(cam, 'location', N, (0, -4.9, 2.6))
keyv(obj, 'location', 1, (0, 0, .8)); keyv(obj, 'location', N, (0, 0, 1.3))
renderizar()
