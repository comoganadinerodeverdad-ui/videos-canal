"""Cuadra las duraciones de las escenas con tu grabación (voz.wav).

    python3 ajustar_tiempos.py            # analiza voz.wav y reescribe DURACIONES en tiempos.js
    python3 ajustar_tiempos.py --ver      # solo muestra la propuesta, sin tocar nada

Busca los silencios de la grabación (ffmpeg silencedetect) y, para cada cambio de
frase, elige el silencio más cercano a donde debería caer según la longitud de
cada frase. Las palabras clave se recolocan solas dentro de cada escena
(salvo las que hayas fijado a mano en CLAVES).
"""
import re
import subprocess
import sys

FRASES = [
    ('s1_gancho', '¿Y si la nota no es lo que más ayuda a aprender?'),
    ('s2_dos_trabajos', 'Devuelve un trabajo con nota. Ahora devuelve otro solo con un comentario.'),
    ('s3_comparan', 'Con el número, el alumno mira el del compañero y deja de leer.'),
    ('s4_feedback', 'Mariana Morales defiende un feedback que diga qué va bien y qué paso dar después.'),
    ('s5_frase', 'Una frase concreta vale más que un número suelto.'),
    ('s6_reto', 'Esta semana prueba esto: devuelve un trabajo con un solo comentario, sin nota. Y mira qué pasa.'),
    ('s7_credito', 'Me inspiro en Mariana Morales, «La evaluación formativa». Aplicación a primaria: idea propia.'),
]
VOZ = 'voz.wav'
FINAL_EXTRA = 1.2   # segundos de imagen tras la última palabra
RUIDO = '-38dB'     # umbral de silencio; súbelo (p. ej. -32dB) si la grabación tiene ruido de fondo
MIN_SIL = 0.22      # duración mínima de un silencio entre frases
SIGMA = 2.5         # tolerancia (s) respecto a la posición esperada de cada corte
PESO_PAUSA = 1.0    # preferencia por pausas largas
MIN_ESCENA = 2.5    # ninguna escena dura menos de esto


def duracion(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                          '-of', 'csv=p=0', path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def silencios(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af',
                        f'silencedetect=noise={RUIDO}:d={MIN_SIL}', '-f', 'null', '-'],
                       capture_output=True, text=True)
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]
    fin = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    return list(zip(ini, fin))


def main():
    total = duracion(VOZ)
    sil = silencios(VOZ)
    # Inicio y fin reales de la voz
    voz_ini = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    voz_fin = sil[-1][0] if sil and sil[-1][1] >= total - 0.05 else total
    huecos = [(a, b) for a, b in sil if a > voz_ini + .3 and b < voz_fin - .3]

    largos = [len(f) for _, f in FRASES]
    acum, esperados = 0, []
    for n in largos[:-1]:
        acum += n
        esperados.append(voz_ini + (voz_fin - voz_ini) * acum / sum(largos))

    # Elige, en orden, una pausa por cada cambio de frase: cerca de donde se espera
    # (según la longitud de cada frase) y, a igualdad, la pausa más larga.
    # Programación dinámica para que el conjunto de cortes sea el mejor posible.
    k, n = len(esperados), len(huecos)
    mid = [(a + b) / 2 for a, b in huecos]
    lon = [b - a for a, b in huecos]
    coste = lambda j, i: ((mid[i] - esperados[j]) / SIGMA) ** 2 - PESO_PAUSA * lon[i]
    INF = float('inf')
    if n >= k:
        dp = [[INF] * n for _ in range(k)]
        prev = [[-1] * n for _ in range(k)]
        for i in range(n):
            dp[0][i] = coste(0, i)
        for j in range(1, k):
            for i in range(j, n):
                for h in range(j - 1, i):
                    if mid[i] - mid[h] < MIN_ESCENA:
                        continue
                    c = dp[j - 1][h] + coste(j, i)
                    if c < dp[j][i]:
                        dp[j][i], prev[j][i] = c, h
        i = min(range(n), key=lambda x: dp[k - 1][x])
        elegidos = []
        for j in range(k - 1, -1, -1):
            elegidos.append(i)
            i = prev[j][i]
        elegidos.reverse()
        # La escena nueva entra justo antes de que empiece la siguiente frase
        cortes = [huecos[i][1] - 0.08 for i in elegidos]
    else:
        print('  Aviso: hay menos pausas que cambios de frase; se reparte por longitud de frase.')
        cortes = esperados

    bordes = [0.0] + cortes + [voz_fin + FINAL_EXTRA]
    dur = [round(bordes[i + 1] - bordes[i], 2) for i in range(len(FRASES))]

    print(f'Voz: {total:.2f} s (habla de {voz_ini:.2f} a {voz_fin:.2f} s) · {len(huecos)} pausas detectadas')
    for (sid, frase), d, b in zip(FRASES, dur, bordes):
        print(f'  {sid:16s} empieza {b:6.2f} s  dura {d:5.2f} s   {frase[:48]}…')
    tot = sum(dur)
    print(f'Total del reel: {tot:.2f} s')
    if not 45 <= tot <= 50:
        print('  Aviso: queda fuera de 45–50 s.')
    if voz_ini > .35:
        print(f'  Aviso: la voz empieza en {voz_ini:.2f} s; recorta el silencio inicial para que arranque en el segundo cero.')

    if '--ver' in sys.argv:
        return
    js = open('tiempos.js', encoding='utf-8').read()
    bloque = 'window.DURACIONES = {\n' + ''.join(
        f'  {sid + ":":17s}{d:5.2f},  // {frase}\n' for (sid, frase), d in zip(FRASES, dur)) + '};\n'
    js = re.sub(r'(// <DURACIONES>\n).*?(// </DURACIONES>)', lambda m: m.group(1) + bloque + m.group(2), js, flags=re.S)
    open('tiempos.js', 'w', encoding='utf-8').write(js)
    print('tiempos.js actualizado. Ahora: ./montar.sh')


if __name__ == '__main__':
    main()
