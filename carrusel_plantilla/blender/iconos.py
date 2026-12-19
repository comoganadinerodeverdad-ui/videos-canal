# -*- coding: utf-8 -*-
"""Biblioteca de iconos 3D para los carruseles (estilo pegatina con sombra suave, paleta de la marca).
Uso: python3 iconos.py <carpeta_salida> [nombre1,nombre2,...] [tamaño=640] [muestras=40]
Cada icono es un PNG con fondo transparente y su sombra. Salta los que ya existen."""
import bpy, bmesh, math, sys, os
from mathutils import Vector
a = math.radians
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
QUE = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] != 'todos' else None
TAM = int(sys.argv[3]) if len(sys.argv) > 3 else 640
SPL = int(sys.argv[4]) if len(sys.argv) > 4 else 40

C = dict(verde='#2D3E36', dorado='#C4A470', crema='#F1EAD6', coral='#E5836F', amarillo='#F0CD5A', menta='#8FCFAE',
         azul='#8DBBD6', oscuro='#1B261F', rojo='#D9453B', azulosc='#3F6E8C', madera='#E7C38E', kraft='#D9B27C',
         gris='#B9BFC2', verdeh='#5FA37E', blanco='#FBF7EC')

def hexc(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: ((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92
    return (f(r), f(g), f(b), 1)

_M = {}
def M(nombre, rough=0.62, alpha=1.0, emit=0.0):
    key = (nombre, rough, alpha, emit)
    if key in _M: return _M[key]
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(C.get(nombre, nombre))
    b.inputs['Roughness'].default_value = rough
    if 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value = 0.15
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    if emit:
        b.inputs['Emission Color'].default_value = hexc(C.get(nombre, nombre)); b.inputs['Emission Strength'].default_value = emit
    _M[key] = m; return m

def fin(o, mat, bevel=0.03, seg=4):
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = seg; md.limit_method = 'ANGLE'
    o.data.materials.append(M(mat) if isinstance(mat, str) else mat)
    for p in o.data.polygons: p.use_smooth = True
    return o

def caja(sz, loc, mat, rot=(0, 0, 0), bevel=0.03):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=[a(r) for r in rot]); o = bpy.context.object
    o.scale = sz; bpy.ops.object.transform_apply(scale=True); return fin(o, mat, bevel)

def cil(r, h, loc, mat, rot=(90, 0, 0), v=48, bevel=0.02):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, vertices=v, location=loc, rotation=[a(x) for x in rot])
    return fin(bpy.context.object, mat, bevel)

def cono(r1, r2, h, loc, mat, rot=(0, 0, 0), v=48, bevel=0.01):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, vertices=v, location=loc, rotation=[a(x) for x in rot])
    return fin(bpy.context.object, mat, bevel)

def esfera(r, loc, mat, esc=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24); o = bpy.context.object
    o.scale = esc; bpy.ops.object.transform_apply(scale=True); return fin(o, mat, 0)

def toro(R, r, loc, mat, rot=(90, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=[a(x) for x in rot],
                                     major_segments=64, minor_segments=20)
    return fin(bpy.context.object, mat, 0)

def prisma(pts, grosor, mat, y=0.0, bevel=0.03, rot=0, centro=(0, 0), dx=0, dz=0):
    """Polígono 2D (x, z) en el plano de la cámara, extruido hacia el fondo (eje Y)."""
    cr, sr = math.cos(a(rot)), math.sin(a(rot))
    P = [(centro[0] + (x - centro[0]) * cr - (z - centro[1]) * sr + dx, centro[1] + (x - centro[0]) * sr + (z - centro[1]) * cr + dz) for x, z in pts]
    me = bpy.data.meshes.new('p'); bm = bmesh.new()
    vs = [bm.verts.new((x, y - grosor / 2, z)) for x, z in P]
    f = bm.faces.new(vs); bm.normal_update()
    if f.normal.y > 0: f.normal_flip()
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]: v.co.y += grosor
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(o)
    return fin(o, mat, bevel, 3)

def estrella_pts(r1, r2, n=5, cx=0, cz=0, rot=90):
    return [(cx + (r1 if i % 2 == 0 else r2) * math.cos(a(rot + i * 180 / n)), cz + (r1 if i % 2 == 0 else r2) * math.sin(a(rot + i * 180 / n))) for i in range(2 * n)]

def check_pts(s=1.0, cx=0, cz=0, g=0.16):
    p = [(-0.5, 0.05), (-0.16, -0.32), (0.55, 0.42)]
    # trazo grueso de la marca de verificación
    import math as m
    def off(p1, p2, d):
        dx, dz = p2[0] - p1[0], p2[1] - p1[1]; L = m.hypot(dx, dz); return (-dz / L * d, dx / L * d)
    o1 = off(p[0], p[1], g / 2); o2 = off(p[1], p[2], g / 2)
    pts = [(p[0][0] + o1[0], p[0][1] + o1[1]), (p[1][0] + o1[0], p[1][1] + o1[1] + g * 0.25), (p[2][0] + o2[0], p[2][1] + o2[1]),
           (p[2][0] - o2[0], p[2][1] - o2[1]), (p[1][0], p[1][1] - g * 0.75), (p[0][0] - o1[0], p[0][1] - o1[1])]
    return [(cx + x * s, cz + z * s) for x, z in pts]

