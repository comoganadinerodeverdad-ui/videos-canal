"""Monta voz.wav a partir de tus grabaciones y cuadra los tiempos del reel.

    python3 preparar_voz.py

1. Para cada frase toma la última toma buena (TOMAS: archivo y segundos de inicio y fin;
   cuando una frase tiene dos trozos se cogen los dos) e iguala su volumen al del resto.
2. Recorta cada trozo al habla real, une todo con pausas naturales (PAUSA) y guarda voz.wav,
   con la voz empezando en el segundo cero.
3. Reescribe en tiempos.js el bloque <DURACIONES> (duración de cada escena) y los
   tramos con voz de cada escena, que la página usa para colocar las palabras clave.
"""
import json
import re
import subprocess
import wave

import numpy as np

ORIGINAL = 'audio.mp3'   # audio de Nico del 31-dic (tomas en produccion/cola/2027-01-05/audio_tomas.md)
SR = 48000
# Frase -> trozos (archivo, inicio, fin): la última toma buena de cada frase, en orden del reel
TOMAS = [
    ('s1_gancho', [(ORIGINAL, 0.30, 8.20)]),
    ('s2_mitad', [(ORIGINAL, 17.26, 20.44)]),
    ('s3_octavos', [(ORIGINAL, 23.39, 31.14)]),
    ('s4_equivalentes', [(ORIGINAL, 32.27, 36.20)]),
    ('s5_pizza', [(ORIGINAL, 68.36, 74.31)]),
    ('s6_taza', [(ORIGINAL, 84.02, 90.57)]),
    ('s7_tiempo', [(ORIGINAL, 99.07, 106.13)]),
    ('s8_mismo', [(ORIGINAL, 108.02, 109.96)]),
    ('s9_credito', [(ORIGINAL, 127.05, 130.58)]),
    ('s10_pizza16', [(ORIGINAL, 132.60, 138.32)]),
]
NIVEL_DB = -21         # volumen medio (con voz) al que se iguala cada frase
PAUSA_INTERNA = 0.20   # entre los dos trozos de una misma frase
PAUSA = 0.40           # entre frases (antes 0,68: se recortan los silencios muertos, orden de Nico)
MAX_HUECO = 0.28       # dentro de una frase, un silencio mayor se acorta a esto (lo que no dice nada se quita)
ADELANTO = 0.25        # la escena nueva entra este tiempo antes de que empiece su frase
FINAL = 3.0         # imagen tras la última palabra: tarjeta final con el crédito completo            # imagen tras la última palabra
UMBRAL_DB = -40        # por debajo, se considera silencio


def cargar(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def db_frames(x, hop):
    n = len(x) // hop
    fr = x[:n * hop].reshape(n, hop)
    return 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)


def recortar_habla(x, a, b):
    """Ajusta [a,b] al primer y último instante con voz e iguala su volumen."""
    seg = x[int(a * SR):int(b * SR)]
    hop = SR // 100
    d = db_frames(seg, hop)
    on = np.where(d > UMBRAL_DB)[0]
    i0 = max(0, on[0] - 6) * hop            # 60 ms antes
    i1 = min(len(seg), (on[-1] + 14) * hop)  # 140 ms después
    s = seg[i0:i1].copy()
    dv = db_frames(s, hop)
    nivel = 10 * np.log10(np.mean(10 ** (dv[dv > UMBRAL_DB] / 10)))
    s *= 10 ** ((NIVEL_DB - nivel) / 20)
    f = int(.012 * SR)
    s[:f] *= np.linspace(0, 1, f)
    s[-f:] *= np.linspace(1, 0, f)
    return comprimir_pausas(s)


