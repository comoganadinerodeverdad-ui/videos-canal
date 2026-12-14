# -*- coding: utf-8 -*-
"""Escena 3D 2 del reel «Me aburro» (frases 9-11: la curiosidad vuelve a despertar).
El cohete de cartón tiembla, enciende la llama entre nubes de humo y despega; pasa entre un tendedero con pinzas de
madera que sujetan estrellas de papel (se balancean al pasar) y sube hacia un cielo de estrellas. 150 fotogramas (5 s).
Momento clave: DESPEGA = 30/30 (se separa del suelo).
Uso: python3 escena_despega.py <carpeta> [pct] [muestras] [f0] [f1]"""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
from cohete import *
N = 150
sc = args(N)
luces_y_fondo(sombra=False)
M = materiales()
suelo_madera(2.6)
raiz = empty('cohete')
bis, punta, aletas, ven, llama = caja_cohete(M, raiz)
for h in bis: h.rotation_mode = 'XYZ'; h.rotation_euler = (a(266), 0, 0)
raiz.rotation_mode = 'XYZ'

# temblor, despegue (acelera) y giro lento
for f in range(1, 31, 2):
    j = .025 * (f / 30); keyv(raiz, 'location', f, (j * math.sin(f * 2.1), j * math.cos(f * 1.7), 0))
keyv(raiz, 'scale', 24, (1, 1, 1)); keyv(raiz, 'scale', 29, (1.06, 1.06, .9)); keyv(raiz, 'scale', 36, (.96, .96, 1.07)); keyv(raiz, 'scale', 44, (1, 1, 1))
for f in range(31, N + 1, 4):
    u = (f - 30) / (N - 30); keyv(raiz, 'location', f, (0, 0, 9.0 * u ** 1.6))
key(raiz, 'rotation_euler', 2, 30, 0); key(raiz, 'rotation_euler', 2, N, a(-120))
keyv(llama, 'scale', 1, (.001,) * 3); keyv(llama, 'scale', 14, (.001,) * 3)
for f in range(17, N + 1, 3):
    g = min(1.0, .3 + (f - 14) / 20) * (1.25 if f > 30 else 1)
    s = g * (1 + .2 * math.sin(f * 1.7) + .1 * math.sin(f * 3.1)); keyv(llama, 'scale', f, (g * (1 - .08 * math.sin(f * 2.3)),) * 2 + (s,))

# nubes de humo crema que se abren por el suelo
random.seed(4); M_humo = mat_real('humo', '#F1EAD6', 'papel', rough=.95)
for i in range(12):
    an = a(i * 30 + random.uniform(-10, 10)); f0 = 14 + i % 4 * 3
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=.35, location=(0, 0, .2)); h = bpy.context.object
    h.data.materials.append(M_humo); bpy.ops.object.shade_smooth()
    r1 = random.uniform(1.4, 2.2)
    keyv(h, 'scale', 1, (.001,) * 3); keyv(h, 'scale', f0, (.001,) * 3); keyv(h, 'scale', f0 + 14, (1.3,) * 3)
    keyv(h, 'location', f0, (.3 * math.cos(an), .3 * math.sin(an), .15)); keyv(h, 'location', f0 + 40, (r1 * math.cos(an), r1 * math.sin(an), .35))
    keyv(h, 'scale', f0 + 60, (.001,) * 3)

# tendedero con pinzas y estrellas de papel (el cohete pasa por el hueco central)
M_cuerda = mat('cuerda', '#F1EAD6', .7); M_pinza = mat_ph('pinza', 'oak_veneer_01', 3)
ZC = 4.6
for lado in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(radius=.018, depth=5.2, location=(lado * 3.3, -.4, ZC), rotation=(0, a(90 + lado * 6), 0))
    bpy.context.object.data.materials.append(M_cuerda)
cols = ['amarillo', 'crema', 'menta', 'amarillo', 'coral', 'crema']
for i, x in enumerate([-3.4, -2.5, -1.6, 1.6, 2.5, 3.4]):
    lado = -1 if x < 0 else 1; z = ZC + (abs(x) - 3.3) * math.tan(a(6)) * -1
    p = empty(f'pinza{i}', (x, -.4, z)); p.rotation_mode = 'XYZ'
    box(f'pinza_a{i}', (.07, .05, .34), (-.03, 0, -.08), M_pinza, p, .01); box(f'pinza_b{i}', (.07, .05, .34), (.03, 0, -.08), M_pinza, p, .01)
    box(f'muelle{i}', (.16, .06, .04), (0, 0, -.02), M['oro'], p, .01)
    st = estrella(f'estrella{i}', .5, M[cols[i]], .04); st.parent = p; st.location = (0, 0, -.72)
    # balanceo: suave al principio; fuerte cuando pasa el cohete (f≈70) y se amortigua
    for f in range(1, N + 1, 3):
        amp = 5 + (28 * math.exp(-(f - 72) / 25) if f >= 66 else 0) * (1.3 - abs(x) / 3.4 * .6)
        key(p, 'rotation_euler', 0, f, a(amp * math.sin(f * .21 + i)))
        key(p, 'rotation_euler', 2, f, a(.5 * amp * math.sin(f * .16 + 2 * i)))

# cielo: estrellitas que brillan arriba
for i in range(26):
    random.seed(100 + i)
    st = estrella(f'cielo{i}', random.uniform(.08, .2), mat(f'brillo{i}', '#F0CD5A', .4, 0, random.uniform(1.5, 3)), .02)
    st.location = (random.uniform(-4.5, 4.5), random.uniform(1, 4), random.uniform(6.5, 13)); st.rotation_euler = (0, random.uniform(0, 6), 0)

cam, obj = camara(38)
realismo(cam, obj, fstop=5)
keyv(cam, 'location', 1, (1.6, -8.5, 2.0)); keyv(cam, 'location', 60, (1.2, -8.8, 3.2)); keyv(cam, 'location', N, (.6, -9.0, 6.4))
keyv(obj, 'location', 1, (0, 0, 1.7)); keyv(obj, 'location', 40, (0, 0, 2.3)); keyv(obj, 'location', 90, (0, 0, 5.0)); keyv(obj, 'location', N, (0, 0, 8.6))
renderizar()
