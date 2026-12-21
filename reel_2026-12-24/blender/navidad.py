# -*- coding: utf-8 -*-
"""Piezas de las escenas 3D del reel «Cinco minutos» (24-dic): reloj de arena de madera y cristal, libro que se abre
(tapa con bisagra y media tripa de páginas) y guirnalda de luces de Navidad desenfocada al fondo."""
from piezas import *

def mat_cristal():
    m = bpy.data.materials.new('cristal'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc('#EAF4F0'); b.inputs['Roughness'].default_value = .04
    b.inputs['Transmission Weight'].default_value = 1.0; b.inputs['IOR'].default_value = 1.45
    return m

def mats_navidad():
    M = materiales()
    M['cristal'] = mat_cristal()
    M['arena'] = mat_real('arena', '#E8B866', 'carton', rough=.9)
    M['nogal'] = mat_real('nogal', '#8A5A33', 'madera', rough=.5)
    M['tapa'] = mat_real('tapa', '#3F8F6B', 'carton', rough=.6)
    M['paginas'] = mat_real('paginas', '#F6EFDD', 'papel', rough=.8)
    M['cinta'] = mat_real('cinta', '#D9453B', 'papel', rough=.5)
    M['oro_brillo'] = mat('oro_brillo', '#E8B84A', .22, .9)
    return M

def cono(nombre, r1, r2, h, loc, material, padre=None, v=48):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=h, location=loc); o = bpy.context.object
    o.name = nombre; o.data.materials.append(material); bpy.ops.object.shade_smooth()
    if padre: o.parent = padre
    return o

def reloj_arena(M, loc=(0, 0, 0)):
    """Devuelve (raíz, arena_arriba, arena_abajo, chorro). La raíz está en la base del reloj (para tumbarlo sobre un canto).
    arena_arriba y arena_abajo se escalan de 0 a 1; el chorro se esconde con escala 0."""
    raiz = empty('reloj', loc); raiz.rotation_mode = 'XYZ'
    cuerpo = empty('reloj_cuerpo', (0, 0, 0)); cuerpo.parent = raiz
    for z in (.05, 1.75):
        cilindro(f'disco{z}', .56, .1, (0, 0, z), M['nogal'], cuerpo, rot=(0, 0, 0))
    for k in range(3):
        an = a(90 + k * 120); cilindro(f'poste{k}', .045, 1.6, (.47 * math.cos(an), .47 * math.sin(an), .9), M['nogal'], cuerpo, rot=(0, 0, 0), v=24)
    # cristal: dos bulbos (esferas achatadas) unidos por un cuello
    for z, n in ((1.3, 'arriba'), (.5, 'abajo')):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=.4, location=(0, 0, z)); s = bpy.context.object
        s.name = 'bulbo_' + n; s.scale = (1, 1, 1.05); s.data.materials.append(M['cristal']); bpy.ops.object.shade_smooth(); s.parent = cuerpo
    cilindro('cuello', .07, .25, (0, 0, .9), M['cristal'], cuerpo, rot=(0, 0, 0), v=32)
    # arena de arriba: cono con la punta en el cuello (se vacía hacia el cuello)
    pa = empty('piv_arriba', (0, 0, .98)); pa.parent = cuerpo
    arr = cono('arena_arriba', .02, .33, .42, (0, 0, .21), M['arena'], pa);
    # arena de abajo: montón que crece desde la base
    pb = empty('piv_abajo', (0, 0, .13)); pb.parent = cuerpo
    aba = cono('arena_abajo', .34, .02, .34, (0, 0, .17), M['arena'], pb)
    ch = cilindro('chorro', .014, .62, (0, 0, .67), M['arena'], cuerpo, rot=(0, 0, 0), v=12)
    return raiz, pa, pb, ch

def arena(pa, pb, ch, f, nivel_arriba, nivel_abajo, chorro=True):
    sa = max(.001, nivel_arriba); sb = max(.001, nivel_abajo)
    keyv(pa, 'scale', f, (sa ** .5, sa ** .5, sa)); keyv(pb, 'scale', f, (sb ** .5, sb ** .5, sb))
    c = 1.0 if chorro else .001; keyv(ch, 'scale', f, (c, c, c))

def libro(M, loc=(0, 0, 0), w=1.0, h=1.4):
    """Libro tumbado: lomo en x=0 a lo largo de y. Devuelve (raíz, bisagra): bisagra.rotation_euler[1] de 0 (cerrado)
    a a(-178) (abierto); se lleva la tapa y la mitad de las páginas."""
    raiz = empty('libro', loc); raiz.rotation_mode = 'XYZ'
    box('contra', (w, h, .045), (w / 2, 0, .022), M['tapa'], raiz, bevel=.015)
    box('paginas_d', (w * .96, h * .96, .07), (w * .49, 0, .08), M['paginas'], raiz, bevel=.01)
    bis = empty('bisagra', (0, 0, .115)); bis.parent = raiz; bis.rotation_mode = 'XYZ'
    box('paginas_i', (w * .96, h * .96, .07), (w * .49, 0, .035), M['paginas'], bis, bevel=.01)
    box('tapa', (w, h, .045), (w / 2, 0, .095), M['tapa'], bis, bevel=.015)
    box('franja', (w * .7, .1, .05), (w / 2, h * .28, .1), M['oro'], bis, bevel=.01)
    box('lomo', (.06, h, .2), (0, 0, .1), M['tapa'], raiz, bevel=.02)
    cinta = box('cinta', (.06, .5, .012), (w * .6, -h / 2 - .2, .12), M['cinta'], raiz, bevel=.004)
    return raiz, bis

def guirnalda(y=3.0, z=3.1, ancho=5.2, n=24):
    cols = ['#F7D36A', '#E5836F', '#8FCFAE', '#8DBBD6', '#FFE6A8']
    ms = [mat(f'luz{i}', c, .4, 0, 2.2) for i, c in enumerate(cols)]
    for i in range(n):
        x = -ancho / 2 + ancho * i / (n - 1); zz = z - .55 * (1 - (2 * i / (n - 1) - 1) ** 2)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=.07, location=(x, y, zz))
        bpy.context.object.data.materials.append(ms[i % len(ms)])