def flecha_pts(L=1.0, g=0.16, cab=0.32):
    return [(0, -g / 2), (L - cab, -g / 2), (L - cab, -cab * 0.85), (L, 0), (L - cab, cab * 0.85), (L - cab, g / 2), (0, g / 2)]

def lineas(x0, x1, z0, n, paso, y, mat='oscuro', g=0.045, var=True):
    for i in range(n):
        xe = x1 - (0.25 * (x1 - x0) if var and i == n - 1 else 0)
        caja((xe - x0, 0.03, g), ((x0 + xe) / 2, y, z0 - i * paso), mat, bevel=0.012)

def hoja(w, h, loc, mat='blanco', g=0.04, rot=0):
    return caja((w, g, h), loc, mat, rot=(0, rot, 0), bevel=0.02)

# ---------------------------------------------------------------- iconos
def i_lapiz():
    pts = [(-1.2, -0.17), (0.75, -0.17), (1.18, 0), (0.75, 0.17), (-1.2, 0.17)]
    cuerpo = [(-0.95, -0.17), (0.72, -0.17), (0.72, 0.17), (-0.95, 0.17)]
    prisma(cuerpo, 0.34, 'amarillo', bevel=0.05, rot=35)
    prisma([(-0.95, -0.06), (0.72, -0.06), (0.72, 0.06), (-0.95, 0.06)], 0.36, M('#E2B740'), bevel=0.02, rot=35)
    prisma([(0.72, -0.17), (1.08, -0.05), (1.08, 0.05), (0.72, 0.17)], 0.3, 'madera', bevel=0.02, rot=35)
    prisma([(1.06, -0.055), (1.2, 0), (1.06, 0.055)], 0.12, 'oscuro', bevel=0.01, rot=35)
    prisma([(-1.13, -0.175), (-0.95, -0.175), (-0.95, 0.175), (-1.13, 0.175)], 0.38, 'gris', bevel=0.02, rot=35)
    prisma([(-1.45, -0.17), (-1.13, -0.17), (-1.13, 0.17), (-1.45, 0.17)], 0.34, 'coral', bevel=0.08, rot=35)

def i_hojas():
    hoja(1.5, 1.9, (0.25, 0.12, -0.12), 'azul', rot=6)
    hoja(1.5, 1.9, (-0.1, 0, 0.08), 'blanco', rot=-3)
    for i in range(6): caja((1.0 - (0.35 if i == 5 else 0), 0.03, 0.08), (-0.1 - (0.17 if i == 5 else 0), -0.04, 0.6 - i * 0.24), 'oscuro', rot=(0, -3, 0), bevel=0.02)

def i_lupa():
    toro(0.62, 0.12, (-0.25, 0, 0.3), 'azulosc')
    cil(0.6, 0.05, (-0.25, 0.02, 0.3), M('#CFE6F2', rough=0.05, alpha=0.55), bevel=0)
    esfera(0.12, (-0.48, -0.08, 0.55), M('#FFFFFF', rough=0.1, alpha=0.7), esc=(1, 0.3, 0.6))
    cil(0.13, 1.05, (0.6, 0, -0.56), 'azul', rot=(0, -45, 0), bevel=0.05)
    cil(0.15, 0.24, (0.27, 0, -0.23), 'azulosc', rot=(0, -45, 0), bevel=0.03)

def i_documento_lupa():
    hoja(1.45, 1.85, (-0.3, 0.1, 0.05), 'blanco', rot=-8)
    cols = ['coral', 'amarillo', 'azul', 'menta', 'coral']
    for i, c in enumerate(cols): caja((0.85 - 0.15 * (i % 2), 0.03, 0.11), (-0.33, 0.04, 0.55 - i * 0.25), c, rot=(0, -8, 0), bevel=0.03)
    toro(0.48, 0.1, (0.32, -0.15, -0.12), 'dorado'); cil(0.47, 0.04, (0.32, -0.13, -0.12), M('#CFE6F2', rough=0.05, alpha=0.45), bevel=0)
    cil(0.11, 0.85, (0.98, -0.15, -0.78), 'azul', rot=(0, -45, 0), bevel=0.05)
    cil(0.13, 0.2, (0.72, -0.15, -0.52), 'azulosc', rot=(0, -45, 0), bevel=0.03)

def i_diana():
    for i, (r, c) in enumerate([(0.95, 'coral'), (0.74, 'blanco'), (0.53, 'coral'), (0.32, 'blanco'), (0.13, 'coral')]):
        cil(r, 0.12, (-0.15, 0.15 - i * 0.03, -0.15), c, bevel=0.02)
    g = 0.045; R = 40
    prisma([(-0.1, -g), (1.15, -g), (1.15, g), (-0.1, g)], 0.09, 'verde', y=-0.25, bevel=0.02, rot=R, centro=(-0.1, 0), dx=-0.05, dz=-0.1)
    prisma([(-0.32, 0), (-0.08, -0.13), (-0.08, 0.13)], 0.1, 'verde', y=-0.25, bevel=0.01, rot=R, centro=(-0.1, 0), dx=-0.05, dz=-0.1)
    prisma([(0.85, 0.03), (1.25, 0.03), (1.32, 0.26), (0.98, 0.26)], 0.06, 'azulosc', y=-0.25, bevel=0.01, rot=R, centro=(-0.1, 0), dx=-0.05, dz=-0.1)
    prisma([(0.85, -0.03), (1.25, -0.03), (1.32, -0.26), (0.98, -0.26)], 0.06, 'azulosc', y=-0.25, bevel=0.01, rot=R, centro=(-0.1, 0), dx=-0.05, dz=-0.1)

