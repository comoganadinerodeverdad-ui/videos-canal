# -*- coding: utf-8 -*-
"""Utilidades comunes para las escenas 3D de «La pizarra de Nico» (bpy, Cycles en CPU, vertical 1080x1920).
Uso en cada escena: from comun import *; args(); ... ; renderizar()."""
import bpy, math, sys, os
from mathutils import Vector
a = math.radians

def args(n_frames):
    g = globals()
    g['OUT'] = sys.argv[1]; g['PCT'] = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    g['SPL'] = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    g['F0'] = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    g['F1'] = int(sys.argv[5]) if len(sys.argv) > 5 else n_frames
    os.makedirs(g['OUT'], exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; g['sc'] = sc
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
    sc.cycles.samples = g['SPL']; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = g['PCT']
    sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, n_frames
    sc.render.image_settings.file_format = 'PNG'
    vts = [v.identifier for v in sc.view_settings.bl_rna.properties['view_transform'].enum_items]
    sc.view_settings.view_transform = 'Filmic' if 'Filmic' in vts else 'Standard'
    return sc

def hexc(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: ((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92
    return (f(r), f(g), f(b), 1)

def mat(name, hexcolor, rough=0.55, metal=0.0, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(hexcolor)
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = hexc(hexcolor); b.inputs['Emission Strength'].default_value = emit
    return m

def mat_imagen(name, ruta, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.35
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(os.path.abspath(ruta))
    nt.links.new(tx.outputs['Color'], b.inputs['Base Color']); nt.links.new(tx.outputs['Alpha'], b.inputs['Alpha'])
    if emit:
        nt.links.new(tx.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return m

def box(name, size, loc, material, parent=None, bevel=0.012, seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = seg
    o.data.materials.append(material)
    if parent: o.parent = parent
    return o

def empty(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e); e.location = loc
    e.rotation_mode = 'XYZ'; return e

def key(obj, prop, idx, frame, val):
    getattr(obj, prop)[idx] = val; obj.keyframe_insert(prop, index=idx, frame=frame)

def keyv(obj, prop, frame, vals):
    setattr(obj, prop, vals); obj.keyframe_insert(prop, frame=frame)

def luces_y_fondo(sombra=True):
    sun = bpy.data.lights.new('sol', 'AREA'); sun.energy = 900; sun.size = 5; sun.color = (1.0, 0.93, 0.82)
    so = bpy.data.objects.new('sol', sun); bpy.context.collection.objects.link(so); so.location = (-3.2, -3.5, 6.5)
    so.rotation_euler = (a(35), a(-18), a(-25))
    fill = bpy.data.lights.new('relleno', 'AREA'); fill.energy = 260; fill.size = 6; fill.color = (0.75, 0.9, 1.0)
    fo = bpy.data.objects.new('relleno', fill); bpy.context.collection.objects.link(fo); fo.location = (4, -2.0, 3.2)
    fo.rotation_euler = (a(65), a(20), a(55))
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = hexc('#2D3E36'); bg.inputs['Strength'].default_value = 1.0
    if sombra:
        bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -0.001)); bpy.context.object.is_shadow_catcher = True

def camara(lens=54):
    cd = bpy.data.cameras.new('cam'); cd.lens = lens
    cam = bpy.data.objects.new('cam', cd); bpy.context.collection.objects.link(cam); bpy.context.scene.camera = cam
    obj = empty('objetivo')
    tc = cam.constraints.new('TRACK_TO'); tc.target = obj; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
    return cam, obj

def renderizar():
    sc = bpy.context.scene
    for f in range(F0, F1 + 1):
        sc.frame_set(f); sc.render.filepath = os.path.join(OUT, f'f_{f:04d}.png')
        bpy.ops.render.render(write_still=True)
        print('frame', f, flush=True)


# ---------------------------------------------------------------------------
# REALISMO (Nico, 12-dic: «escenas de Blender, sí»). Llamar a realismo(cam, objetivo) después de camara().
# - Desenfoque de cámara suave (profundidad de campo) enfocado al objetivo.
# - Luz de recorte por detrás que separa el objeto del fondo, y rebote cálido desde abajo.
# - Materiales con micro-relieve: papel con fibra, madera con veta, cartón; usar mat_real(...) en vez de mat(...).
# Sube las muestras a 40–48 si hay tiempo (render_tandas.sh: tercer argumento).
# ---------------------------------------------------------------------------
def realismo(cam, objetivo, fstop=2.8, recorte=True, luz=0.7):
    """Mantiene la transformación de color de args() para que el fondo #2D3E36 salga igual que en los otros reels;
    baja un poco la luz principal (luz=0.7) para que el papel no se queme con el rebote y el recorte."""
    sc = bpy.context.scene
    for n in ('sol', 'relleno'):
        if n in bpy.data.lights: bpy.data.lights[n].energy *= luz
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = objetivo; cam.data.dof.aperture_fstop = fstop
    sc.cycles.use_adaptive_sampling = True; sc.cycles.max_bounces = 6
    if recorte:
        rl = bpy.data.lights.new('recorte', 'AREA'); rl.energy = 220; rl.size = 3; rl.color = (1.0, 0.9, 0.75)
        ro = bpy.data.objects.new('recorte', rl); bpy.context.collection.objects.link(ro); ro.location = (1.5, 4.5, 3.5)
        tc = ro.constraints.new('TRACK_TO'); tc.target = objetivo; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
        bl = bpy.data.lights.new('rebote', 'AREA'); bl.energy = 90; bl.size = 8; bl.color = (1.0, 0.85, 0.65)
        bo = bpy.data.objects.new('rebote', bl); bpy.context.collection.objects.link(bo); bo.location = (0, -2, -1.5)
        tc = bo.constraints.new('TRACK_TO'); tc.target = objetivo; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'

def mat_real(name, hexcolor, tipo='papel', rough=0.6, metal=0.0, escala=None, fuerza=None):
    """tipo: 'papel' (fibra fina), 'madera' (veta), 'carton' (grano grueso), 'plastico' (casi liso), 'metal'."""
    m = mat(name, hexcolor, rough, metal); nt = m.node_tree; b = nt.nodes['Principled BSDF']
    cfg = {'papel': (180, .08), 'madera': (6, .25), 'carton': (60, .18), 'plastico': (40, .03), 'metal': (90, .02)}[tipo]
    esc, fz = escala or cfg[0], fuerza or cfg[1]
    co = nt.nodes.new('ShaderNodeTexCoord')
    if tipo == 'madera':
        tx = nt.nodes.new('ShaderNodeTexWave'); tx.wave_type = 'BANDS'; tx.inputs['Scale'].default_value = esc
        tx.inputs['Distortion'].default_value = 6; tx.inputs['Detail'].default_value = 4
        mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'
        mix.inputs['Factor'].default_value = .25; mix.inputs['A'].default_value = hexc(hexcolor)
        nt.links.new(tx.outputs['Color'], mix.inputs['B']); nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
    else:
        tx = nt.nodes.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value = esc; tx.inputs['Detail'].default_value = 8
    nt.links.new(co.outputs['Object'], tx.inputs['Vector'])
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = fz; bm.inputs['Distance'].default_value = .02
    nt.links.new(tx.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    return m


# ---------------------------------------------------------------------------
# POLY HAVEN (CC0): texturas y cielos de luz reales. Se descargan con produccion/biblioteca_blender/polyhaven.py.
# PH apunta a produccion/biblioteca_blender/polyhaven (cámbialo si copias comun.py a otro sitio).
# ---------------------------------------------------------------------------
PH = os.environ.get('POLYHAVEN', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'produccion', 'biblioteca_blender', 'polyhaven'))
if not os.path.isdir(PH):
    PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'polyhaven')

def hdri_luz(nombre='art_studio_1k', fuerza=0.8, fondo='#2D3E36'):
    """Ilumina con la luz real de un HDRI (reflejos y luz de ventana), pero la cámara sigue viendo el fondo de la marca."""
    w = bpy.context.scene.world; nt = w.node_tree; nt.nodes.clear()
    env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(PH, 'hdri', nombre + '.hdr'))
    luz = nt.nodes.new('ShaderNodeBackground'); luz.inputs['Strength'].default_value = fuerza
    col = nt.nodes.new('ShaderNodeBackground'); col.inputs['Color'].default_value = hexc(fondo); col.inputs['Strength'].default_value = 1.0
    lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMixShader'); out = nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(env.outputs['Color'], luz.inputs['Color'])
    nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
    nt.links.new(luz.outputs['Background'], mx.inputs[1]); nt.links.new(col.outputs['Background'], mx.inputs[2])
    nt.links.new(mx.outputs['Shader'], out.inputs['Surface'])

def mat_ph(name, textura, escala=1.0, tinte=None, mezcla=0.0):
    """Material con texturas reales de Poly Haven (color, rugosidad y relieve). tinte + mezcla (0–1) lo tiñen con la paleta
    conservando la veta o el grano (mezcla 0.8–0.95 para que se vea claramente coral, menta, etc.)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    d = os.path.join(PH, 'texturas', textura)
    co = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (escala,) * 3
    nt.links.new(co.outputs['Generated'], mp.inputs['Vector'])
    def tex(f, color=True):
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(d, f)); t.projection = 'BOX'; t.projection_blend = .2
        if not color: t.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(mp.outputs['Vector'], t.inputs['Vector']); return t
    dif = tex('diff.jpg'); salida = dif.outputs['Color']
    if tinte:
        # color de la paleta con un poco del color de la textura; la veta o el grano siguen en el relieve
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1 - mezcla
        mx.inputs['A'].default_value = hexc(tinte)
        bc = nt.nodes.new('ShaderNodeBrightContrast'); bc.inputs['Bright'].default_value = .35
        nt.links.new(salida, bc.inputs['Color']); nt.links.new(bc.outputs['Color'], mx.inputs['B']); salida = mx.outputs['Result']
    nt.links.new(salida, b.inputs['Base Color'])
    if os.path.exists(os.path.join(d, 'rough.jpg')): nt.links.new(tex('rough.jpg', False).outputs['Color'], b.inputs['Roughness'])
    if os.path.exists(os.path.join(d, 'nor.jpg')):
        nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tex('nor.jpg', False).outputs['Color'], nm.inputs['Color'])
        nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m
