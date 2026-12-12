# -*- coding: utf-8 -*-
"""Escena 3D 2 del reel «Cómo funciona mi web» (frases 6-7: «…pulsa Añadir a pantalla de inicio» / «Y ya la tienes
como una app»). Un móvil sube y se endereza, se enciende su pantalla de inicio (iconos de colores de la marca, sin
texto) y el icono NV (logo real del perfil) entra volando y aterriza en su hueco con un rebote. 150 fotogramas (5 s).
Uso: python3 escena_movil.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
N = 150
sc = args(N)
AQUI = os.path.dirname(os.path.abspath(__file__))
M_body = mat('cuerpo', '#1B261F', 0.28, 0.3); M_gold = mat('dorado', '#C4A470', 0.3, 0.85)
# pantalla: emisiva, se enciende
M_scr = mat('pantalla', '#243229', 0.4)
pb = M_scr.node_tree.nodes['Principled BSDF']; pb.inputs['Emission Color'].default_value = hexc('#2D3E36')
PW, PH = 1.62, 3.3
movil = empty('movil', (0, 0, 0))
box('carcasa', (PW, 0.17, PH), (0, 0, PH / 2), M_body, parent=movil, bevel=0.16, seg=6)
box('marco', (PW + 0.02, 0.12, PH + 0.02), (0, 0, PH / 2), M_gold, parent=movil, bevel=0.17, seg=6)
box('pantalla', (PW - 0.12, 0.01, PH - 0.12), (0, -0.088, PH / 2), M_scr, parent=movil, bevel=0)
box('isla', (0.34, 0.012, 0.08), (0, -0.095, PH - 0.2), mat('isla', '#0E1511', 0.3), parent=movil, bevel=0.03)
# iconos: rejilla 4x4 + dock de 4; hueco en (fila 2, col 1) para el NV
cols = ['#8FCFAE', '#8DBBD6', '#F0CD5A', '#E5836F', '#F1EAD6', '#C4A470']
iconos = []; S = 0.26; gx = [-0.54, -0.18, 0.18, 0.54]; gz = [2.75, 2.35, 1.95, 1.55]
HUECO = (gx[1], gz[2])
import random; random.seed(7)
def icono(name, x, z, c):
    e = empty(name, (x, -0.098, z)); e.parent = movil
    m = mat(name, c, 0.5, 0, 0); n = m.node_tree.nodes['Principled BSDF']; n.inputs['Emission Color'].default_value = hexc(c)
    box(name + 'b', (S, 0.03, S), (0, 0, 0), m, parent=e, bevel=0.07, seg=4)
    return e, n
k = 0
for z in gz:
    for x in gx:
        if (x, z) == HUECO: continue
        iconos.append(icono(f'ic{k}', x, z, cols[k % 6])); k += 1
for j, x in enumerate(gx):
    iconos.append(icono(f'dock{j}', x, 0.42, cols[(j + 2) % 6]))
box('dock', (PW - 0.3, 0.008, 0.42), (0, -0.094, 0.42), mat('dockm', '#3B5046', 0.5), parent=movil, bevel=0.1)
# encendido de pantalla e iconos (fotogramas 22-34), en cascada
pb.inputs['Emission Strength'].default_value = 0; pb.inputs['Emission Strength'].keyframe_insert('default_value', frame=22)
pb.inputs['Emission Strength'].default_value = 1.0; pb.inputs['Emission Strength'].keyframe_insert('default_value', frame=30)
for i, (e, n) in enumerate(iconos):
    f = 24 + i // 3
    n.inputs['Emission Strength'].default_value = 0; n.inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
    n.inputs['Emission Strength'].default_value = 0.35; n.inputs['Emission Strength'].keyframe_insert('default_value', frame=f + 5)
    keyv(e, 'scale', f, (0.01, 1, 0.01)); keyv(e, 'scale', f + 5, (1.15, 1, 1.15)); keyv(e, 'scale', f + 8, (1, 1, 1))
    # al aterrizar el NV, los iconos hacen una onda
    d = math.hypot(e.location.x - HUECO[0], e.location.z - HUECO[1]); g = 92 + int(d * 6)
    keyv(e, 'scale', g, (1, 1, 1)); keyv(e, 'scale', g + 4, (1.14, 1, 1.14)); keyv(e, 'scale', g + 9, (1, 1, 1))
# icono NV: logo real sobre una ficha dorada redondeada
nv = empty('nv')
box('nv_base', (0.3, 0.04, 0.3), (0, 0.012, 0), mat('nvb', '#F1EAD6', 0.5), parent=nv, bevel=0.08, seg=4)
bpy.ops.mesh.primitive_plane_add(size=0.29, location=(0, -0.012, 0)); lp = bpy.context.object
lp.rotation_euler = (a(90), 0, 0); lp.data.materials.append(mat_imagen('logo', os.path.join(AQUI, 'logo_nv.png'), emit=0.25)); lp.parent = nv
# vuelo: desde delante de la cámara, en arco, girando, hasta el hueco
hx, hz = HUECO
keyv(nv, 'location', 44, (0.75, -2.6, 2.85)); keyv(nv, 'scale', 44, (2.4, 2.4, 2.4)); keyv(nv, 'rotation_euler', 44, (a(20), a(-200), a(-30)))
keyv(nv, 'location', 66, (0.6, -1.4, 2.6)); keyv(nv, 'scale', 66, (1.7, 1.7, 1.7))
keyv(nv, 'location', 84, (hx, -0.115, hz)); keyv(nv, 'scale', 84, (0.92, 0.92, 0.92)); keyv(nv, 'rotation_euler', 84, (0, 0, 0))
keyv(nv, 'scale', 88, (1.3, 1.3, 1.3)); keyv(nv, 'scale', 93, (0.94, 0.94, 0.94)); keyv(nv, 'scale', 98, (1.04, 1.04, 1.04)); keyv(nv, 'scale', 104, (1, 1, 1))
keyv(nv, 'location', 88, (hx, -0.16, hz)); keyv(nv, 'location', 104, (hx, -0.115, hz))
nv.parent = movil
nv.hide_render = True; nv.keyframe_insert('hide_render', frame=43); nv.hide_render = False; nv.keyframe_insert('hide_render', frame=44)
# móvil: sube girado y se endereza con rebote; luego balanceo suave
keyv(movil, 'location', 1, (0, 0, -4.2)); keyv(movil, 'rotation_euler', 1, (a(-28), 0, a(38)))
keyv(movil, 'location', 22, (0, 0, 0.25)); keyv(movil, 'rotation_euler', 22, (a(4), 0, a(-6)))
keyv(movil, 'location', 30, (0, 0, 0.12)); keyv(movil, 'rotation_euler', 30, (0, 0, a(2)))
keyv(movil, 'rotation_euler', 84, (0, 0, a(-3))); keyv(movil, 'rotation_euler', 92, (a(-5), 0, a(-1)))
keyv(movil, 'rotation_euler', 150, (a(2), 0, a(10)))
keyv(movil, 'location', 150, (0, 0, 0.3))
luces_y_fondo(sombra=False)
cam, obj = camara(50)
keyv(cam, 'location', 1, (-1.0, -9.0, 2.5)); keyv(cam, 'location', 84, (-0.3, -8.0, 2.2)); keyv(cam, 'location', 150, (0.5, -6.6, 2.1))
keyv(obj, 'location', 1, (0, 0, 1.9)); keyv(obj, 'location', 150, (0, 0, 1.9))
renderizar()