def i_portatil():
    caja((1.9, 0.12, 1.2), (0.15, 0.1, 0.25), 'azulosc', bevel=0.05)
    caja((1.68, 0.05, 0.98), (0.15, 0.03, 0.27), 'azul', bevel=0.02)
    caja((2.3, 0.35, 0.12), (0.15, -0.1, -0.42), 'azulosc', bevel=0.05)
    hoja(0.95, 1.25, (-0.85, -0.25, -0.15), 'blanco', rot=4)
    for i in range(5): caja((0.6 - (0.2 if i % 2 else 0), 0.03, 0.06), (-0.88 - (0.1 if i % 2 else 0), -0.29, 0.25 - i * 0.18), 'oscuro', rot=(0, 4, 0), bevel=0.015)

def i_libro_abierto():
    caja((2.2, 0.1, 1.35), (0, 0.15, -0.1), 'azulosc', bevel=0.04)
    for s in (-1, 1):
        caja((1.0, 0.08, 1.25), (s * 0.52, 0.02, -0.02), 'blanco', rot=(0, s * -7, 0), bevel=0.03)
        for i in range(5): caja((0.68 - (0.18 if i == 4 else 0), 0.03, 0.06), (s * 0.52 - (0.09 if i == 4 else 0) * s, -0.04, 0.35 - i * 0.19 + s * 0.0), 'oscuro', rot=(0, s * -7, 0), bevel=0.015)
    cil(0.42, 0.14, (0.95, -0.2, 0.45), 'coral', bevel=0.03)
    prisma(check_pts(0.42, 0.95, 0.43, 0.2), 0.08, 'blanco', y=-0.3, bevel=0.015)

def i_bombilla():
    esfera(0.62, (0, 0, 0.28), M('amarillo', rough=0.25, emit=0.35))
    cono(0.34, 0.27, 0.35, (0, 0, -0.38), M('#E2B740', rough=0.3))
    for i in range(3): cil(0.29 - i * 0.02, 0.09, (0, 0, -0.6 - i * 0.11), 'gris', rot=(0, 0, 0), bevel=0.03)
    esfera(0.1, (0, 0, -0.95), 'oscuro')
    esfera(0.14, (-0.24, -0.45, 0.5), M('#FFFFFF', rough=0.1, alpha=0.8), esc=(1, 0.4, 1.6))
    for k in range(5):
        ang = a(90 + (k - 2) * 38)
        caja((0.06, 0.06, 0.28), (math.cos(ang) * 0.98, 0, 0.28 + math.sin(ang) * 0.98), 'amarillo', rot=(0, -math.degrees(ang) + 90, 0), bevel=0.025)

def i_engranaje():
    cil(0.66, 0.26, (0, 0, 0), 'azul', bevel=0.04)
    for k in range(10):
        ang = k * 36
        caja((0.28, 0.26, 0.26), (math.cos(a(ang)) * 0.78, 0, math.sin(a(ang)) * 0.78), 'azul', rot=(0, -ang, 0), bevel=0.05)
    cil(0.26, 0.3, (0, -0.02, 0), 'azulosc', bevel=0.04)

def i_bocadillos():
    caja((1.45, 0.18, 0.95), (-0.35, 0.05, 0.3), 'coral', bevel=0.22)
    prisma([(-0.7, -0.1), (-0.35, -0.1), (-0.85, -0.45)], 0.18, 'coral', y=0.05, bevel=0.03)
    for i in range(3): caja((0.9 - 0.25 * (i == 2), 0.03, 0.07), (-0.38 - 0.12 * (i == 2), -0.06, 0.52 - i * 0.22), 'blanco', bevel=0.02)
    caja((1.35, 0.18, 0.85), (0.45, -0.2, -0.5), 'menta', bevel=0.2)
    prisma([(0.75, -0.85), (1.05, -0.85), (1.2, -1.15)], 0.18, 'menta', y=-0.2, bevel=0.03)
    for i in range(2): caja((0.8 - 0.2 * i, 0.03, 0.07), (0.42 - 0.1 * i, -0.31, -0.38 - i * 0.22), 'oscuro', bevel=0.02)

def i_sobre():
    hoja(1.35, 1.3, (0, 0.06, 0.4), 'blanco')
    for i in range(4): caja((0.9 - 0.25 * (i == 3), 0.03, 0.06), (-0.05 - 0.12 * (i == 3), 0.02, 0.85 - i * 0.18), 'oscuro', bevel=0.015)
    caja((2.0, 0.12, 1.25), (0, 0.15, -0.3), 'kraft', bevel=0.04)
    prisma([(-1.0, -0.92), (1.0, -0.92), (1.0, 0.3), (0, -0.3), (-1.0, 0.3)], 0.08, M('#E3C08F'), y=-0.03, bevel=0.03)
    cil(0.2, 0.08, (0, -0.1, -0.35), 'rojo', bevel=0.03)
    prisma([(0.62, 0.55), (0.7, 0.72), (0.88, 0.75), (0.75, 0.88)], 0.03, 'verdeh', y=-0.06, bevel=0)

