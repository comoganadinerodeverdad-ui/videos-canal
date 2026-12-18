# -*- coding: utf-8 -*-
"""Escena 3D 1 del reel «Llegan las notas» (frase 4: «Las dos frases se quedan cortas»).
El boletín de notas, de pie sobre la mesa. Dos bocadillos (menta = «Muy bien», coral = «¿Y por qué no un sobresaliente?»)
salen volando hacia él y se QUEDAN CORTOS: caen antes de llegar, rebotan y se tumban. 80 fotogramas a 30 fps.
Momento clave: CORTAS = 38/30 (cae el segundo bocadillo).
Uso: python3 escena_cortas.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from piezas import *
N = 80
sc = args(N)
luces_y_fondo()
M = materiales()
suelo_madera()
bol = empty('boletin', (1.0, .2, 0)); bol.rotation_mode = 'XYZ'; bol.rotation_euler = (0, 0, a(-14))
sello = boletin(M, bol)
# el boletín respira un poco y, al caer el segundo bocadillo, se queda quieto, serio
for f, rz in [(1, -14), (20, -12), (40, -15), (60, -13), (80, -14)]: key(bol, 'rotation_euler', 2, f, a(rz))
keyv(sello, 'scale', 40, (1, 1, 1)); keyv(sello, 'scale', 45, (1.25, 1.25, 1.25)); keyv(sello, 'scale', 52, (1, 1, 1))

def vuelo(o, f0, p0, pico, fl, pl, giro):
    oculto(o, f0); keyv(o, 'scale', f0 + 3, (1, 1, 1))
    keyv(o, 'location', f0, p0); keyv(o, 'location', f0 + (fl - f0) * .45, pico); keyv(o, 'location', fl, pl)
    x, y, z = pl
    keyv(o, 'location', fl + 5, (x + .12, y, z + .22)); keyv(o, 'location', fl + 9, (x + .18, y, z)); keyv(o, 'location', fl + 12, (x + .2, y, z + .05))
    keyv(o, 'location', fl + 14, (x + .21, y, z))
    key(o, 'rotation_euler', 1, f0, a(-30)); key(o, 'rotation_euler', 1, fl, a(giro)); key(o, 'rotation_euler', 1, fl + 9, a(giro * .4))
    key(o, 'rotation_euler', 1, fl + 14, a(giro * .25))
    # aplastón al tocar la mesa
    keyv(o, 'scale', fl - 1, (1, 1, 1)); keyv(o, 'scale', fl + 1, (1.12, 1.12, .82)); keyv(o, 'scale', fl + 4, (.96, .96, 1.06)); keyv(o, 'scale', fl + 7, (1, 1, 1))
    # polvillo
    for i in range(5):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.05, location=pl); s = bpy.context.object; s.data.materials.append(M['polvo'])
        an = a(-20 + i * 50); dx, dz = .45 * math.cos(an), .12 + .15 * abs(math.sin(an))
        keyv(s, 'location', fl, (x, y - .05, .05)); keyv(s, 'location', fl + 10, (x + dx, y - .15, dz))
        oculto(s, fl); keyv(s, 'scale', fl + 3, (1.2, 1.2, 1.2)); keyv(s, 'scale', fl + 12, (.001, .001, .001))

b1 = bocadillo('bocadillo_menta', M, 'menta'); b1.location = (-2.6, 0, 2.2)
b2 = bocadillo('bocadillo_coral', M, 'coral'); b2.location = (-2.6, 0, 2.2)
vuelo(b1, 5, (-2.4, -.1, 2.0), (-1.6, -.1, 2.25), 22, (-1.3, -.1, .26), -18)
vuelo(b2, 20, (-2.4, -.25, 2.1), (-.7, -.25, 2.45), 38, (-.25, -.25, .26), 14)
cam, obj = camara(30)
realismo(cam, obj, fstop=5)
keyv(cam, 'location', 1, (.1, -5.2, 2.5)); keyv(cam, 'location', N, (0, -4.7, 2.2))
keyv(obj, 'location', 1, (-.1, 0, .95)); keyv(obj, 'location', N, (0, 0, .85))
renderizar()
