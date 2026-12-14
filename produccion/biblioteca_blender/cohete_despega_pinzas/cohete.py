# -*- coding: utf-8 -*-
"""Cohete de cartón para el reel «Me aburro» (19-dic): una caja de cartón con solapas, punta de cartulina coral,
cuatro aletas, ojo de buey azul y llama. Lo usan escena_caja.py (la caja se convierte en cohete) y escena_despega.py."""
from comun import *
import bmesh

HW, H = 0.6, 1.6          # media anchura y altura de la caja

def materiales():
    return dict(
        carton=mat_real('carton', '#C4A470', 'carton', rough=.85),
        carton_in=mat_real('carton_in', '#A88957', 'carton', rough=.9),
        coral=mat_real('cartulina_coral', '#E5836F', 'papel', rough=.7),
        menta=mat_real('cartulina_menta', '#8FCFAE', 'papel', rough=.7),
        azul=mat('cristal', '#8DBBD6', .15, 0, .25), oro=mat('dorado', '#C4A470', .3, .85),
        crema=mat_real('crema', '#F1EAD6', 'papel'), amarillo=mat('amarillo', '#F0CD5A', .4, 0, 0),
        llama=mat('llama', '#F0CD5A', .5, 0, 2.5), llama2=mat('llama2', '#E5836F', .5, 0, 2.2),
        cinta=mat('cinta', '#D9C9A0', .35))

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

def caja_cohete(M, raiz):
    """Devuelve las piezas animables: solapas (bisagras), punta, aletas, ventana y llama."""
    t = .035
    box('fondo', (2 * HW, 2 * HW, t), (0, 0, t / 2), M['carton'], raiz, .006)
    for k, (x, y, sx, sy) in enumerate([(0, -HW, 2 * HW, t), (0, HW, 2 * HW, t), (-HW, 0, t, 2 * HW), (HW, 0, t, 2 * HW)]):
        box(f'pared{k}', (sx, sy, H), (x, y, H / 2), M['carton'], raiz, .006)
    # cinta de embalar en la cara delantera (detalle real)
    box('cinta', (.22, .006, .5), (0, -HW - .02, H - .25), M['cinta'], raiz, 0)
    bis = []
    for k in range(4):
        p = empty(f'giro{k}', (0, 0, H + (.0 if k % 2 == 0 else -.02))); p.parent = raiz; p.rotation_euler = (0, 0, a(90 * k))
        h = empty(f'bisagra{k}', (0, -HW, 0)); h.parent = p
        box(f'solapa{k}', (2 * HW - .02, HW, .03), (0, HW / 2, 0), M['carton'], h, .006)
        bis.append(h)
    # punta de cartulina (cono) con anillo dorado
    punta = empty('punta', (0, 0, H)); punta.parent = raiz
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=.88, radius2=.02, depth=1.15, location=(0, 0, .575)); c = bpy.context.object
    c.data.materials.append(M['coral']); c.parent = punta; bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_torus_add(major_radius=.86, minor_radius=.035, location=(0, 0, .03)); r = bpy.context.object
    r.data.materials.append(M['oro']); r.parent = punta
    # aletas
    aletas = []
    for k in range(4):
        p = empty(f'giro_aleta{k}', (0, 0, 0)); p.parent = raiz; p.rotation_euler = (0, 0, a(45 + 90 * k))
        e = empty(f'aleta{k}', (0, -HW * 1.41 + .03, .05)); e.parent = p
        f = prisma(f'aleta_m{k}', [(0, 0), (0, .85), (-.55, -.12)], .05, M['menta' if k % 2 == 0 else 'coral'], 'xz')
        f.rotation_euler = (0, 0, a(90)); f.parent = e
        aletas.append(e)
    # ojo de buey
    ven = empty('ventana', (0, -HW - .03, .72)); ven.parent = raiz; ven.rotation_euler = (a(90), 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=.27, depth=.03, location=(0, 0, 0)); v = bpy.context.object
    v.data.materials.append(M['azul']); v.parent = ven
    bpy.ops.mesh.primitive_torus_add(major_radius=.29, minor_radius=.045, location=(0, 0, 0)); r = bpy.context.object
    r.data.materials.append(M['oro']); r.parent = ven
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.06, location=(-.1, .02, .1)); b = bpy.context.object  # brillo
    b.scale = (1, .3, 1); b.data.materials.append(M['crema']); b.parent = ven
    # llama (dos conos que parpadean)
    llama = empty('llama', (0, 0, 0)); llama.parent = raiz
    for i, (rr, d, m) in enumerate([(.42, 1.0, 'llama2'), (.26, .7, 'llama')]):
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=rr, radius2=0, depth=d, location=(0, 0, -d / 2 - .02), rotation=(a(180), 0, 0))
        o = bpy.context.object; o.data.materials.append(M[m]); o.parent = llama; bpy.ops.object.shade_smooth()
    return bis, punta, aletas, ven, llama

def suelo_madera(radio=2.3):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radio, depth=.06, location=(0, 0, -.03)); s = bpy.context.object
    s.data.materials.append(mat_ph('suelo', 'laminate_floor', 1.6)); return s

def oculto(obj, f_on):
    """Escala casi cero hasta f_on (para que aparezca con un pop)."""
    keyv(obj, 'scale', 1, (.001, .001, .001)); keyv(obj, 'scale', f_on, (.001, .001, .001))
