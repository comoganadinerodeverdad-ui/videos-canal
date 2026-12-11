# -*- coding: utf-8 -*-
"""Short de YouTube (1080x1920, 30 fps, ~35 s) a partir de las 10 diapositivas de un carrusel.
Uso: python3 build_short.py <carpeta_diapositivas> <prefijo> <salida.mp4> <semilla_musica>
Cada fotograma es función del tiempo: zoom lento (3,5 %), empuje lateral entre diapositivas, fondo desenfocado.
Música propia sintetizada con numpy (pad + arpegio suave + swish en cada cambio)."""
import sys, subprocess, numpy as np, cv2, wave, os, tempfile
carpeta, pref, salida, semilla = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
W, H, FPS, TR = 1080, 1920, 30, 0.38
DUR = [2.8, 4.8, 3.8, 3.2, 3.2, 3.2, 3.6, 3.8, 3.8, 3.2]   # segundos por diapositiva
START = np.cumsum([0] + DUR[:-1]); TOTAL = float(sum(DUR))
FG_H = int(round(1280 * W / 1024)); Y0 = (H - FG_H) // 2 - 30   # 1350 de alto, centrada un poco hacia arriba

fg, bg = [], []
for i in range(10):
    im = cv2.imread(f"{carpeta}/{pref}_{i+1:02d}.jpg")
    f = cv2.resize(im, (W, FG_H), interpolation=cv2.INTER_CUBIC)
    fg.append(f)
    b = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)
    b = cv2.GaussianBlur(b, (0, 0), 38)
    bg.append((b * 0.42 + np.array([45, 62, 54]) * 0.58).astype(np.uint8))   # tinte verde #2D3E36 (BGR)

def escena(i, t):
    """Fotograma completo de la diapositiva i en su tiempo local t."""
    z = 1.0 + 0.035 * min(1, max(0, t / DUR[i]))
    M = np.array([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * FG_H / 2]], dtype=np.float32)
    f = cv2.warpAffine(fg[i], M, (W, FG_H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    out = bg[i].copy()
    # sombra suave bajo la diapositiva
    out[Y0 + 10:Y0 + FG_H + 10, :] = (out[Y0 + 10:Y0 + FG_H + 10, :] * 0.8).astype(np.uint8)
    out[Y0:Y0 + FG_H, :] = f
    # barra de progreso fina arriba (dentro de la zona segura de YouTube, sin texto)
    return out

def frame(T):
    i = int(np.searchsorted(START, T, side='right') - 1); i = min(max(i, 0), 9)
    tl = T - START[i]
    if i < 9 and tl > DUR[i] - TR:                       # empuje hacia la siguiente
        p = (tl - (DUR[i] - TR)) / TR; p = p * p * (3 - 2 * p)
        A = escena(i, tl); B = escena(i + 1, 0.0)
        off = int(round(p * W)); o = np.empty_like(A)
        o[:, :W - off] = A[:, off:]; o[:, W - off:] = B[:, :off]
        out = o
    else:
        out = escena(i, tl)
    # progreso
    cv2.rectangle(out, (0, 0), (int(W * T / TOTAL), 8), (112, 164, 196), -1)   # dorado #C4A470 (BGR)
    return out

# ---------- música ----------
SR = 48000
rng = np.random.default_rng(semilla)
n = int(SR * (TOTAL + 0.5)); t = np.arange(n) / SR
def nota(m): return 440.0 * 2 ** ((m - 69) / 12)
prog = [[0, 4, 7, 11], [-3, 0, 4, 7], [-7, -3, 0, 4], [-5, -1, 2, 7]] if semilla % 2 else [[0, 3, 7, 10], [-4, 0, 3, 7], [-2, 2, 5, 9], [-5, -1, 2, 5]]
base = 55 + (semilla % 5)            # tónica distinta por semilla
bar = 60.0 / (84 + 6 * (semilla % 3)) * 4
mus = np.zeros(n)
for k in range(int(TOTAL / bar) + 2):
    acorde = prog[k % 4]; a = int(k * bar * SR); b = min(n, int((k + 1) * bar * SR + 0.8 * SR))
    tt = (np.arange(a, b) - a) / SR
    env = np.minimum(1, tt / 0.9) * np.exp(-np.maximum(0, tt - bar) * 3.0)
    for m in acorde:
        for det in (-0.0015, 0.0015):
            mus[a:b] += 0.05 * env * np.sin(2 * np.pi * nota(base + m) * (1 + det) * tt)
    mus[a:b] += 0.06 * env * np.sin(2 * np.pi * nota(base + acorde[0] - 12) * tt)
    paso = bar / 8                                        # arpegio suave
    for j in range(8):
        s = int((k * bar + j * paso) * SR)
        if s >= n: break
        m = acorde[[0, 2, 1, 3, 2, 1, 3, 2][j]] + 12
        e = min(n, s + int(0.55 * SR)); tq = np.arange(e - s) / SR
        mus[s:e] += 0.07 * np.exp(-tq * 7) * (np.sin(2 * np.pi * nota(base + m) * tq) + 0.3 * np.sin(4 * np.pi * nota(base + m) * tq))
sw = np.zeros(n)                                          # swish en cada empuje
for i in range(9):
    s = int((START[i] + DUR[i] - TR) * SR); e = min(n, s + int(0.45 * SR)); L = e - s
    ruido = rng.standard_normal(L); env = np.sin(np.linspace(0, np.pi, L)) ** 2
    ruido = np.convolve(ruido, np.ones(18) / 18, mode='same')   # paso bajo suave
    sw[s:e] += 0.09 * ruido * env
    pop = np.arange(int(0.12 * SR)) / SR
    sw[e - len(pop):e] += 0.05 * np.sin(2 * np.pi * 620 * pop) * np.exp(-pop * 30)
x = mus + sw
x *= np.minimum(1, t / 0.6) * np.minimum(1, np.maximum(0, (TOTAL + 0.3 - t)) / 1.6)   # fundido de entrada y salida
x = x / (np.max(np.abs(x)) + 1e-9) * 0.5
st = np.stack([x, np.roll(x, 40)], 1)                       # un pelín de ancho estéreo
wav = tempfile.mktemp(suffix='.wav')
with wave.open(wav, 'wb') as w_:
    w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR)
    w_.writeframes((st * 32767).astype('<i2').tobytes())

# ---------- vídeo ----------
nf = int(round(TOTAL * FPS))
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-i', wav, '-t', f'{TOTAL:.2f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                      '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', salida], stdin=subprocess.PIPE)
for k in range(nf):
    p.stdin.write(frame(k / FPS).tobytes())
p.stdin.close(); p.wait(); os.remove(wav)
print('ok', salida, TOTAL)
