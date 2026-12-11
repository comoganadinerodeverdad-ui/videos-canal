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

ORIGINAL = 'audio.mp3'   # tu grabación (de produccion/cola/2026-12-15/audio.mp3 o la que mandes al chat)
SR = 48000
# Frase -> trozos (archivo, inicio, fin): la última toma buena de cada frase, en orden del reel.
# SE RELLENA AL LLEGAR EL AUDIO. Si el audio no trae la frase 11 («Lo puedes ver en la web…»), se quita s10_web.
TOMAS = [   # según produccion/cola/2026-12-15/audio_tomas.md: siempre la ÚLTIMA toma de cada parte
    ('s1_gancho',   [(ORIGINAL, 17.35, 22.98), (ORIGINAL, 23.88, 25.05)]),  # 1 (2.ª toma; sin la pausa larga interna)
    ('s2_examen',   [(ORIGINAL, 27.35, 30.70)]),                           # 2
    ('s3_giro',     [(ORIGINAL, 32.95, 35.10)]),                           # 3
    ('s4_salida',   [(ORIGINAL, 35.45, 38.85)]),                           # 4
    ('s5_gusta',    [(ORIGINAL, 39.30, 39.98), (ORIGINAL, 40.70, 42.75)]),  # 5 («Haz eso.» + preguntas)
    ('s6_dudas',    [(ORIGINAL, 43.45, 45.10), (ORIGINAL, 47.00, 49.20)]),  # 6 + 7
    ('s7_dimemas',  [(ORIGINAL, 52.20, 56.15)]),                           # 8
    ('s8_presion',  [(ORIGINAL, 68.10, 71.20)]),                           # 9 (3.ª y última toma)
    ('s9_pregunta', [(ORIGINAL, 75.30, 77.20)]),                           # 10
    ('s10_web',     [(ORIGINAL, 79.30, 82.20)]),                           # 11
    ('s11_credito', [(ORIGINAL, 101.30, 105.60)]),                         # 12 (última toma completa)
]
NIVEL_DB = -21         # volumen medio (con voz) al que se iguala cada frase
PAUSA_INTERNA = 0.38   # entre los dos trozos de una misma frase
PAUSA = 0.68           # entre frases
ADELANTO = 0.25        # la escena nueva entra este tiempo antes de que empiece su frase
FINAL = 1.8            # imagen tras la última palabra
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
    return s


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
