"""Prueba (12-dic): personajes recortados que andan de verdad, como marionetas articuladas.
Cada recorte se parte en cuerpo y dos piernas (corte a la altura de la cadera); las piernas giran desde la cadera
con pasos alternos y el cuerpo sube y baja. 4 s a 30 fps sobre el aula. Sin modelos de vídeo: solo código."""
import math, os, subprocess
from PIL import Image
P = '/home/user/videos-canal/reel_feedback/personaje/'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frames'); os.makedirs(OUT, exist_ok=True)
FPS, N = 30, 120
bg = Image.open(P + 'aula.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS)
logo = Image.open('/home/user/videos-canal/reel_feedback/assets/logo_nv.png').convert('RGBA').resize((110, 110), Image.LANCZOS)

def marioneta(nombre, cadera, hueco, alto):
    im = Image.open(P + nombre + '.png').convert('RGBA')
    k = alto / im.height; im = im.resize((round(im.width * k), alto), Image.LANCZOS)
    w, h = im.size; hy = round(cadera * h); cx = round(hueco * w); sol = round(.035 * h)
    cuerpo = im.crop((0, 0, w, hy))
    piernas = []
    for x0, x1 in ((0, cx), (cx, w)):
        p = Image.new('RGBA', (w, h - hy + sol), (0, 0, 0, 0)); p.paste(im.crop((x0, hy - sol, x1, h)), (x0, 0))
        piernas.append((p, ((x0 + x1) / 2, 0)))
    return dict(cuerpo=cuerpo, piernas=piernas, w=w, h=h, hy=hy, sol=sol)

def pegar(lienzo, m, x, pie_y, fase, anda, escala=1.0):
    """x, pie_y = centro de los pies en pantalla. fase en ciclos de paso."""
    w, h, hy = m['w'], m['h'], m['hy']
    ang = 17 * math.sin(2 * math.pi * fase) * anda
    sube = 10 * abs(math.sin(2 * math.pi * fase)) * anda          # el cuerpo sube en cada paso
    capa = Image.new('RGBA', (w + 200, h + 60), (0, 0, 0, 0)); ox = 100
    for i, (p, (px, py)) in enumerate(m['piernas']):
        a = ang if i == 0 else -ang
        r = p.rotate(a, resample=Image.BICUBIC, center=(px, py + m['sol']), expand=False)
        capa.alpha_composite(r, (ox, hy - m['sol'] + 20 - round(sube * .3)))
    cu = m['cuerpo'].rotate(1.8 * math.sin(2 * math.pi * fase) * anda, resample=Image.BICUBIC, center=(w / 2, hy))
    capa.alpha_composite(cu, (ox, 20 - round(sube)))
    if escala != 1: capa = capa.resize((round(capa.width * escala), round(capa.height * escala)), Image.LANCZOS)
    # sombra en el suelo
    sx = round(w * .55 * escala); sh = Image.new('RGBA', (sx, max(4, round(22 * escala))), (27, 38, 31, 0))
    from PIL import ImageDraw; ImageDraw.Draw(sh).ellipse((0, 0, sh.width - 1, sh.height - 1), fill=(27, 38, 31, 110))
    lienzo.alpha_composite(sh, (round(x - sx / 2), round(pie_y - sh.height / 2)))
    lienzo.alpha_composite(capa, (round(x - capa.width / 2), round(pie_y - (h + 20) * escala)))

maestro = marioneta('maestro_explica', .655, .5, 760)
nino = marioneta('nino_mira', .70, .5, 560)
ease = lambda p: p * p * (3 - 2 * p)
for f in range(N):
    t = f / FPS; fr = bg.copy().convert('RGBA')
    # niño: desde el fondo a la derecha hasta delante (se hace más grande); maestro: entra por la izquierda
    pn = ease(min(1, t / 3.0)); an = 1 if t < 3.0 else max(0, 1 - (t - 3.0) / .25)
    pegar(fr, nino, 900 - 140 * pn, 1180 + 380 * pn, t * 1.9, an, .62 + .38 * pn)
    pm = ease(min(1, t / 3.2)); am = 1 if t < 3.2 else max(0, 1 - (t - 3.2) / .25)
    pegar(fr, maestro, -120 + 450 * pm, 1600, t * 1.7, am)
    fr.alpha_composite(logo, (977 - 55, 1620 - 55))
    fr.convert('RGB').save(f'{OUT}/f_{f:04d}.jpg', quality=92)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{OUT}/f_%04d.jpg', '-c:v', 'libx264', '-crf', '18',
                '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(os.path.dirname(OUT), 'prueba_andar.mp4')], check=True)
print('ok')
