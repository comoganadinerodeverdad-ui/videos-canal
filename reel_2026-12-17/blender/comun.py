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