def i_sobre_cerrado():
    caja((2.0, 0.12, 1.3), (0, 0.1, 0), 'kraft', bevel=0.04)
    prisma([(-1.0, 0.65), (1.0, 0.65), (0, -0.05)], 0.06, M('#E3C08F'), y=-0.0, bevel=0.03)
    prisma([(-1.0, -0.65), (-0.05, 0.05), (-1.0, 0.55)], 0.04, M('#CFA56E'), y=0.02, bevel=0.02)
    prisma([(1.0, -0.65), (0.05, 0.05), (1.0, 0.55)], 0.04, M('#CFA56E'), y=0.02, bevel=0.02)
    cil(0.24, 0.1, (0, -0.1, -0.03), 'dorado', bevel=0.04); cil(0.15, 0.04, (0, -0.16, -0.03), M('#B08F58'), bevel=0.02)

def i_libros():
    for i, (c, w, dx, r) in enumerate([('verde', 1.9, 0.0, 0), ('coral', 1.75, 0.08, -3), ('azul', 1.8, -0.05, 2)]):
        z = -0.55 + i * 0.42
        caja((w, 0.9, 0.38), (dx, 0.2, z), c, rot=(0, r, 0), bevel=0.04)
        caja((0.16, 0.92, 0.28), (dx + w / 2 - 0.1, 0.2, z), 'blanco', rot=(0, r, 0), bevel=0.02)
        caja((0.1, 0.05, 0.3), (dx - w / 2 + 0.35, -0.27, z), 'dorado', rot=(0, r, 0), bevel=0.01)

def i_cuaderno_check():
    caja((1.55, 0.1, 1.9), (0, 0.1, 0), 'blanco', rot=(0, -6, 0), bevel=0.04)
    for k in range(7): toro(0.07, 0.025, (-0.68 + k * 0.22, -0.02, 0.96 - k * 0.023), 'gris', rot=(0, 0, 0))
    for i in range(6): caja((1.15, 0.02, 0.025), (0.02, 0.03, 0.6 - i * 0.24 - 0.02), M('#9DB8C6'), rot=(0, -6, 0), bevel=0)
    prisma([(-0.32, -0.3), (0.32, -0.3), (0.32, 0.3), (-0.32, 0.3)], 0.04, 'blanco', y=-0.03, bevel=0.0, dx=0.05, dz=-0.1)
    prisma(check_pts(0.85, 0.15, -0.05, 0.22), 0.12, 'verdeh', y=-0.15, bevel=0.03)
    cil(0.07, 1.5, (0.92, -0.2, -0.3), 'verde', rot=(0, 25, 0), bevel=0.02)
    cono(0.07, 0.0, 0.18, (0.6, -0.2, -0.98), 'madera', rot=(0, 205, 0))

def i_grafica():
    for i, (h, c) in enumerate([(0.55, 'menta'), (0.9, 'menta'), (1.25, 'verdeh'), (1.7, 'verdeh')]):
        caja((0.38, 0.3, h), (-0.82 + i * 0.52, 0.1, -0.95 + h / 2), c, bevel=0.04)
    prisma(flecha_pts(2.2, 0.17, 0.42), 0.16, 'amarillo', y=-0.2, bevel=0.03, rot=33, centro=(0, 0), dx=-1.15, dz=-0.55)

def i_regla():
    caja((2.4, 0.08, 0.55), (0, 0, 0), 'amarillo', rot=(0, 20, 0), bevel=0.03)
    for k in range(13):
        L = 0.22 if k % 2 == 0 else 0.13
        x = -1.05 + k * 0.175
        caja((0.025, 0.03, L), (x * math.cos(a(20)) + (0.27 - L / 2) * math.sin(a(20)), -0.05, -x * math.sin(a(20)) + (0.27 - L / 2) * math.cos(a(20))), 'oscuro', rot=(0, 20, 0), bevel=0)

def i_matraz():
    vidrio = M('#CFE6F2', rough=0.05, alpha=0.45)
    cono(0.78, 0.2, 1.15, (0, 0, -0.35), vidrio, bevel=0.03)
    cil(0.2, 0.55, (0, 0, 0.5), vidrio, rot=(0, 0, 0), bevel=0.02)
    toro(0.21, 0.05, (0, 0, 0.78), vidrio, rot=(0, 0, 0))
    cono(0.7, 0.42, 0.5, (0, 0, -0.66), M('menta', rough=0.2))
    for x, z, r in [(-0.15, -0.5, 0.06), (0.12, -0.6, 0.04), (0.02, -0.35, 0.05)]: esfera(r, (x, -0.3, z), 'blanco')

def i_planta():
    cono(0.55, 0.42, 0.7, (0, 0, -0.62), 'coral', bevel=0.03); cil(0.6, 0.16, (0, 0, -0.27), 'coral', rot=(0, 0, 0), bevel=0.04)
    cil(0.05, 0.7, (0, 0, 0.1), 'verdeh', rot=(0, 0, 0))
    for (x, z, rx, ry) in [(-0.38, 0.42, 0.42, 0.18), (0.38, 0.52, 0.42, 0.18), (0, 0.78, 0.2, 0.36)]:
        o = esfera(1, (x, 0, z), 'verdeh', esc=(rx, 0.12, ry)); o.rotation_euler = (0, a(-35 if x < 0 else (35 if x > 0 else 0)), 0)

