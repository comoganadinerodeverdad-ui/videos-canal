# -*- coding: utf-8 -*-
"""Escena 3D 1 del reel «Cómo funciona mi web» (frase 2: «Fichas para el aula, listas para descargar e imprimir»).
Caen cinco fichas (cabecera con los colores de las materias y renglones, sin texto) y se apilan con un rebote;
después baja una flecha dorada que «descarga» sobre el montón. 120 fotogramas (4 s) a 30 fps.
Uso: python3 escena_fichas.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
import comun
N = 120
sc = args(N)
M_cream = mat('crema', '#F1EAD6', 0.8); M_ink = mat('tinta', '#1B261F', 0.7); M_gold = mat('dorado', '#C4A470', 0.3, 0.85)
M_lin = mat('renglon', '#9FB0A6', 0.8)
cols = ['#8FCFAE', '#8DBBD6', '#F0CD5A', '#E5836F', '#8FCFAE']
W, L = 2.1, 2.97
fichas = []
off = [(0.0, 0.0, 0), (0.12, -0.08, 6), (-0.1, 0.06, -5), (0.07, 0.1, 3), (-0.04, -0.05, -2)]
for i, c in enumerate(cols):
    e = empty(f'ficha{i}')
    box(f'hoja{i}', (W, L, 0.02), (0, 0, 0), M_cream, parent=e, bevel=0.004, seg=1)
    box(f'cab{i}', (W - 0.24, 0.42, 0.012), (0, L / 2 - 0.4, 0.014), mat(f'c{i}', c, 0.6), parent=e, bevel=0.01)
    for k in range(5):
        lw = (W - 0.5) * (0.55 if k == 4 else 1)
        box(f'r{i}_{k}', (lw, 0.06, 0.006), (-(W - 0.5 - lw) / 2, L / 2 - 0.95 - k * 0.34, 0.011), M_lin, parent=e, bevel=0)
    # dibujito: círculo de color (como una ilustración de ficha)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.012, location=(0.55, -L / 2 + 0.5, 0.012)); d = bpy.context.object
    d.data.materials.append(mat(f'd{i}', cols[(i + 2) % 5], 0.6)); d.parent = e
    fichas.append(e)
# caída escalonada con rebote
for i, e in enumerate(fichas):
    s = 4 + i * 9; zf = 0.012 + i * 0.024; ox, oy, rz = off[i]
    keyv(e, 'location', s, (ox - 1.5 + i * 0.7, oy + 1.0, 7.5)); keyv(e, 'rotation_euler', s, (a(-35 + 12 * i), a(25 - 10 * i), a(rz - 40)))
    keyv(e, 'location', s + 15, (ox, oy, zf)); keyv(e, 'rotation_euler', s + 15, (0, 0, a(rz)))
    keyv(e, 'location', s + 19, (ox, oy, zf + 0.12)); keyv(e, 'location', s + 23, (ox, oy, zf))
    e.hide_render = True; e.keyframe_insert('hide_render', frame=s - 1); e.hide_render = False; e.keyframe_insert('hide_render', frame=s)
# flecha dorada de descarga (de pie, mirando a cámara)
fl = empty('flecha', (0, -0.3, 9))
box('asta', (0.34, 0.18, 0.9), (0, 0, 0.45), M_gold, parent=fl, bevel=0.06)
import bmesh
me = bpy.data.meshes.new('punta'); bm = bmesh.new()
vs = [bm.verts.new(v) for v in ((-0.62, 0, 0.02), (0.62, 0, 0.02), (0, 0, -0.72))]
bm.faces.new(vs); bm.to_mesh(me); bm.free()
pt = bpy.data.objects.new('punta', me); bpy.context.collection.objects.link(pt); pt.parent = fl
so = pt.modifiers.new('s', 'SOLIDIFY'); so.thickness = 0.18; so.offset = 0
bv = pt.modifiers.new('b', 'BEVEL'); bv.width = 0.04; bv.segments = 3; bv.limit_method = 'ANGLE'
pt.data.materials.append(M_gold)
keyv(fl, 'location', 58, (0, -0.3, 9)); keyv(fl, 'location', 74, (0, -0.3, 1.5)); keyv(fl, 'location', 80, (0, -0.3, 2.1))
keyv(fl, 'location', 90, (0, -0.3, 1.9))
keyv(fl, 'location', 98, (0, -0.3, 1.05)); keyv(fl, 'location', 104, (0, -0.3, 1.9))
keyv(fl, 'location', 110, (0, -0.3, 1.05)); keyv(fl, 'location', 120, (0, -0.3, 1.8))
keyv(fl, 'rotation_euler', 58, (0, 0, a(-90))); keyv(fl, 'rotation_euler', 80, (0, 0, a(8))); keyv(fl, 'rotation_euler', 120, (0, 0, a(-6)))
# el montón «recibe» cada toque de la flecha
pila = empty('pila')
for e in fichas: e.parent = pila
for f, s in ((96, 1.0), (99, 0.9), (103, 1.0), (108, 1.0), (111, 0.9), (115, 1.0)):
    keyv(pila, 'scale', f, (1 + (1 - s) * 0.6, 1 + (1 - s) * 0.6, s))
luces_y_fondo()
cam, obj = camara(50)
for f, ang, r, h in ((1, -18, 8.4, 6.4), (60, -6, 7.8, 5.9), (120, 8, 7.0, 5.3)):
    cam.location = (math.sin(a(ang)) * r, -math.cos(a(ang)) * r, h); cam.keyframe_insert('location', frame=f)
keyv(obj, 'location', 1, (0, 0, 1.2)); keyv(obj, 'location', 120, (0, 0, 1.0))
renderizar()