def comprimir_pausas(s, maxh=MAX_HUECO):
    """Acorta a maxh los silencios de dentro de la frase (más largos que eso), quitando su parte central."""
    hop = SR // 100
    d = db_frames(s, hop) > UMBRAL_DB
    keep = np.ones(len(s), bool)
    n, lim = len(d), int(maxh * 100)
    i = 0
    while i < n:
        if not d[i]:
            j = i
            while j < n and not d[j]:
                j += 1
            if i > 0 and j < n and j - i > lim:
                exceso = (j - i) - lim
                a = (i + lim // 2) * hop
                keep[a:a + exceso * hop] = False
            i = j
        else:
            i += 1
    return s[keep]


def tramos_con_voz(s, t0):
    """Intervalos [ini, fin] (s, relativos a t0) con voz, cada 10 ms."""
    hop = SR // 100
    d = db_frames(s, hop) > UMBRAL_DB
    out, ini = [], None
    for i, v in enumerate(d):
        if v and ini is None:
            ini = i
        if not v and ini is not None:
            if i - ini >= 4:
                out.append([round(t0 + ini / 100, 2), round(t0 + i / 100, 2)])
            ini = None
    if ini is not None:
        out.append([round(t0 + ini / 100, 2), round(t0 + len(d) / 100, 2)])
    return out


def main():
    audios = {}
    partes, frases = [], []
    t = 0.0
    for k, (sid, trozos) in enumerate(TOMAS):
        if k:
            partes.append(np.zeros(int(PAUSA * SR), np.float32))
            t += PAUSA
        ini = t
        tramos = []
        for j, (archivo, a, b) in enumerate(trozos):
            x = audios.setdefault(archivo, cargar(archivo))
            if j:
                partes.append(np.zeros(int(PAUSA_INTERNA * SR), np.float32))
                t += PAUSA_INTERNA
            s = recortar_habla(x, a, b)
            tramos += tramos_con_voz(s, t)
            partes.append(s)
            t += len(s) / SR
        frases.append((sid, ini, t, tramos))
    partes.append(np.zeros(int(FINAL * SR), np.float32))
    voz = np.concatenate(partes)
    total = len(voz) / SR

    pcm = (np.clip(voz / max(1e-6, np.abs(voz).max()) * .89, -1, 1) * 32767).astype('<i2')
    with wave.open('voz.wav', 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())

    # Límites de escena: cada una entra ADELANTO s antes de su frase (la primera, en 0)
    bordes = [0.0] + [max(0, f[1] - ADELANTO) for f in frases[1:]] + [total]
    dur = [round(bordes[i + 1] - bordes[i], 3) for i in range(len(frases))]
    voz_js = {sid: [[round(a - bordes[i], 2), round(b - bordes[i], 2)] for a, b in tr]
              for i, (sid, _, _, tr) in enumerate(frases)}
    # Envolvente de la voz a 30 fps (0-1), para que el maestro "hable"
    hop = SR // 30
    env = db_frames(voz, hop)
    env = np.clip((env + 45) / 30, 0, 1)
    env_js = ''.join('0123456789'[min(9, int(v * 9.99))] for v in env)

    print(f'voz.wav: {total:.2f} s')
    for (sid, ini, fin, _), d in zip(frases, dur):
        print(f'  {sid:16s} voz {ini:6.2f}–{fin:6.2f} s · escena {d:5.2f} s')

    js = open('tiempos.js', encoding='utf-8').read()
    bloque = 'window.DURACIONES = {\n' + ''.join(f'  {sid}: {d},\n' for (sid, *_), d in zip(frases, dur)) + '};\n'
    bloque += '// Tramos con voz de cada escena (s desde su inicio) y envolvente de la voz a 30 fps\n'
    bloque += 'window.VOZ = ' + json.dumps(voz_js) + ';\n'
    bloque += f"window.VOZ_ENV = '{env_js}';\n"
    js = re.sub(r'(// <DURACIONES>\n).*?(// </DURACIONES>)', lambda m: m.group(1) + bloque + m.group(2), js, flags=re.S)
    open('tiempos.js', 'w', encoding='utf-8').write(js)
    print('tiempos.js actualizado.')


if __name__ == '__main__':
    main()
