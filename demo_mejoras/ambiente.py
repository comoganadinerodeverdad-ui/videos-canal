"""Ambiente de aula muy bajito bajo la voz (Nico, 12-dic: «pruébalo»). Sintetizado con código, sin descargas.

    python3 ambiente.py <duración> ambiente.wav

- Tono de sala: ruido grave filtrado (aire de una clase vacía), estable y casi inaudible.
- Recreo lejano: murmullo difuso en banda media con subidas y bajadas lentas, como a través de la ventana.
- Algún sonido suelto y suave cada 5–9 s: página, lápiz que toca la mesa o una silla lejos.
montar.sh lo mezcla con AMBIENTE_VOL (0 = sin ambiente).
"""
import sys
import wave

import numpy as np

SR = 48000
rng = np.random.default_rng(11)


def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def rms(x):
    return np.sqrt(np.mean(x ** 2)) + 1e-12


def main():
    dur = float(sys.argv[1]); out = sys.argv[2]
    n = int(dur * SR); t = np.arange(n) / SR
    sala = band(rng.standard_normal(n), 40, 320); sala *= .010 / rms(sala)
    lento = (.55 + .25 * np.sin(2 * np.pi * .11 * t + 1) + .2 * np.sin(2 * np.pi * .043 * t))
    recreo = band(rng.standard_normal(n), 350, 1900) * band(rng.standard_normal(n), 2, 9) * 8
    recreo = band(recreo, 300, 2200); recreo *= .0045 / rms(recreo) * lento
    y = sala + recreo
    # sonidos sueltos
    pos = 2.5
    while pos < dur - 1:
        i = int(pos * SR); tipo = rng.integers(3)
        if tipo == 0:   # página
            m = int(.35 * SR); s = band(rng.standard_normal(m), 1500, 7000) * np.sin(np.pi * np.arange(m) / m) ** 2 * .006
        elif tipo == 1:  # lápiz en la mesa
            m = int(.08 * SR); s = band(rng.standard_normal(m), 900, 4000) * np.exp(-np.arange(m) / (SR * .012)) * .012
        else:            # silla lejos
            m = int(.5 * SR); k = np.arange(m) / SR
            s = np.sin(2 * np.pi * (180 + 60 * k) * k) * band(rng.standard_normal(m), 100, 900) * np.sin(np.pi * k / .5) * .004
        y[i:i + len(s)] += s[:n - i]
        pos += rng.uniform(5, 9)
    y = np.clip(y, -1, 1)
    st = np.stack([y, np.roll(y, 240)], 1)   # un poco de anchura estéreo
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    print(out)


if __name__ == '__main__':
    main()
