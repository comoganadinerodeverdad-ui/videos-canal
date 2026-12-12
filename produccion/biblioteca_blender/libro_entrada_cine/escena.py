# -*- coding: utf-8 -*-
"""Versión 2 (más calidad, entrada con troquel y estrella, 5 s). Escena 3D de prueba para el reel «¿Seguirías yendo al cine?»: un libro que se abre, pasan tres páginas
y sale una entrada de cine. Fondo verde de la marca. 4 s a 30 fps, vertical 1080x1920.
Uso: python3 escena_libro_cine.py <carpeta_salida> [escala_resolucion_%] [muestras] [frame_ini] [frame_fin]
Se renderiza con Blender (módulo bpy) en CPU, sin tarjeta gráfica."""
import bpy, math, sys, os
from mathutils import Vector

out = sys.argv[1]; pct = int(sys.argv[2]) if len(sys.argv) > 2 else 50
samples = int(sys.argv[3]) if len(sys.argv) > 3 else 24
f0 = int(sys.argv[4]) if len(sys.argv) > 4 else 1
f1 = int(sys.argv[5]) if len(sys.argv) > 5 else 150
os.makedirs(out, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = samples; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = pct
sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, 150
sc.render.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = 'Filmic' if 'Filmic' in [v.identifier for v in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Standard'

def hexc(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: ((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92
    return (f(r), f(g), f(b), 1)

def mat(name, hexcolor, rough=0.55, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(hexcolor)
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m

def page_mat():
    m = bpy.data.materials.new('pagina'); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.8
    w = nt.nodes.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'Y'
    w.inputs['Scale'].default_value = 46; w.inputs['Distortion'].default_value = 0.0
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['UV'], w.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.60; ramp.color_ramp.elements[0].color = hexc('#2D3E36')
    ramp.color_ramp.elements[1].position = 0.66; ramp.color_ramp.elements[1].color = hexc('#F1EAD6')
    nt.links.new(w.outputs['Fac'], ramp.inputs['Fac'])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.inputs[0].default_value = 0.28
    mix.inputs[6].default_value = hexc('#F1EAD6')
    nt.links.new(ramp.outputs['Color'], mix.inputs[7]); nt.links.new(mix.outputs[2], b.inputs['Base Color'])
    return m

def box(name, size, loc, material, parent=None, bevel=0.012):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 3
    o.data.materials.append(material)
    if parent: o.parent = parent
    return o

def empty(name, loc):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e); e.location = loc; return e

def key(obj, prop, idx, frame, val, interp='BEZIER'):
    getattr(obj, prop)[idx] = val; obj.keyframe_insert(prop, index=idx, frame=frame)

M_cover = mat('tapa', '#1F5A43', 0.45); M_gold = mat('dorado', '#C4A470', 0.3, 0.9)
M_page = page_mat(); M_cream = mat('crema', '#F1EAD6', 0.8); M_coral = mat('coral', '#E5836F', 0.5)
M_ink = mat('tinta', '#1B261F', 0.6); M_yel = mat('amarillo', '#F0CD5A', 0.5)

W, L, ZH = 2.0, 2.8, 0.34       # ancho, largo y altura de la bisagra
# libro: tapa trasera y bloque de páginas (a la derecha de la bisagra, x de 0 a 2)
box('tapa_trasera', (W, L, 0.06), (W / 2, 0, 0.03), M_cover)
box('lomo', (0.08, L, 0.4), (0.02, 0, 0.2), M_cover)
box('bloque', (W - 0.1, L - 0.12, 0.26), (W / 2 + 0.02, 0, 0.19), M_page, bevel=0.006)
# tapa delantera con su hoja interior: gira alrededor de la bisagra
bis = empty('bisagra_tapa', (0, 0, ZH + 0.03))
box('tapa_delantera', (W, L, 0.06), (W / 2, 0, 0), M_cover, parent=bis)
box('hoja_interior', (W - 0.1, L - 0.12, 0.012), (W / 2 + 0.02, 0, -0.034), M_page, parent=bis, bevel=0)
box('marco_dorado', (W - 0.34, L - 0.34, 0.012), (W / 2, 0, 0.034), M_gold, parent=bis, bevel=0)
box('marco_interior', (W - 0.44, L - 0.44, 0.014), (W / 2, 0, 0.036), M_cover, parent=bis, bevel=0)
# tres páginas que se pasan
paginas = []
for i in range(3):
    e = empty(f'bis_pag{i}', (0, 0, ZH - 0.005 + 0.004 * i))
    box(f'pagina{i}', (W - 0.14, L - 0.16, 0.012), (W / 2 + 0.01, 0, 0), M_page, parent=e, bevel=0)
    paginas.append(e)
# entrada de cine: sale del libro
tk = empty('entrada', (1.0, 0.0, 0.36)); tk.scale = (1.7, 1.7, 1.7)
box('entrada_cuerpo', (0.82, 1.5, 0.025), (0, 0, 0), M_coral, parent=tk, bevel=0.01)
box('entrada_franja', (0.82, 0.16, 0.028), (0, -0.35, 0), M_cream, parent=tk, bevel=0)
# estrella amarilla (prisma de 10 vértices en estrella) y troquel de puntos crema
import bmesh
me = bpy.data.meshes.new('estrella'); bm = bmesh.new()
pts = []
for k in range(10):
    r = 0.17 if k % 2 == 0 else 0.075; ang = math.pi / 2 + k * math.pi / 5
    pts.append(bm.verts.new((r * math.cos(ang), r * math.sin(ang) + 0.3, 0.014)))
bm.faces.new(pts)
bm.to_mesh(me); bm.free()
st = bpy.data.objects.new('estrella', me); bpy.context.collection.objects.link(st); st.parent = tk
sol = st.modifiers.new('s', 'SOLIDIFY'); sol.thickness = 0.025; sol.offset = 1
st.data.materials.append(M_yel)
for k in range(7):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.028, depth=0.034, location=(-0.33 + k * 0.11, -0.52, 0)); d = bpy.context.object
    d.data.materials.append(M_cream); d.parent = tk

# ---- animación (frames 1-120) ----
for o in [bis] + paginas: o.rotation_mode = 'XYZ'
a = math.radians
key(bis, 'rotation_euler', 1, 1, 0); key(bis, 'rotation_euler', 1, 8, 0)
key(bis, 'rotation_euler', 1, 34, a(-176)); key(bis, 'rotation_euler', 1, 40, a(-172))   # rebote al abrir
for i, p in enumerate(paginas):
    s = 44 + i * 9
    key(p, 'rotation_euler', 1, s, 0); key(p, 'rotation_euler', 1, s + 14, a(-173 + i * 0.6))
# la entrada asoma, sube con un pequeño rebote y se queda flotando con balanceo
key(tk, 'location', 2, 66, 0.30); key(tk, 'location', 2, 84, 2.55); key(tk, 'location', 2, 92, 2.2); key(tk, 'location', 2, 120, 2.35); key(tk, 'location', 2, 150, 2.5)
key(tk, 'rotation_euler', 1, 66, 0); key(tk, 'rotation_euler', 1, 92, a(-18)); key(tk, 'rotation_euler', 1, 120, a(-12))
key(tk, 'rotation_euler', 2, 66, 0); key(tk, 'rotation_euler', 2, 120, a(22)); key(tk, 'rotation_euler', 2, 150, a(34))
key(tk, 'rotation_euler', 1, 150, a(-6))
tk.hide_render = True; tk.keyframe_insert('hide_render', frame=65)
tk.hide_render = False; tk.keyframe_insert('hide_render', frame=66)
# (la interpolación por defecto de Blender ya es suave, tipo Bézier)

# ---- cámara con una órbita lenta, luces y fondo ----
cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 54
cam = bpy.data.objects.new('cam', cam_d); bpy.context.collection.objects.link(cam); sc.camera = cam
target = empty('objetivo', (-0.1, 0.0, 1.0))
tc = cam.constraints.new('TRACK_TO'); tc.target = target; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
for f in (1, 75, 150):
    t = (f - 1) / 149; ang = a(-24 + 30 * t); r = 14.0 - 1.6 * t; h = 7.0 - 0.8 * t
    cam.location = (0.0 + math.sin(ang) * r, -math.cos(ang) * r, h)
    cam.keyframe_insert('location', frame=f)
target.location = (-0.1, 0, 1.3); target.keyframe_insert('location', frame=1)
target.location = (-0.1, 0, 2.2); target.keyframe_insert('location', frame=150)
sun = bpy.data.lights.new('sol', 'AREA'); sun.energy = 900; sun.size = 5; sun.color = (1.0, 0.93, 0.82)
so = bpy.data.objects.new('sol', sun); bpy.context.collection.objects.link(so); so.location = (-3.2, -3.5, 6.5)
so.rotation_euler = (a(35), a(-18), a(-25))
fill = bpy.data.lights.new('relleno', 'AREA'); fill.energy = 260; fill.size = 6; fill.color = (0.75, 0.9, 1.0)
fo = bpy.data.objects.new('relleno', fill); bpy.context.collection.objects.link(fo); fo.location = (4, -2.0, 3.2)
fo.rotation_euler = (a(65), a(20), a(55))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = hexc('#2D3E36'); bg.inputs['Strength'].default_value = 1.0
# suelo mate del mismo verde para que se vea sombra suave
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -0.001)); fl = bpy.context.object
fl.is_shadow_catcher = True

for f in range(f0, f1 + 1):
    sc.frame_set(f); sc.render.filepath = os.path.join(out, f'f_{f:04d}.png')
    bpy.ops.render.render(write_still=True)
    print('frame', f, flush=True)