def i_reloj():
    for s in (-1, 1): esfera(0.24, (s * 0.52, 0.05, 0.78), 'dorado')
    cil(0.82, 0.32, (0, 0, 0), 'coral', bevel=0.05); cil(0.66, 0.1, (0, -0.15, 0), 'blanco', bevel=0.02)
    for k in range(12): caja((0.04, 0.03, 0.1 if k % 3 else 0.16), (math.sin(a(k * 30)) * 0.55, -0.21, math.cos(a(k * 30)) * 0.55), 'oscuro', rot=(0, k * 30, 0), bevel=0)
    caja((0.06, 0.03, 0.42), (0.0, -0.23, 0.18), 'oscuro', bevel=0.01); caja((0.06, 0.03, 0.32), (0.13, -0.23, -0.08), 'oscuro', rot=(0, -125, 0), bevel=0.01)
    esfera(0.06, (0, -0.25, 0), 'oscuro')
    for s in (-1, 1): cil(0.06, 0.4, (s * 0.5, 0.05, -0.85), 'dorado', rot=(0, s * 30, 0))

def i_termometro():
    cil(0.2, 1.8, (0, 0, 0.25), M('blanco', rough=0.2), rot=(0, 0, 0), bevel=0.06)
    esfera(0.32, (0, 0, -0.75), 'coral'); cil(0.08, 1.1, (0, -0.15, -0.15), 'coral', rot=(0, 0, 0), bevel=0.03)
    for k in range(7): caja((0.14, 0.03, 0.03), (0.13, -0.2, -0.3 + k * 0.17), 'oscuro', bevel=0)

def i_estrella():
    prisma(estrella_pts(1.0, 0.45), 0.3, 'amarillo', bevel=0.09)

def i_pieza():
    r = 0.24; pts = [(-0.75, -0.75), (0.75, -0.75)]
    pts += [(0.97 + r * math.cos(a(t)), r * math.sin(a(t))) for t in range(-156, 157, 12)]
    pts += [(0.75, 0.75)]
    pts += [(r * math.cos(a(t)), 0.97 + r * math.sin(a(t))) for t in range(-66, 247, 12)]
    pts += [(-0.75, 0.75)]
    pts += [(-0.75 + 0.22 * math.cos(a(t)), 0.22 * math.sin(a(t))) for t in range(90, -91, -12)]
    prisma(pts, 0.28, PIEZA_COLOR, bevel=0.06, rot=-12)

def i_tiza():
    cil(0.16, 1.4, (0, 0, 0), M('blanco', rough=0.95), rot=(0, 60, 0), bevel=0.05)
    for x, z in [(-0.9, -0.6), (-0.7, -0.75), (-1.05, -0.8)]: esfera(0.05, (x, -0.1, z), M('blanco', rough=0.95))

def i_bandera_meta():
    cil(0.06, 2.0, (-0.6, 0, 0), 'oscuro', rot=(0, 0, 0)); esfera(0.1, (-0.6, 0, 1.02), 'dorado')
    for i in range(3):
        for j in range(4):
            caja((0.3, 0.06, 0.28), (-0.38 + j * 0.3, -0.02, 0.82 - i * 0.28 - 0.04 * math.sin(j * 1.4)), 'oscuro' if (i + j) % 2 else 'blanco', bevel=0.01)

def i_trofeo():
    cono(0.62, 0.42, 0.75, (0, 0, 0.35), 'amarillo', rot=(180, 0, 0)); 
    for s in (-1, 1): toro(0.24, 0.06, (s * 0.6, 0, 0.35), 'amarillo', rot=(90, 0, 0))
    cil(0.08, 0.35, (0, 0, -0.2), 'amarillo', rot=(0, 0, 0)); caja((0.8, 0.5, 0.28), (0, 0, -0.5), 'verde', bevel=0.04)
    prisma(estrella_pts(0.18, 0.08), 0.04, 'blanco', y=-0.5, bevel=0.01, dz=0.32)

def i_calendario():
    caja((1.8, 0.12, 1.8), (0, 0.1, -0.05), 'blanco', bevel=0.06); caja((1.8, 0.14, 0.45), (0, 0.08, 0.72), 'coral', bevel=0.06)
    for s in (-1, 1): cil(0.07, 0.45, (s * 0.5, -0.05, 0.98), 'oscuro', rot=(0, 0, 0))
    for i in range(3):
        for j in range(4):
            caja((0.28, 0.03, 0.22), (-0.6 + j * 0.4, -0.0, 0.25 - i * 0.36), 'amarillo' if (i, j) == (1, 2) else M('#DCE3E0'), bevel=0.02)

