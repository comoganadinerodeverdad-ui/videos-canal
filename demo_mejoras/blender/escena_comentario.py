# -*- coding: utf-8 -*-
"""Escena 3D de la demo de mejoras (12-dic): «devuelve un trabajo con un solo comentario, sin nota».
Cuaderno abierto sobre una mesa de madera real (Poly Haven); el círculo rojo de la nota se levanta y sale volando,
y un pósit coral cae girando y se posa en la página; después rueda un lápiz dorado. Sin texto. 90 fotogramas (3 s).
Momento clave: fotograma 46 (el pósit se posa). Uso: python3 escena_comentario.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
N = 90
sc = args(N)
luces_y_fondo(sombra=False)
hdri_luz('art_studio_1k', 0.55)
M_mesa = mat_ph('mesa', 'oak_veneer_01', 1.2)
M_pap = mat_real('papel', '#F1EAD6', 'papel'); M_lin = mat('renglon', '#9FB0A6', .8)
M_tapa = mat_ph('tapa', 'brown_leather', 1, '#8DBBD6', .75)
M_pos = mat_real('posit', '#E5836F', 'papel', .7); M_rojo = mat('rojo', '#D9453B', .45)
M_oro = mat('oro', '#C4A470', .3, .85); M_tinta = mat('tinta', '#1B261F', .5); M_lap = mat_real('lapiz', '#F0CD5A', 'plastico', .45)

# mesa (tablero con canto) — más allá se ve el fondo verde de la marca
box('mesa', (3.4, 2.6, .12), (0, .2, -.06), M_mesa, bevel=.02)
# cuaderno abierto: tapa azul y dos páginas con renglones
box('tapa', (2.06, 1.42, .03), (0, 0, .015), M_tapa, bevel=.01)
for sx in (-1, 1):
    box(f'pag{sx}', (.98, 1.34, .025), (sx * .5, 0, .042), M_pap, bevel=.006)
    for k in range(8):
        box(f'r{sx}{k}', (.78, .008, .002), (sx * .5, -.5 + k * .13, .056), M_lin, bevel=0)
box('lomo', (.03, 1.36, .02), (0, 0, .05), M_tinta, bevel=0)
# círculo rojo de la nota sobre la página derecha
bpy.ops.mesh.primitive_torus_add(major_radius=.2, minor_radius=.03, location=(.5, .25, .07)); nota = bpy.context.object
nota.data.materials.append(M_rojo)
keyv(nota, 'location', 1, (.5, .25, .07)); keyv(nota, 'location', 10, (.5, .25, .09))
keyv(nota, 'location', 30, (1.6, .9, 1.6)); keyv(nota, 'rotation_euler', 10, (0, 0, 0)); keyv(nota, 'rotation_euler', 30, (a(70), a(40), a(120)))
keyv(nota, 'scale', 24, (1, 1, 1)); keyv(nota, 'scale', 32, (.01, .01, .01))
# pósit coral que cae girando y se posa (rebote pequeño)
pos = box('posit', (.5, .5, .012), (0, 0, 0), M_pos, bevel=.004)   # box() hornea la posición: animar desde el origen
for k, (lx, ly, w) in enumerate([(-.06, .12, .32), (-.03, .02, .38), (-.08, -.08, .26)]):
    box(f'trazo{k}', (w, .022, .004), (lx, ly, .008), M_tinta, parent=pos, bevel=0)   # «comentario» escrito, sin letras
for f, z, rz, rx in [(14, 2.2, a(-80), a(30)), (40, .085, a(-8), a(-4)), (43, .14, a(-6), a(3)), (46, .068, a(-7), 0), (90, .068, a(-7), 0)]:
    keyv(pos, 'location', f, (.5, .05, z)); keyv(pos, 'rotation_euler', f, (rx, 0, rz))
# lápiz dorado que entra rodando
bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=.04, depth=.9, location=(0, 0, 0)); lap = bpy.context.object
lap.data.materials.append(M_lap)
bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=.04, depth=.12, location=(0, 0, .51)); pu = bpy.context.object
pu.data.materials.append(M_oro); pu.parent = lap
for f, x, r in [(1, -1.8, 0), (50, -1.8, 0), (80, .05, a(-720)), (90, .1, a(-740))]:
    keyv(lap, 'location', f, (x, -.88, .04)); keyv(lap, 'rotation_euler', f, (a(90), r, a(90)))
cam, obj = camara(46)
obj.location = (.35, 0, .05)
keyv(cam, 'location', 1, (.35, -2.5, 2.9)); keyv(cam, 'location', N, (.35, -2.1, 2.45))
realismo(cam, obj, fstop=3.5, luz=0.45)
renderizar()
