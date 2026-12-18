# -*- coding: utf-8 -*-
"""Piezas comunes de las escenas 3D del reel «Llegan las notas» (20-dic): materiales de la marca, prismas, suelo de
madera real (Poly Haven), boletín de notas con sello rojo y bocadillos 3D."""
from comun import *
import bmesh

def materiales():
    return dict(
        crema=mat_real('crema', '#F1EAD6', 'papel'), oro=mat_real('oro', '#C4A470', 'papel', rough=.5),
        linea=mat('linea', '#B8B09A', .7), rojo=mat_real('rojo', '#D9453B', 'papel', rough=.45),
        menta=mat_real('menta', '#8FCFAE', 'plastico', rough=.45), coral=mat_real('coral', '#E5836F', 'plastico', rough=.45),
        amarillo=mat_real('amarillo', '#F0CD5A', 'plastico', rough=.45), azul=mat_real('azul', '#8DBBD6', 'plastico', rough=.45),
        oscuro=mat('oscuro', '#1B261F', .5), madera=mat_ph('madera', 'oak_veneer_01', 1.2),
        brillo=mat('brillo', '#F0CD5A', .4, 0, 2.0), polvo=mat('polvo', '#F1EAD6', .9))

def prisma(nombre, pts2d, grosor, material, plano='xz'):
    me = bpy.data.meshes.new(nombre); bm = bmesh.new()
    vs = [bm.verts.new((p[0], 0, p[1]) if plano == 'xz' else (p[0], p[1], 0)) for p in pts2d]
    bm.faces.new(vs); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nombre, me); bpy.context.collection.objects.link(o)
    s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = grosor; s.offset = 0
    b = o.modifiers.new('b', 'BEVEL'); b.width = .01; b.segments = 2
    o.data.materials.append(material); return o

def estrella(nombre, r, material, grosor=.05):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * .45; an = math.pi / 2 + k * math.pi / 5
        pts.append((rr * math.cos(an), rr * math.sin(an)))
    return prisma(nombre, pts, grosor, material, 'xz')

def suelo_madera(radio=3.2):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radio, depth=.06, location=(0, 0, -.03)); s = bpy.context.object
    s.data.materials.append(mat_ph('suelo', 'laminate_floor', 1.6)); return s

def oculto(obj, f_on):
    keyv(obj, 'scale', 1, (.001, .001, .001)); keyv(obj, 'scale', f_on, (.001, .001, .001))

def cilindro(nombre, r, h, loc, material, padre=None, rot=(a(90), 0, 0), v=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot); o = bpy.context.object
    o.name = nombre; o.data.materials.append(material); bpy.ops.object.shade_smooth()
    md = o.modifiers.new('b', 'BEVEL'); md.width = .008; md.segments = 2
    if padre: o.parent = padre
    return o

def boletin(M, padre, w=1.0, h=1.4):
    """Boletín de notas de pie: cartulina crema con cabecera dorada, renglones y el sello rojo de la nota (sin letras)."""
    t = .04
    box('bol_cuerpo', (w, t, h), (0, 0, h / 2), M['crema'], padre, .012)
    box('bol_cab', (w - .02, t + .01, .2), (0, -.002, h - .12), M['oro'], padre, .01)
    for k in range(5):
        lw = [.62, .5, .66, .44, .58][k]
        box(f'bol_l{k}', (lw, .012, .045), (-w / 2 + .1 + lw / 2, -t / 2 - .004, h - .42 - k * .16), M['linea'], padre, .006)
    sello = empty('sello', (w / 2 - .24, -t / 2 - .02, h - .5)); sello.parent = padre; sello.rotation_mode = 'XYZ'
    cilindro('sello_disco', .17, .02, (0, 0, 0), M['crema'], sello)
    bpy.ops.mesh.primitive_torus_add(major_radius=.17, minor_radius=.028, location=(0, 0, 0), rotation=(a(90), 0, 0)); r = bpy.context.object
    r.data.materials.append(M['rojo']); r.parent = sello; bpy.ops.object.shade_smooth()
    # apoyo trasero (atril)
    box('bol_atril', (.06, .5, .9), (0, .25, .45), M['madera'], padre, .01).rotation_euler = (a(-28), 0, 0)
    return sello

def bocadillo(nombre, M, color, padre=None, w=.78, h=.52, d=.22):
    raiz = empty(nombre); raiz.rotation_mode = 'XYZ'
    if padre: raiz.parent = padre
    box(nombre + '_c', (w, d, h), (0, 0, 0), M[color], raiz, .12, 6)
    cola = prisma(nombre + '_cola', [(-.18, -h / 2 + .04), (.02, -h / 2 + .04), (-.22, -h / 2 - .2)], d * .8, M[color]); cola.parent = raiz
    for i in range(3):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.055, location=(-.19 + .19 * i, -d / 2 - .015, .0)); s = bpy.context.object
        s.data.materials.append(M['oscuro']); s.parent = raiz; bpy.ops.object.shade_smooth()
    return raiz