def i_movil():
    caja((1.0, 0.12, 1.9), (0, 0.05, 0), 'oscuro', bevel=0.12); caja((0.84, 0.05, 1.62), (0, -0.02, 0.02), 'azul', bevel=0.04)
    for i, c in enumerate(['amarillo', 'coral', 'menta', 'blanco']): caja((0.3, 0.03, 0.3), (-0.18 + (i % 2) * 0.36, -0.06, 0.45 - (i // 2) * 0.4), c, bevel=0.05)

def i_hoja_error():
    hoja(1.55, 1.95, (-0.15, 0.1, 0.0), 'blanco', rot=-5)
    for i, w in enumerate([0.9, 0.75, 0.95, 0.6, 0.85]):
        z = 0.65 - i * 0.32
        caja((w, 0.03, 0.09), (-0.3 - (0.9 - w) / 2, 0.04, z), 'azulosc' if i != 2 else 'oscuro', rot=(0, -5, 0), bevel=0.03)
        caja((0.12, 0.03, 0.09), (0.32, 0.04, z - 0.03), 'menta' if i != 2 else 'coral', rot=(0, -5, 0), bevel=0.03)
    o = toro(0.62, 0.05, (-0.12, -0.06, 0.02), 'rojo'); o.scale = (1.05, 1, 0.42)
    prisma([(-0.95, -0.17), (0.72, -0.17), (0.72, 0.17), (-0.95, 0.17)], 0.3, 'amarillo', y=-0.25, bevel=0.05, rot=55, dx=0.6, dz=-0.55)
    prisma([(0.72, -0.17), (1.08, -0.05), (1.08, 0.05), (0.72, 0.17)], 0.26, 'madera', y=-0.25, bevel=0.02, rot=55, dx=0.6, dz=-0.55)
    prisma([(-1.25, -0.17), (-0.95, -0.17), (-0.95, 0.17), (-1.25, 0.17)], 0.3, 'coral', y=-0.25, bevel=0.07, rot=55, dx=0.6, dz=-0.55)

def i_escalera():
    for i in range(4):
        caja((0.55, 0.7, 0.32 * (i + 1)), (-0.85 + i * 0.55, 0.1, -0.9 + 0.16 * (i + 1)), ['menta', 'azul', 'amarillo', 'coral'][i], bevel=0.04)
    prisma(estrella_pts(0.3, 0.13), 0.14, 'amarillo', y=-0.2, bevel=0.03, dx=0.8, dz=0.55)

def i_microfono():
    esfera(0.5, (0, 0, 0.62), M('gris', rough=0.35), esc=(1, 1, 1.15))
    for k in range(5): toro(0.5 - abs(k - 2) * 0.09 - 0.02, 0.025, (0, 0, 0.62 + (k - 2) * 0.17), 'oscuro', rot=(0, 0, 0))
    toro(0.52, 0.07, (0, 0, 0.42), 'dorado', rot=(0, 0, 0))
    cono(0.34, 0.2, 0.75, (0, 0, -0.1), 'coral', rot=(0, 0, 0))
    cil(0.16, 0.12, (0, -0.33, -0.05), 'amarillo', rot=(90, 0, 0))
    cil(0.12, 0.55, (0, 0, -0.75), 'oscuro', rot=(0, 0, 0))
    esfera(0.12, (-0.2, -0.4, 0.82), M('#FFFFFF', rough=0.1, alpha=0.8), esc=(1, 0.4, 1.6))
    for k in range(3):
        ang = a(-35 + k * 35)
        caja((0.32, 0.06, 0.07), (math.cos(ang) * 0.92, -0.1, 0.62 + math.sin(ang) * 0.92), 'amarillo', rot=(0, -math.degrees(ang), 0), bevel=0.03)

def i_tres_dibujos():
    for i, (c, dx, dz, r) in enumerate([('blanco', -0.95, 0.35, 8), ('blanco', 0.02, 0.5, -3), ('blanco', 0.98, 0.3, -9)]):
        hoja(0.85, 1.05, (dx, 0.05 - i * 0.05, dz), c, rot=r)
    esfera(0.18, (-0.95, -0.05, 0.55), 'amarillo')
    caja((0.5, 0.04, 0.06), (-0.95, -0.02, 0.1), 'verdeh', bevel=0.02)
    caja((0.35, 0.04, 0.35), (0.02, -0.06, 0.42), 'coral', rot=(0, 45, 0), bevel=0.03)
    caja((0.12, 0.04, 0.3), (0.02, -0.06, 0.12), 'azulosc', bevel=0.02)
    prisma(check_pts(0.45, 0.98, 0.3), 0.08, 'menta', y=-0.12, bevel=0.02)
    for i in range(3): cil(0.13, 0.06, (-0.95 + i * 0.97, -0.2, -0.38), ['coral', 'amarillo', 'menta'][i], rot=(90, 0, 0))
    caja((2.6, 0.05, 0.05), (0, -0.16, -0.38), 'dorado', bevel=0.01)

def i_zumo():
    caja((0.95, 0.6, 1.45), (0, 0, -0.1), 'amarillo', bevel=0.05)
    prisma([(-0.475, 0.62), (0.475, 0.62), (0.0, 0.92)], 0.6, 'amarillo', bevel=0.03)
    caja((0.97, 0.62, 0.5), (0, 0, -0.35), 'menta', bevel=0.04)
    esfera(0.2, (0, -0.33, 0.25), M('#F0A13C'), esc=(1, 0.4, 1))
    caja((0.12, 0.02, 0.06), (0.03, -0.42, 0.47), 'verdeh', rot=(0, 30, 0), bevel=0.01)
    cil(0.055, 1.0, (0.3, 0, 1.05), 'coral', rot=(0, 18, 0), bevel=0.01)

def i_bizcocho():
    prisma([(-1.0, -0.45), (1.0, -0.45), (1.0, 0.2), (-1.0, 0.2)], 0.9, M('#E8B866'), bevel=0.07)
    prisma([(-1.02, 0.12), (1.02, 0.12), (0.95, 0.45), (0.5, 0.58), (0, 0.62), (-0.5, 0.58), (-0.95, 0.45)], 0.92, M('#B5763C'), bevel=0.06)
    for x in (-0.5, 0.0, 0.5): caja((0.03, 0.95, 1.0), (x, 0, 0.05), M('#9C6232'), bevel=0.0)
    for k in range(7): esfera(0.06, (-0.8 + k * 0.27, -0.46, -0.1 + 0.12 * (k % 2)), 'oscuro')

def i_mandarina():
    esfera(0.85, (0, 0, -0.1), M('#F0A13C', rough=0.5), esc=(1, 1, 0.88))
    cil(0.06, 0.16, (0, 0, 0.66), 'verdeh', rot=(0, 0, 0))
    prisma([(0, 0), (0.45, 0.12), (0.75, 0.0), (0.45, -0.12)], 0.05, 'verdeh', y=-0.05, bevel=0.02, rot=25, dx=0.05, dz=0.7)
    esfera(0.14, (-0.35, -0.72, 0.2), M('#FFFFFF', rough=0.1, alpha=0.5), esc=(1, 0.3, 1.3))

def i_monedas():
    for k in range(4): cil(0.62, 0.17, (-0.45, 0, -0.75 + k * 0.19), 'dorado', rot=(0, 0, 0), bevel=0.03)
    cil(0.62, 0.17, (0.55, -0.1, -0.2), 'dorado', rot=(90, 0, 0), bevel=0.04)
    toro(0.48, 0.05, (0.55, -0.2, -0.2), M('#A98A57'))
    for k in range(2): cil(0.62, 0.17, (0.5, 0.1, -0.75 + k * 0.19), M('#D9B27C'), rot=(0, 0, 0), bevel=0.03)

def i_semaforo():
    caja((0.95, 0.7, 2.5), (0, 0.05, 0), 'oscuro', bevel=0.12)
    for k, c in enumerate(['#6FD39A', '#F0CD5A', '#E86A55']):
        cil(0.3, 0.12, (0, -0.33, -0.78 + k * 0.78), M(c, rough=0.25, emit=0.9 if k == 0 else 0.25), rot=(90, 0, 0), bevel=0.02)
        prisma([(-0.4, 0.0), (0.4, 0.0), (0.33, 0.2), (-0.33, 0.2)], 0.35, 'oscuro', y=-0.45, bevel=0.03, dz=-0.48 + k * 0.78)
    cil(0.1, 0.6, (0, 0.05, -1.55), 'gris', rot=(0, 0, 0))


def girar(antes, rx=0, rz=0):
    """Gira alrededor del origen todo lo creado después de `antes` (lista de objetos)."""
    from mathutils import Matrix
    R = Matrix.Rotation(a(rz), 4, 'Z') @ Matrix.Rotation(a(rx), 4, 'X')
    for o in bpy.context.scene.objects:
        if o.name not in antes and o.type == 'MESH' and not o.is_shadow_catcher: o.matrix_world = R @ o.matrix_world

def i_dado():
    antes = {o.name for o in bpy.context.scene.objects}
    caja((1.5, 1.5, 1.5), (0, 0, 0), 'blanco', bevel=0.2)
    pt = lambda loc: esfera(0.15, loc, 'oscuro', esc=(1, 0.35, 1))
    for x, z in [(-0.4, 0.4), (0.4, -0.4), (0, 0), (0.4, 0.4), (-0.4, -0.4)]: pt((x, -0.76, z))
    for x, y in [(-0.4, -0.4), (0, 0), (0.4, 0.4)]: esfera(0.15, (x, y, 0.76), 'oscuro', esc=(1, 1, 0.35))
    for y, z in [(-0.4, 0.4), (0.4, -0.4)]: esfera(0.15, (0.76, y, z), 'oscuro', esc=(0.35, 1, 1))
    girar(antes, rx=24, rz=-32)

def peon(x, z, col, rot=0):
    antes = {o.name for o in bpy.context.scene.objects}
    cil(0.42, 0.14, (0, 0, -0.62), col, rot=(0, 0, 0), bevel=0.04)
    cono(0.36, 0.14, 0.75, (0, 0, -0.2), col)
    esfera(0.3, (0, 0, 0.32), col)
    from mathutils import Matrix, Vector
    M4 = Matrix.Translation(Vector((x, 0, z))) @ Matrix.Rotation(a(rot), 4, 'Y')
    for o in bpy.context.scene.objects:
        if o.name not in antes and o.type == 'MESH' and not o.is_shadow_catcher: o.matrix_world = M4 @ o.matrix_world

def i_peones():
    peon(-1.1, 0.05, 'amarillo'); peon(-0.35, 0.0, 'azul'); peon(0.4, 0.05, 'menta')
    peon(1.3, -0.48, 'coral', rot=80)

def i_corazon():
    pts = []
    for k in range(60):
        t = 2 * math.pi * k / 60
        pts.append((0.075 * 16 * math.sin(t) ** 3, 0.075 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) + 0.1))
    prisma(pts, 0.55, M('coral', rough=0.4), bevel=0.14, rot=-8)

def i_rueda():
    cols = ['coral', 'amarillo', 'menta', 'azul', 'dorado', 'verdeh', '#E8B866', 'azulosc']
    n = len(cols)
    for i, c in enumerate(cols):
        a0, a1 = 2 * math.pi * i / n + 0.03, 2 * math.pi * (i + 1) / n - 0.03
        pts = [(0.25 * math.cos(a0), 0.25 * math.sin(a0))] + [(1.25 * math.cos(a0 + (a1 - a0) * j / 8), 1.25 * math.sin(a0 + (a1 - a0) * j / 8)) for j in range(9)] + [(0.25 * math.cos(a1), 0.25 * math.sin(a1))]
        prisma(pts, 0.25, M(c, rough=0.5), bevel=0.04, dz=-0.05)
    cil(0.32, 0.4, (0, -0.1, -0.05), 'crema', bevel=0.05)
    cil(0.12, 0.5, (0, -0.15, -0.05), 'oscuro', bevel=0.03)
    prisma([(-0.17, 1.45), (0.17, 1.45), (0, 1.12)], 0.3, 'oscuro', y=-0.25, bevel=0.03)

def i_globo():
    esfera(0.95, (0, 0, 0.3), M('azul', rough=0.25), esc=(0.85, 0.85, 1.0))
    cono(0.13, 0.0, 0.2, (0, 0, -0.72), M('azul', rough=0.25), rot=(180, 0, 0))
    esfera(0.18, (-0.35, -0.68, 0.75), M('#FFFFFF', rough=0.05, alpha=0.6), esc=(0.9, 0.3, 1.4))
    pts = [(0.03 * math.sin(k / 2.2) + 0.0, -0.85 - k * 0.07) for k in range(12)]
    for k in range(11):
        x0, z0 = pts[k]; x1, z1 = pts[k + 1]
        cil(0.03, 0.11, ((x0 + x1) / 2 + 0.12 * math.sin(k / 2), 0, (z0 + z1) / 2), 'oscuro', rot=(0, 0, 0), v=12, bevel=0)

ICONOS = dict(dado=i_dado, peones=i_peones, corazon=i_corazon, rueda=i_rueda, globo=i_globo, zumo=i_zumo, bizcocho=i_bizcocho, mandarina=i_mandarina, monedas=i_monedas, semaforo=i_semaforo, microfono=i_microfono, tres_dibujos=i_tres_dibujos, hoja_error=i_hoja_error, escalera=i_escalera, lapiz=i_lapiz, hojas=i_hojas, lupa=i_lupa, documento_lupa=i_documento_lupa, diana=i_diana, portatil=i_portatil,
              libro_abierto=i_libro_abierto, bombilla=i_bombilla, engranaje=i_engranaje, bocadillos=i_bocadillos, sobre=i_sobre,
              sobre_cerrado=i_sobre_cerrado, libros=i_libros, cuaderno_check=i_cuaderno_check, grafica=i_grafica, regla=i_regla,
              matraz=i_matraz, planta=i_planta, reloj=i_reloj, termometro=i_termometro, estrella=i_estrella, tiza=i_tiza,
              bandera_meta=i_bandera_meta, trofeo=i_trofeo, calendario=i_calendario, movil=i_movil,
              pieza_coral=i_pieza, pieza_amarillo=i_pieza, pieza_menta=i_pieza, pieza_azul=i_pieza)

def escena():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPL; sc.cycles.use_denoising = True
    sc.render.resolution_x = sc.render.resolution_y = TAM; sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    vts = [v.identifier for v in sc.view_settings.bl_rna.properties['view_transform'].enum_items]
    sc.view_settings.view_transform = 'Standard'
    cd = bpy.data.cameras.new('cam'); cd.type = 'ORTHO'; cd.ortho_scale = 3.3
    cam = bpy.data.objects.new('cam', cd); bpy.context.collection.objects.link(cam); sc.camera = cam
    cam.location = (0.35, -10, 1.2); cam.rotation_euler = (a(83), 0, a(2))
    k = bpy.data.lights.new('k', 'AREA'); k.energy = 1400; k.size = 4; k.color = (1, 0.95, 0.86)
    ko = bpy.data.objects.new('k', k); bpy.context.collection.objects.link(ko); ko.location = (-3.5, -6, 5); ko.rotation_euler = (a(48), 0, a(-30))
    f = bpy.data.lights.new('f', 'AREA'); f.energy = 450; f.size = 6; f.color = (0.85, 0.93, 1)
    fo = bpy.data.objects.new('f', f); bpy.context.collection.objects.link(fo); fo.location = (5, -6, 0.5); fo.rotation_euler = (a(90), 0, a(40))
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.9, 0.9, 0.9, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.35
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0.75, 0), rotation=(a(90), 0, 0)); bpy.context.object.is_shadow_catcher = True
    _M.clear()

for nombre, fn in ICONOS.items():
    if QUE and nombre not in QUE: continue
    ruta = os.path.join(OUT, nombre + '.png')
    if os.path.exists(ruta): continue
    escena()
    PIEZA_COLOR = nombre.split('_')[1] if nombre.startswith('pieza_') else None
    fn()
    bpy.context.scene.render.filepath = ruta
    bpy.ops.render.render(write_still=True)
    print('icono', nombre, flush=True)
