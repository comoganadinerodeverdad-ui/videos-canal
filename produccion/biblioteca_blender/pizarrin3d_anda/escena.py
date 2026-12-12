# -*- coding: utf-8 -*-
"""Prueba (12-dic): Pizarrín en 3D con Blender, andando de verdad (cadera y rodilla), balanceando los brazos.
Marco dorado, pizarra verde, ojos, mejillas y sonrisa como el Pizarrín de siempre; suelo de madera real (Poly Haven).
90 fotogramas (3 s). Uso: python3 pizarrin3d.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os, math
sys.path.insert(0, '/home/user/videos-canal/reel_feedback/blender')
from comun import *
N = 90
sc = args(N)
luces_y_fondo(sombra=False)
hdri_luz('art_studio_1k', 0.55)

def pieza(tipo, tam, loc, material, padre=None, rot=(0, 0, 0)):
    """Crea una pieza en coordenadas LOCALES de su padre (sin hornear la posición)."""
    if tipo == 'caja': bpy.ops.mesh.primitive_cube_add(size=1)
    elif tipo == 'esfera': bpy.ops.mesh.primitive_uv_sphere_add(radius=.5, segments=32, ring_count=16)
    elif tipo == 'cil': bpy.ops.mesh.primitive_cylinder_add(radius=.5, depth=1, vertices=24)
    o = bpy.context.object; o.scale = tam
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if tipo == 'caja':
        md = o.modifiers.new('b', 'BEVEL'); md.width = .035; md.segments = 3
    if tipo != 'caja': bpy.ops.object.shade_smooth()
    o.data.materials.append(material); o.location = loc; o.rotation_euler = rot
    if padre: o.parent = padre
    return o

def vacio(nombre, loc, padre=None):
    e = empty(nombre, loc)
    if padre: e.parent = padre
    return e

ORO = mat_real('marco', '#C4A470', 'madera', .45); VERDE = mat_real('pizarra', '#2F4A3C', 'carton', .8)
OSC = mat('oscuro', '#1B261F', .5); CREMA = mat('crema', '#F1EAD6', .5); CORAL = mat_real('coral', '#E5836F', 'plastico', .5)
TIZA = mat('tiza', '#F1EAD6', .9); MEJ = mat('mejilla', '#E5836F', .7)

raiz = vacio('raiz', (0, 0, 0))
cuerpo = vacio('cuerpo', (0, 0, 0), raiz)
# pizarra: marco, panel verde, repisa de tiza
pieza('caja', (2.0, .2, 1.86), (0, 0, 1.79), ORO, cuerpo)
pieza('caja', (1.66, .04, 1.52), (0, -.1, 1.8), VERDE, cuerpo)
pieza('caja', (1.7, .2, .1), (0, -.14, .9), ORO, cuerpo)
pieza('caja', (.22, .05, .05), (.45, -.24, .97), TIZA, cuerpo)
# cara
for sx in (-1, 1):
    pieza('esfera', (.42, .14, .5), (sx * .3, -.13, 1.96), CREMA, cuerpo)
    pieza('esfera', (.19, .08, .19), (sx * .3, -.2, 1.92), OSC, cuerpo)
    pieza('esfera', (.05, .02, .05), (sx * .3 + .04, -.245, 1.97), CREMA, cuerpo)
    pieza('cil', (.2, .2, .01), (sx * .5, -.125, 1.55), MEJ, cuerpo, rot=(a(90), 0, 0))
cv = bpy.data.curves.new('sonrisa', 'CURVE'); cv.dimensions = '3D'; cv.bevel_depth = .03; cv.bevel_resolution = 4
sp = cv.splines.new('BEZIER'); sp.bezier_points.add(2)
for p, (x, z) in zip(sp.bezier_points, [(-.2, 1.5), (0, 1.36), (.2, 1.5)]):
    p.co = (x, -.13, z); p.handle_left_type = p.handle_right_type = 'AUTO'
son = bpy.data.objects.new('sonrisa', cv); bpy.context.collection.objects.link(son); son.data.materials.append(CREMA); son.parent = cuerpo
# piernas: cadera -> muslo -> rodilla -> espinilla -> pie (coral)
piernas = []
for sx in (-1, 1):
    cad = vacio(f'cadera{sx}', (sx * .34, 0, .86), cuerpo)
    pieza('cil', (.1, .1, .4), (0, 0, -.2), OSC, cad)
    rod = vacio(f'rodilla{sx}', (0, 0, -.4), cad)
    pieza('esfera', (.12, .12, .12), (0, 0, 0), OSC, rod)
    pieza('cil', (.1, .1, .38), (0, 0, -.19), OSC, rod)
    pieza('esfera', (.3, .44, .2), (0, -.1, -.42), CORAL, rod)
    piernas.append((cad, rod))
# brazos: hombro -> brazo -> mano crema
brazos = []
for sx in (-1, 1):
    hom = vacio(f'hombro{sx}', (sx * 1.0, 0, 1.95), cuerpo)
    pieza('cil', (.09, .09, .62), (sx * .12, 0, -.3), OSC, hom, rot=(0, a(-sx * 20), 0))
    pieza('esfera', (.24, .24, .24), (sx * .22, 0, -.62), CREMA, hom)
    brazos.append(hom)
# suelo de madera
suelo = bpy.data.meshes.new('suelo'); bpy.ops.mesh.primitive_plane_add(size=1); s = bpy.context.object
s.scale = (9, 3.2, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); s.location = (0, .2, 0)
s.data.materials.append(mat_ph('suelo', 'oak_veneer_01', 2.5))
# andar: 2,6 pasos por segundo, de la izquierda hacia el centro, girado 3/4 hacia la cámara
P = 30 / 1.3
raiz.rotation_euler = (0, 0, a(35))   # mira hacia donde anda (derecha y hacia la cámara)
for f in range(1, N + 1):
    t = (f - 1) / N; ph = 2 * math.pi * (f - 1) / P
    anda = 1.0 if f < 74 else max(0.0, 1 - (f - 74) / 10)
    raiz.location = (-2.0 + 2.1 * min(1, t / .82), .5 - .8 * min(1, t / .82), 0); raiz.keyframe_insert('location', frame=f)
    cuerpo.location = (0, 0, .07 * abs(math.sin(ph)) * anda); cuerpo.rotation_euler = (a(3) * anda, a(3 * math.sin(ph)) * anda, 0)
    cuerpo.keyframe_insert('location', frame=f); cuerpo.keyframe_insert('rotation_euler', frame=f)
    for i, (cad, rod) in enumerate(piernas):
        q = ph + i * math.pi
        cad.rotation_euler = (a(-30 * math.sin(q)) * anda, 0, 0)
        rod.rotation_euler = (a(45 * max(0, math.sin(q + 1.6))) * anda, 0, 0)
        cad.keyframe_insert('rotation_euler', frame=f); rod.keyframe_insert('rotation_euler', frame=f)
    for i, hom in enumerate(brazos):
        q = ph + i * math.pi
        hom.rotation_euler = (a(28 * math.sin(q)) * anda, 0, 0); hom.keyframe_insert('rotation_euler', frame=f)
cam, obj = camara(50)
cam.location = (.1, -7.0, 2.2); obj.location = (-.2, 0, 1.3)
realismo(cam, obj, fstop=4.5, luz=.45)
renderizar()
