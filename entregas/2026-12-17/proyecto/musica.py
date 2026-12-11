"""Música de fondo original, generada por código (sin muestras ni descargas).

    python3 musica.py <duración_en_segundos> musica.wav

Piano eléctrico suave en arpegios + colchón de acordes + bajo redondo, a 78 bpm,
progresión Fa maj7 - La m7 - Re m7 - Do maj7. Normalizada a -1 dBFS: el volumen
final (bajo, por debajo de la voz) se ajusta en montar.sh.
"""
import sys
import wave
import numpy as np

SR = 44100
dur = float(sys.argv[1]) if len(sys.argv) > 1 else 48.0
out = sys.argv[2] if len(sys.argv) > 2 else 'musica.wav'

rng = np.random.default_rng(11)
BPM = 78
BEAT = 60 / BPM
BAR = 4 * BEAT
N = int((dur + 3) * SR)
L = np.zeros(N)
R = np.zeros(N)

CHORDS = [[53, 57, 60, 64],   # Fa maj7
          [57, 60, 64, 67],   # La m7
          [50, 53, 57, 60],   # Re m7
          [48, 52, 55, 59]]   # Do maj7


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def add(buf, start, sig):
    s = int(start * SR)
    if s >= N:
        return
    e = min(N, s + len(sig))
    buf[s:e] += sig[:e - s]


n_bars = int(dur / BAR) + 2

# Colchón de acordes (aditivo, con ligera desafinación entre canales)
for b in range(n_bars):
    ch = CHORDS[b % 4]
    length = BAR + 1.4
    t = np.arange(int(length * SR)) / SR
    env = np.clip(t / 0.9, 0, 1) * np.clip((length - t) / 1.2, 0, 1)
    for m in ch:
        f = hz(m)
        for det, buf in ((1.0025, L), (0.9975, R)):
            sig = sum(a * np.sin(2 * np.pi * f * h * det * t + rng.uniform(0, 6.28))
                      for h, a in ((1, 1.0), (2, .22), (3, .06)))
            add(buf, b * BAR, .045 * env * sig)

# Arpegio tipo piano eléctrico (corcheas), alternando panorama
pattern = [0, 1, 2, 3, 2, 1, 2, 3]
for b in range(n_bars):
    ch = CHORDS[b % 4]
    for i, k in enumerate(pattern):
        start = b * BAR + i * BEAT / 2
        f = hz(ch[k] + 12)
        t = np.arange(int(1.6 * SR)) / SR
        env = np.minimum(1, t / .006) * np.exp(-t * 3.2)
        tone = np.sin(2 * np.pi * f * t) + .28 * np.sin(4 * np.pi * f * t) * np.exp(-t * 6) \
            + .08 * np.sin(6 * np.pi * f * t) * np.exp(-t * 9)
        vel = .10 * (1.0 if i % 2 == 0 else .72) * rng.uniform(.85, 1.0)
        pan = .5 + .25 * np.sin(i * 1.3 + b)
        add(L, start, vel * (1 - pan) * 2 * env * tone)
        add(R, start, vel * pan * 2 * env * tone)

# Bajo: fundamental en los tiempos 1 y 3
for b in range(n_bars):
    root = CHORDS[b % 4][0] - 12
    for beat in (0, 2):
        f = hz(root)
        t = np.arange(int(1.5 * SR)) / SR
        env = np.minimum(1, t / .015) * np.exp(-t * 2.2)
        sig = .16 * env * (np.sin(2 * np.pi * f * t) + .15 * np.sin(4 * np.pi * f * t))
        add(L, b * BAR + beat * BEAT, sig)
        add(R, b * BAR + beat * BEAT, sig)

# Eco ping-pong suave (sensación de espacio)
d1, d2 = int(.75 * BEAT * SR), int(1.5 * BEAT * SR)
L2, R2 = L.copy(), R.copy()
L2[d1:] += .22 * R[:-d1]
R2[d1:] += .22 * L[:-d1]
L2[d2:] += .10 * L[:-d2]
R2[d2:] += .10 * R[:-d2]
L, R = L2, R2

# Recorte a la duración, fundidos y normalización
n = int(dur * SR)
L, R = L[:n], R[:n]
t = np.arange(n) / SR
fade = np.clip(t / 1.2, 0, 1) * np.clip((dur - t) / 2.0, 0, 1)
L *= fade
R *= fade
peak = max(np.abs(L).max(), np.abs(R).max())
g = 0.89 / peak
stereo = np.stack([L * g, R * g], axis=1)
pcm = (np.clip(stereo, -1, 1) * 32767).astype('<i2')
with wave.open(out, 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print(f'Música: {out} ({dur:.2f} s)')
