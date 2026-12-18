# -*- coding: utf-8 -*-
"""Escena 3D del reel «Eres un genio» (frase 6: «¿Por qué? Porque si falla, teme dejar de ser un genio.»).
La estrella dorada del «diez», de pie sobre un pedestal crema, empieza a tambalearse cada vez más, se vuelca, rueda por el
borde y cae al suelo de madera. 84 fotogramas a 30 fps. Momento clave: CAE = 56/30 (la estrella sale del pedestal).
Uso: python3 escena_estrella.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from piezas import *
N = 84
sc = args(N)
luces_y_fondo()
M = materiales()
M['oro_brillo'] = mat('oro_brillo', '#E8B84A', .22, .9)
suelo_madera(3.4)
# pedestal: columna crema con molduras doradas
ped = empty('pedestal', (-.7, 0, 0))
cilindro('ped_base', .78, .16, (0, 0, .08), M['oro'], ped, rot=(0, 0, 0))
cilindro('ped_col', .6, 1.05, (0, 0, .68), M['crema'], ped, rot=(0, 0, 0))
cilindro('ped_tapa', .78, .14, (0, 0, 1.27), M['oro'], ped, rot=(0, 0, 0))
TOP = 1.34
# estrella dorada gruesa (de pie, de frente a la cámara)
piv = empty('pivote', (-.7, 0, TOP))          # gira sobre la punta de apoyo
st = estrella('estrella', .62, M['oro_brillo'], .26); st.parent = piv; st.location = (0, 0, .58); st.rotation_mode = 'XYZ'
bpy.ops.object.select_all(action='DESELECT')
# brillo: un aro de chispas que da vueltas al principio (aún «es un genio»)
chis = []
for i in range(5):
    c = estrella(f'chispa{i}', .09, M['amarillo'], .04); c.rotation_mode = 'XYZ'; chis.append(c)
for f in range(1, N + 1, 2):
    for i, c in enumerate(chis):
        an = f * .12 + i * 1.257; r = 1.0
        keyv(c, 'location', f, (-.7 + r * math.cos(an), -.3 + .2 * math.sin(an), TOP + .6 + .5 * math.sin(an)))
        s = 1.0 if f < 44 else max(.001, 1 - (f - 44) / 10); keyv(c, 'scale', f, (s, s, s))
# tambaleo creciente (sobre el eje y, de lado a lado) y vuelco hacia la derecha
piv.rotation_mode = 'XYZ'
for f in range(1, 50, 2):
    amp = 3 + 16 * (f / 50) ** 1.6
    key(piv, 'rotation_euler', 1, f, a(amp * math.sin(f * .55)))
key(piv, 'rotation_euler', 1, 50, a(10)); key(piv, 'rotation_euler', 1, 56, a(62))
# sale del pedestal: rueda como una rueda por el borde y cae, rebota en el suelo y se queda tumbada
keyv(piv, 'location', 50, (-.7, 0, TOP)); keyv(piv, 'location', 56, (-.15, 0, TOP + .05))
keyv(piv, 'location', 62, (.4, -.1, .55)); keyv(piv, 'location', 66, (.6, -.2, .62)); keyv(piv, 'location', 72, (.75, -.55, .16))
keyv(piv, 'location', 84, (.8, -.6, .12))
key(piv, 'rotation_euler', 1, 62, a(150)); key(piv, 'rotation_euler', 1, 66, a(190)); key(piv, 'rotation_euler', 1, 72, a(345))
key(piv, 'rotation_euler', 1, 84, a(360))
key(piv, 'rotation_euler', 0, 66, 0); key(piv, 'rotation_euler', 0, 72, a(-62)); key(piv, 'rotation_euler', 0, 84, a(-72))
# polvillo al caer
for i in range(6):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.06, location=(.75, -.35, .05)); s = bpy.context.object; s.data.materials.append(M['polvo'])
    an = a(i * 60); keyv(s, 'location', 72, (.75, -.35, .05)); keyv(s, 'location', 82, (.75 + .6 * math.cos(an), -.35 + .3 * math.sin(an), .2))
    oculto(s, 72); keyv(s, 'scale', 75, (1.3, 1.3, 1.3)); keyv(s, 'scale', 84, (.001, .001, .001))
cam, obj = camara(32)
realismo(cam, obj, fstop=5)
keyv(cam, 'location', 1, (-.3, -5.4, 2.4)); keyv(cam, 'location', N, (0, -4.9, 2.0))
keyv(obj, 'location', 1, (-.5, 0, 1.55)); keyv(obj, 'location', 50, (-.4, 0, 1.5)); keyv(obj, 'location', N, (0, 0, .9))
renderizar()
