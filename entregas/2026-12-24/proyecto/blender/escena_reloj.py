# -*- coding: utf-8 -*-
"""Escena 3D 1 del reel «Cinco minutos» (frase 1: «Esta Navidad solo te pido cinco minutos.», bajo la portada).
Un reloj de arena de madera recién puesto en el suelo se balancea, se asienta y empieza a caer la arena. Detrás, una
guirnalda de luces de Navidad desenfocada. El reloj queda en la mitad de abajo del encuadre (arriba va la tarjeta).
96 fotogramas a 30 fps. Uso: python3 escena_reloj.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from navidad import *
N = 96
sc = args(N)
luces_y_fondo()
M = mats_navidad()
suelo_madera(3.6)
guirnalda()
raiz, pa, pb, ch = reloj_arena(M, (0, 0, 0))
# balanceo al ponerlo (sobre el canto de la base), cada vez menor
for f in range(1, 31, 2):
    key(raiz, 'rotation_euler', 1, f, a(9 * math.exp(-f / 9) * math.cos(f * .55)))
key(raiz, 'rotation_euler', 1, 32, 0)
# arena: llena arriba; empieza a caer en el fotograma 10
arena(pa, pb, ch, 1, 1.0, .02, False); arena(pa, pb, ch, 9, 1.0, .02, False)
arena(pa, pb, ch, 11, .98, .05, True); arena(pa, pb, ch, N, .72, .38, True)
# libros apilados al lado (es un ratito de lectura)
for k, (c, dx, dz, r) in enumerate([('tapa', 0, 0, 8), ('coral', .05, .13, -4), ('azul', -.03, .25, 12)]):
    box(f'lib{k}', (.95, 1.3, .12), (1.45 + dx, .2, .065 + dz), M[c], bevel=.02).rotation_euler = (0, 0, a(r))
cam, obj = camara(40)
realismo(cam, obj, fstop=2.2)
keyv(cam, 'location', 1, (.25, -5.6, 1.9)); keyv(cam, 'location', N, (.1, -5.0, 1.7))
keyv(obj, 'location', 1, (.3, 0, 2.15)); keyv(obj, 'location', N, (.25, 0, 2.05))
renderizar()
