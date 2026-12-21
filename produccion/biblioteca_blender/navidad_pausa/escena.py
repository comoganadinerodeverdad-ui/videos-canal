# -*- coding: utf-8 -*-
"""Escena 3D 2 del reel «Cinco minutos» (frase 9: «Y para en lo mejor. Mañana seguimos.»).
El reloj de arena va por la mitad; al decir «para» se tumba de lado y la arena deja de caer. Al decir «Mañana seguimos»,
el libro abierto de al lado se cierra con la cinta roja de punto de lectura asomando.
96 fotogramas a 30 fps (PARA ≈ f16, MANANA ≈ f48). Uso: python3 escena_pausa.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from navidad import *
N = 96
sc = args(N)
luces_y_fondo()
M = mats_navidad()
suelo_madera(3.8)
guirnalda(z=3.3)
raiz, pa, pb, ch = reloj_arena(M, (-.8, .9, 0))
arena(pa, pb, ch, 1, .55, .62, True); arena(pa, pb, ch, 14, .5, .66, True); arena(pa, pb, ch, 17, .5, .66, False); arena(pa, pb, ch, N, .5, .66, False)
# se tumba hacia la izquierda sobre el canto de la base: se levanta un poco y gira 90°
key(raiz, 'rotation_euler', 1, 14, 0); key(raiz, 'rotation_euler', 1, 26, a(90)); key(raiz, 'rotation_euler', 1, 30, a(86)); key(raiz, 'rotation_euler', 1, 34, a(90))
keyv(raiz, 'location', 14, (-.8, .9, 0)); keyv(raiz, 'location', 26, (-1.1, .9, .56)); keyv(raiz, 'location', N, (-1.1, .9, .56))
# libro abierto a la derecha que se cierra
lib, bis = libro(M, (.05, -.9, 0), .85, 1.15); lib.rotation_euler = (0, 0, a(-8))
key(bis, 'rotation_euler', 1, 1, a(-176)); key(bis, 'rotation_euler', 1, 44, a(-176)); key(bis, 'rotation_euler', 1, 56, a(-4)); key(bis, 'rotation_euler', 1, 60, 0)
cam, obj = camara(40)
realismo(cam, obj, fstop=2.2)
keyv(cam, 'location', 1, (-.1, -6.2, 2.7)); keyv(cam, 'location', N, (0, -5.6, 2.4))
keyv(obj, 'location', 1, (-.15, 0, 1.0)); keyv(obj, 'location', N, (-.05, 0, .9))
renderizar()
