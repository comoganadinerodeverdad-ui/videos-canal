# -*- coding: utf-8 -*-
"""Escena 3D 1 del reel «Me aburro» (frase 7: «Coge una caja de cartón y ¡ya es un cohete!»).
Una caja de cartón en el suelo de casa se agita, se abren sus solapas, sale una punta de cartulina, salen las aletas y
el ojo de buey, se agacha y da un salto con llama y estrellas: ya es un cohete. 120 fotogramas (4 s) a 30 fps.
Momento clave: COHETE = 76/30 (el salto con la llama).
Uso: python3 escena_caja.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
from cohete import *
N = 120
sc = args(N)
luces_y_fondo()
M = materiales()
suelo_madera()
raiz = empty('cohete')
bis, punta, aletas, ven, llama = caja_cohete(M, raiz)
for o in [raiz, punta, ven, llama] + bis + aletas: o.rotation_mode = 'XYZ'

# 1) la caja se agita (alguien dentro tiene una idea)
for f, rz, sx in [(1, 0, 1), (5, 4, 1.02), (9, -4, .98), (13, 2, 1.01), (17, 0, 1)]:
    key(raiz, 'rotation_euler', 2, f, a(rz)); keyv(raiz, 'scale', f, (sx, sx, 2 - sx))
# 2) se abren las solapas hacia fuera, una tras otra
for k, h in enumerate(bis):
    s = 16 + 3 * k
    key(h, 'rotation_euler', 0, s, 0); key(h, 'rotation_euler', 0, s + 9, a(240)); key(h, 'rotation_euler', 0, s + 13, a(266))
# 3) sale la punta de cartulina con rebote
oculto(punta, 32)
keyv(punta, 'location', 32, (0, 0, H - .5)); keyv(punta, 'scale', 33, (.4, .4, .4))
keyv(punta, 'location', 42, (0, 0, H + .25)); keyv(punta, 'scale', 42, (1.08, 1.08, 1.08))
keyv(punta, 'location', 48, (0, 0, H)); keyv(punta, 'scale', 48, (1, 1, 1))
# 4) aletas y 5) ojo de buey
for k, e in enumerate(aletas):
    s = 46 + 3 * k; oculto(e, s); keyv(e, 'scale', s + 5, (1.15, 1.15, 1.15)); keyv(e, 'scale', s + 8, (1, 1, 1))
oculto(ven, 58); keyv(ven, 'scale', 63, (1.25, 1.25, 1.25)); keyv(ven, 'scale', 67, (1, 1, 1))
# 6) se agacha, salta con llama y se queda flotando
keyv(raiz, 'scale', 66, (1, 1, 1)); keyv(raiz, 'scale', 72, (1.08, 1.08, .86)); keyv(raiz, 'scale', 78, (.95, .95, 1.08)); keyv(raiz, 'scale', 84, (1, 1, 1))
keyv(raiz, 'location', 72, (0, 0, 0)); keyv(raiz, 'location', 82, (0, 0, .75)); keyv(raiz, 'location', 92, (0, 0, .55))
keyv(raiz, 'location', 106, (0, 0, .7)); keyv(raiz, 'location', 120, (0, 0, .6))
key(raiz, 'rotation_euler', 2, 72, 0); key(raiz, 'rotation_euler', 2, 120, a(-28))
oculto(llama, 73)
for f in range(74, N + 1, 3):
    s = 1 + .18 * math.sin(f * 1.7) + .1 * math.sin(f * 3.1); keyv(llama, 'scale', f, (1 - .1 * math.sin(f * 2.3), 1 - .1 * math.sin(f * 2.3), s))
# 7) estrellas que salen disparadas
cols = ['amarillo', 'crema', 'amarillo', 'menta', 'amarillo', 'coral']
for i in range(6):
    an = a(30 + i * 60); st = estrella(f'chispa{i}', .17, M[cols[i]]); st.rotation_mode = 'XYZ'
    p0 = (0, -.2, .9); p1 = (1.7 * math.cos(an), -.6 + .5 * math.sin(an), 1.3 + 1.2 * math.sin(an))
    oculto(st, 75); keyv(st, 'location', 75, p0); keyv(st, 'scale', 78, (1, 1, 1)); keyv(st, 'location', 92, p1)
    keyv(st, 'scale', 108, (1, 1, 1)); keyv(st, 'scale', 116, (.001, .001, .001))
    key(st, 'rotation_euler', 1, 75, 0); key(st, 'rotation_euler', 1, 116, a(360 * (1 if i % 2 else -1)))

cam, obj = camara(40)
realismo(cam, obj, fstop=4)
keyv(cam, 'location', 1, (2.4, -6.4, 2.3)); keyv(cam, 'location', N, (1.5, -5.6, 2.0))
keyv(obj, 'location', 1, (0, 0, 1.25)); keyv(obj, 'location', 70, (0, 0, 1.45)); keyv(obj, 'location', N, (0, 0, 1.95))
renderizar()
