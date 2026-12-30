# -*- coding: utf-8 -*-
"""Fichas del 4-ene-2027 «¿Cuál no encaja?» (mates, segundo ciclo; sin criterio).
Guía general (2 hojas) + 3 retos de 1 hoja cada uno (pedido por Nico, norma de la pieza «Ensaya la rutina»).
Color: dorado #C4A470 (sin rosa ni coral). Se mira la razón, no el acierto.
Obra: Christopher Danielson, «Which One Doesn't Belong?» (2019). Cuartetos y actividades: idea propia.
Uso: python3 gen.py → PDF en esta carpeta."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'fichas_plantilla'))
from lib_fichas import *
import lib_fichas as LF
CRED01 = 'Me inspiro en Christopher Danielson, «Which One Doesn\'t Belong?». Aplicación a primaria: idea propia.'
LF.CRED = CRED01
LF.PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Mates · Segundo ciclo · Christopher Danielson</span>{LF.NVIMG}</footer>'
TIPO = 'Cuál no encaja'
def vacias(n, k): return [['' for _ in range(k)] for _ in range(n)]

# ---------- RETO 1 · Cuatro números, cuatro razones ----------
T1 = 'Cuatro números, cuatro razones'
r1 = pag(t(1, 'Reto 1: Cuatro números, cuatro razones', TIPO), T1, NF + intro(
    'Mira cada cuarteto y escribe una razón para cada número. No hay una única respuesta: lo que importa es el «porque».',
    'Una razón puede ser: es par, es impar, está en la tabla del 3, es la mitad de otro.',
    ['Que das una razón para cada número', 'Que usas la palabra «porque»'],
    ['Lápiz', 'Esta hoja'])
    + paso(1, 'Tres cuartetos', 'Escribe una razón por cada número.',
           mt(tabla([('Cuarteto', '34%'), ('¿Cuál no encaja?', '22%'), ('Razón (…porque…)', '44%')],
                    [['6 · 9 · 12 · 16', '', ''], ['4 · 10 · 25 · 36', '', ''], ['5 · 10 · 15 · 18', '', '']], 60)))
    + paso(2, 'Mi cuarteto', 'Inventa un cuarteto y di qué número no encaja y por qué.', RENG)
    + antes(['Di una razón para cada número', 'Usé «porque» en cada razón']))

# ---------- RETO 2 · Cuatro formas ----------
T2 = 'Cuatro formas'
r2 = pag(t(2, 'Reto 2: Cuatro formas', TIPO), T2, NF + intro(
    'Dibuja o recorta cuatro figuras: un triángulo, un cuadrado, un círculo y un rombo. Elige cuál no encaja y explica por qué.',
    'Puedes fijarte en los lados, los vértices o si son curvas.',
    ['Que eliges una figura y lo explicas', 'Que usas palabras de forma: lados, vértices, curva'],
    ['Lápiz', 'Tijeras', 'Esta hoja'])
    + paso(1, 'Mis cuatro figuras', 'Dibuja o pega cuatro figuras y marca la que no encaja.',
           mt(tabla([('Figura', '30%'), ('¿Encaja?', '20%'), ('Porque…', '50%')], [[f, '', ''] for f in ['Triángulo', 'Cuadrado', 'Círculo', 'Rombo']], 44)))
    + paso(2, 'Lo explico', 'Explica con tus palabras por qué esa figura no encaja.', RENG)
    + antes(['Dibujé o recorté cuatro figuras', 'Di una razón con palabras de forma']))

# ---------- RETO 3 · Mi cuarteto ----------
T3 = 'Mi cuarteto'
r3 = pag(t(3, 'Reto 3: Mi cuarteto', TIPO), T3, NF + intro(
    'Elige cuatro números y escribe una razón para cada uno. Después, pásale tu cuarteto a otra pareja para que lo juegue.',
    'Si una razón no se sostiene, cambia el número.',
    ['Que das una razón para cada número', 'Que tu cuarteto lo puede jugar otra persona'],
    ['Lápiz', 'Esta hoja'])
    + paso(1, 'Elijo mis cuatro números', 'Escribe cuatro números y su razón.',
           mt(tabla([('Número', '20%'), ('Razón (…porque…)', '80%')], [['', ''] for _ in range(4)], 44)))
    + paso(2, 'Lo juega otra pareja', 'Anota cuál ha elegido la otra pareja y si tu razón se sostiene.', RENG)
    + antes(['Escribí cuatro números con razón', 'Otra pareja lo ha jugado']))

# ---------- GUÍA GENERAL ----------
piezas = [('Proyectar', 'El maestro muestra cuatro números o piezas.'), ('Pensar', 'Un minuto para buscar una razón.'),
          ('Decir', 'Cada pareja dice: «El … no encaja porque …».'), ('Escuchar', 'No se repite la razón de otro.'),
          ('Inventar', 'Cada pareja crea su cuarteto con razón.'), ('Jugar', 'Otra pareja juega el cuarteto.')]
g1 = ('<div class="card borde"><b>¿Cuál no encaja?</b> Cuatro números o piezas, y una pregunta sin respuesta única. Vale cualquiera que dé una razón.</div>'
      '<div class="card"><h3>Qué es</h3>Un juego de mates para segundo ciclo: se mira la razón matemática (par, impar, tabla, mitad, forma), no quién acierta.</div>'
      '<h3>Los seis pasos</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:#C4A470">{i + 1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i, (a, b) in enumerate(piezas)) + '</div>'
      '<div class="card"><h3>Para el maestro</h3>Reto 1: el alumnado escribe una razón por número en tres cuartetos. Reto 2: dibujar o recortar cuatro figuras y explicar cuál no encaja. Reto 3: inventar un cuarteto y que otra pareja lo juegue. Se mira la razón, nunca la rapidez.</div>'
      f'<p><i>{CRED01}</i></p>')
rub = [('Da razón', '1 · 2', 'No da razón.', 'Da una razón a veces.', 'Da razón a cada número.', 'Da razón y la explica con otras palabras.'),
       ('Usa «porque»', '1 · 2 · 3', 'No lo usa.', 'Lo usa con ayuda.', 'Lo usa solo.', 'Lo usa y escucha otras razones.'),
       ('Escucha', '2 · 3', 'No escucha.', 'Escucha si se lo piden.', 'Escucha las razones de otros.', 'Pregunta por las razones de otros.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Conducta</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n, c in [('1 · Empiezo', '#C4A470'), ('2 · Avanzo', '#F0CD5A'), ('3 · Lo consigo', '#8FCFAE'), ('4 · Brillo', '#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i, r in enumerate(rub, 1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por conducta en cada reto y quédate con el que más se repite. Se mira la razón, nunca la rapidez.</p>'
      '<div class="tres"><div class="card">Reto: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Mates · Guía general', 'Cuál no encaja', g1) + pag('Rúbrica', 'Rúbrica de cuál no encaja', g2)

docs = {'mates-cual-no-encaja-guia-general': guia,
        'mates-cual-no-encaja-reto1-cuatro-numeros-cuatro-razones': r1,
        'mates-cual-no-encaja-reto2-cuatro-formas': r2,
        'mates-cual-no-encaja-reto3-mi-cuarteto': r3}
if __name__ == '__main__':
    render(docs, pathlib.Path(__file__).resolve().parent)
