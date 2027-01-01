# -*- coding: utf-8 -*-
"""Fichas del 6-ene-2027 «Espera tres segundos» (recurso para maestros, tercer ciclo; sin criterio).
Guía general (2 hojas) + 3 retos de 1 hoja cada uno (misma norma que «¿Cuál no encaja?»).
Color: dorado #C4A470 (sin rosa ni coral). Se mira la espera y la respuesta, nunca la rapidez.
Autora: Mary Budd Rowe, «Wait Time: Slowing Down May Be a Way of Speeding Up» (1986). Actividades: idea propia.
Uso: python3 gen.py → PDF en esta carpeta."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'fichas_plantilla'))
from lib_fichas import *
import lib_fichas as LF
CRED01 = 'Me inspiro en Mary Budd Rowe, «Wait Time: Slowing Down May Be a Way of Speeding Up». Aplicación a primaria: idea propia.'
LF.CRED = CRED01
LF.PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Recurso para maestros · Tercer ciclo · Mary Budd Rowe</span>{LF.NVIMG}</footer>'
TIPO = 'Espera tres segundos'

# ---------- RETO 1 · Mi registro de una semana (para el maestro) ----------
T1 = 'Mi registro de una semana'
r1 = pag(t(1, 'Reto 1: Mi registro de una semana', TIPO), T1, NF + intro(
    'Durante una semana, anota cada día quién contesta a tus preguntas y cómo se reparten las respuestas. Hazlo en una sola clase, la misma cada día.',
    'Marca una raya por cada alumno que habla. Si alguien habla dos veces, marca dos rayas.',
    ['Que anotas cada día quién habla', 'Que miras si aparecen más voces con la espera'],
    ['Lápiz', 'Esta hoja'])
    + paso(1, 'Mi semana', 'Anota cada día cuántas preguntas haces, cuántas voces distintas hablan y cuántas respuestas son largas (más de una frase).',
           mt(tabla([('Día', '16%'), ('Preguntas', '16%'), ('Voces distintas', '22%'), ('Respuestas largas', '22%'), ('Notas', '24%')],
                    [[d, '', '', '', ''] for d in ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes']], 36)))
    + paso(2, 'Lo que veo', 'Al final de la semana, ¿hablan más voces? ¿Las respuestas son más largas?', RENG)
    + antes(['Anoté los cinco días', 'Miré si hablan más voces']))

# ---------- RETO 2 · Pienso, comparto, cuento (para el alumnado) ----------
T2 = 'Pienso, comparto, cuento'
r2 = pag(t(2, 'Reto 2: Pienso, comparto, cuento', TIPO), T2, NF + intro(
    'Después de una pregunta, piensa en silencio, coméntalo con tu pareja y cuéntalo a la clase. Anota tu respuesta antes y después de pensar.',
    'No hay una única respuesta: lo que importa es que pienses antes de contestar.',
    ['Que piensas antes de contestar', 'Que cuentas tu respuesta a la clase'],
    ['Lápiz', 'Esta hoja'])
    + paso(1, 'Pienso', 'Escribe tu primera idea, sin mirar a nadie.', RENG)
    + paso(2, 'Comparto', 'Cuéntale a tu pareja tu idea. Anota lo que te dice.', mt(tabla([('Mi idea', '50%'), ('Lo que dice mi pareja', '50%')], [['', '']], 60)))
    + paso(3, 'Cuento', 'Escribe cómo has cambiado tu respuesta después de compartir y contarla.', RENG)
    + antes(['Escribí mi idea antes de hablar', 'Conté mi respuesta a la clase']))

# ---------- RETO 3 · Tarjeta «puedo pasar» (para el alumnado) ----------
T3 = 'Tarjeta «puedo pasar»'
r3 = pag(t(3, 'Reto 3: Tarjeta «puedo pasar»', TIPO), T3, NF + intro(
    'Si no tienes una respuesta todavía, puedes pasar. Lo decides tú, y el maestro volverá a preguntarte más tarde.',
    'Pasar no es rendirse: es pedir un poco más de tiempo para pensar.',
    ['Que usas la tarjeta cuando lo necesitas', 'Que vuelves a contestar cuando ya tienes idea'],
    ['Lápiz', 'Tijeras', 'Esta hoja'])
    + paso(1, 'Recorto mi tarjeta', 'Recorta la tarjeta de abajo y guárdala en tu estuche.', mt(hueco('«Puedo pasar»: vuelvo a contestar después', 120)))
    + paso(2, 'Mis veces', 'Anota cada vez que usas la tarjeta y cuándo vuelves a contestar.',
           mt(tabla([('Pregunta', '40%'), ('Pasé', '20%'), ('Volví a contestar', '40%')], [['', '', ''] for _ in range(3)], 44)))
    + antes(['Recorté mi tarjeta', 'Volví a contestar una vez']))

# ---------- GUÍA GENERAL ----------
pasos = [('Preguntar', 'Haz la pregunta, clara y una sola vez.'), ('Esperar', 'Cuenta «uno, dos, tres» por dentro.'),
         ('Dar la palabra', 'Elige quién contesta después de esperar.'), ('Esperar otra vez', 'Tras la respuesta, vuelve a esperar tres segundos.'),
         ('Pensar y compartir', 'Piensan en silencio, lo comentan con su pareja y lo cuentan a la clase.'),
         ('Registrar', 'Anota quién habla cada día y mira si aparecen más voces.')]
g1 = ('<div class="card borde"><b>Espera tres segundos</b> Tras preguntar, esperar unos tres segundos cambia quién contesta y cómo. Es un recurso para el maestro.</div>'
      '<div class="card"><h3>Qué es</h3>Una pausa breve tras la pregunta y otra tras la respuesta del alumno. En la investigación de Rowe, con esa espera las respuestas eran más largas y participaban más alumnos.</div>'
      '<h3>Los seis pasos</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:#C4A470">{i + 1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i, (a, b) in enumerate(pasos)) + '</div>'
      '<div class="card"><h3>Para el maestro</h3>Reto 1: tu registro de una semana. Reto 2: el alumnado piensa, comparte y cuenta. Reto 3: la tarjeta «puedo pasar». Se mira la espera y la respuesta, nunca la rapidez.</div>'
      f'<p><i>{CRED01}</i></p>')
rub = [('Espera', '1 · 2 · 3', 'No espera.', 'Espera a veces.', 'Espera tres segundos.', 'Espera y repite la espera.'),
       ('Respuestas', '1 · 2', 'Respuestas cortas.', 'Alguna más larga.', 'Respuestas más largas.', 'Explica con sus palabras.'),
       ('Voces', '1 · 3', 'Siempre las mismas.', 'Alguna voz nueva.', 'Más voces cada semana.', 'Todos participan.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Conducta</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n, c in [('1 · Empiezo', '#C4A470'), ('2 · Avanzo', '#F0CD5A'), ('3 · Lo consigo', '#8FCFAE'), ('4 · Brillo', '#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i, r in enumerate(rub, 1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por conducta en cada reto y quédate con el que más se repite. Se mira la espera, nunca la rapidez.</p>'
      '<div class="tres"><div class="card">Reto: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Recurso · Guía general', 'Espera tres segundos', g1) + pag('Rúbrica', 'Rúbrica de espera tres segundos', g2)

docs = {'espera-tres-segundos-guia-general': guia,
        'espera-tres-segundos-reto1-mi-registro-semana': r1,
        'espera-tres-segundos-reto2-pienso-comparto-cuento': r2,
        'espera-tres-segundos-reto3-tarjeta-puedo-pasar': r3}
if __name__ == '__main__':
    render(docs, pathlib.Path(__file__).resolve().parent)
