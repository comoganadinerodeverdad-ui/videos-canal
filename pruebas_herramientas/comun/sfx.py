"""Efectos de sonido del reel, sintetizados con código (sin muestras ni descargas).

    python3 sfx.py <duración> eventos.json sfx.wav

eventos.json lo escribe capturar.js: [{t, tipo, dur}], con cada efecto en el instante exacto
de su animación. Tipos: whoosh, swish, pop, stamp, paper, scribble, chalk, ding, sparkle, boing, fall.
"""
import json
import sys
import wave

import numpy as np

SR = 48000
rng = np.random.default_rng(5)


def noise(n):
    return rng.standard_normal(n)


def band(x, lo, hi):
    """Filtro paso banda por FFT."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def env(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))


def norm(x, g):
    return g * x / (np.abs(x).max() + 1e-9)


def whoosh(d=.42):
    n = int(d * SR)
    t = np.arange(n) / SR
    lo, hi = band(noise(n), 200, 1200), band(noise(n), 1500, 6000)
    k = t / d
    shape = np.sin(np.pi * k) ** 2
    return norm((lo * (1 - k) + hi * k) * shape, .30)


def swish(d=.22):
    n = int(d * SR)
    t = np.arange(n) / SR
    return norm(band(noise(n), 2500, 9000) * np.sin(np.pi * t / d) ** 3, .16)


def pop():
    n = int(.12 * SR)
    t = np.arange(n) / SR
    f = 900 * np.exp(-t * 28) + 380
    ph = 2 * np.pi * np.cumsum(f) / SR
    return norm(np.sin(ph) * env(n, .002, .035), .32)


def stamp():
    n = int(.45 * SR)
    t = np.arange(n) / SR
    f = 110 * np.exp(-t * 9) + 48
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .12)
    hit = band(noise(n), 80, 2500) * env(n, .001, .018)
    return norm(body + .8 * hit, .62)


def paper():
    n = int(.18 * SR)
    return norm(band(noise(n), 1800, 7000) * env(n, .004, .05), .18)


def scribble(d):
    n = max(1, int(d * SR))
    t = np.arange(n) / SR
    am = .55 + .45 * np.sin(2 * np.pi * 9 * t + 2 * np.sin(2 * np.pi * 2.3 * t))
    x = band(noise(n), 2500, 6500) * am * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .05)
    return norm(x, .085)


def chalk(d):
    n = max(1, int(d * SR))
    t = np.arange(n) / SR
    am = .5 + .5 * np.abs(np.sin(2 * np.pi * 6 * t))
    squeak = .25 * np.sin(2 * np.pi * (2400 + 300 * np.sin(2 * np.pi * 5 * t)) * t)
    x = (band(noise(n), 3000, 9000) + squeak) * am * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .05)
    return norm(x, .07)


def ding(f0=1320, g=.17):
    n = int(.9 * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t * (3 + 2 * m)) for m, a in ((1, 1), (2.76, .4), (5.4, .15)))
    return norm(x * np.minimum(1, t / .002), g)


def sparkle():
    out = np.zeros(int(.7 * SR))
    for i, f in enumerate((1760, 2350, 2790, 3520)):
        d = ding(f, .07)
        s = int(i * .07 * SR)
        out[s:s + len(d)] += d[:len(out) - s]
    return out


def boing():
    n = int(.25 * SR)
    t = np.arange(n) / SR
    f = 260 + 520 * t / .25 + 30 * np.sin(2 * np.pi * 18 * t)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .005, .09), .14)


def fall():
    n = int(.6 * SR)
    t = np.arange(n) / SR
    f = 900 * np.exp(-t * 3) + 120
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .01, .3), .10)


GEN = {'whoosh': lambda d: whoosh(), 'swish': lambda d: swish(), 'pop': lambda d: pop(), 'stamp': lambda d: stamp(),
       'paper': lambda d: paper(), 'scribble': scribble, 'chalk': chalk, 'ding': lambda d: ding(),
       'sparkle': lambda d: sparkle(), 'boing': lambda d: boing(), 'fall': lambda d: fall()}


def aplauso(d=1.5):
    """Aplauso de una clase: muchas palmadas cortas al azar, que se apagan al final."""
    n = int(d * SR); x = np.zeros(n)
    golpe = band(noise(int(.025 * SR)), 900, 5000) * env(int(.025 * SR), .001, .006)
    for k in range(int(d * 38)):
        s0 = int(rng.uniform(0, d - .05) * SR); x[s0:s0 + len(golpe)] += golpe * rng.uniform(.4, 1)
    x *= np.minimum(1, np.arange(n) / (.15 * SR)) * np.minimum(1, (n - np.arange(n)) / (.5 * SR))
    return norm(x, .16)


GEN['aplauso'] = aplauso

def main():
    dur, ev_path, out = float(sys.argv[1]), sys.argv[2], sys.argv[3]
    eventos = json.load(open(ev_path))
    n = int(dur * SR)
    L, R = np.zeros(n + SR), np.zeros(n + SR)
    for e in eventos:
        x = GEN[e['tipo']](e.get('dur') or .4)
        s = int(e['t'] * SR)
        pan = .5 + .2 * np.sin(e['t'] * 3.1)   # ligera variación izquierda/derecha
        L[s:s + len(x)] += x * (1 - pan) * 2 * .7
        R[s:s + len(x)] += x * pan * 2 * .7
    st = np.stack([L[:n], R[:n]], 1)
    pcm = (np.clip(st, -1, 1) * 32767).astype('<i2')
    with wave.open(out, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f'Efectos: {out} ({len(eventos)} sonidos)')


if __name__ == '__main__':
    main()
