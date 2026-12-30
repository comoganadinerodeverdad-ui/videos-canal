# -*- coding: utf-8 -*-
"""Fichas del 1-ene-2027 «Ensaya la rutina» (aula, vuelta de vacaciones; sin criterio).
Guía general (2 hojas) + 3 retos de 1 hoja cada uno (pedido por Nico).
Color: dorado #C4A470 (sin rosa ni coral). Se observa la CONDUCTA, nunca la rapidez.
Obra: Harry K. Wong y Rosemary Wong, «The First Days of School» (1991).
Uso: python3 gen.py → PDF en esta carpeta."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'fichas_plantilla'))
from lib_fichas import *
import lib_fichas as LF
CRED01 = 'Me inspiro en Harry K. Wong y Rosemary Wong, «The First Days of School». Aplicación a primaria: idea propia.'
LF.CRED = CRED01
LF.PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Aula · Vuelta de vacaciones · Harry K. Wong y Rosemary Wong</span>{LF.NVIMG}</footer>'
TIPO = 'Rutinas de aula'
def vacias(n, k): return [['' for _ in range(k)] for _ in range(n)]
CONDUCTAS = ['Recoge sin que se lo digan', 'Deja la clase ordenada', 'Levanta la mano y espera el turno']

# ---------- RETO 1 · 1 hoja ----------
T1 = 'Ensayamos recoger y pedir la palabra'
r1 = pag(t(1, 'Reto 1: Recoger y pedir la palabra', TIPO), T1, NF + intro(
    'Ensaya dos rutinas: recoger y pedir la palabra levantando la mano. Lo que importa es cómo lo haces, no lo rápido que lo haces.',
    'Primero lo haces con ayuda. Luego lo repites tú solo.',
    ['Que recoges sin que te lo digan', 'Que levantas la mano y esperas el turno'],
    ['Lápiz', 'Material de la clase', 'Un espacio para ensayar'])
    + paso(1, 'Recojo y pido la palabra', 'Recoge el material y pide la palabra levantando la mano. Marca lo que has hecho.',
           mt(tabla([('Rutina', '40%'), ('¿La hice sin que me lo dijeran?', '30%'), ('¿Esperé el turno?', '30%')], [[x, '', ''] for x in ['Recoger', 'Pedir la palabra']], 52)))
    + paso(2, 'Lo cuento', 'Di con tus palabras cómo te ha salido.', RENG)
    + antes(['Recogí sin que me lo dijeran', 'Pedí la palabra levantando la mano']))

# ---------- RETO 2 · 1 hoja ----------
T2 = 'Pareja observadora'
r2 = pag(t(2, 'Reto 2: Pareja observadora', TIPO), T2, NF + intro(
    'Una persona de la pareja ensaya la rutina. La otra observa y marca lo que ve. Se mira lo que se hace, no a la persona.',
    'Marcar sí o no es decir lo que se ha visto, sin juzgar.',
    ['Que observas conductas, no personas', 'Que marcas sí o no'],
    ['Lápiz', 'Esta hoja', 'Una rutina ya explicada'])
    + paso(1, 'Marco lo que veo', 'Marca sí o no en cada conducta.',
           mt(tabla([('Conducta', '46%'), ('Sí', '18%'), ('No', '18%'), ('Lo que he visto', '18%')], [[c, '', '', ''] for c in CONDUCTAS], 52)))
    + paso(2, 'Lo digo sin juzgar', 'Di lo que has visto, sin dar nota ni premio.', RENG)
    + antes(['He marcado lo que he visto', 'No he juzgado a la persona']))

# ---------- RETO 3 · 1 hoja ----------
T3 = 'Mi rutina en casa'
r3 = pag(t(3, 'Reto 3: Mi rutina en casa', TIPO), T3, NF + intro(
    'En casa también hay rutinas: guardar la mochila o dejar la mesa libre. Elige una y ensáyala.',
    'Lo que importa es que la recuerdes sin que nadie te avise.',
    ['Que eliges una rutina de casa', 'Que la ensayas', 'Que la recuerdas sin aviso'],
    ['Lápiz', 'Tu mochila o tu mesa'])
    + paso(1, 'Elijo y ensayo', 'Escribe tu rutina y marca los días que la haces.',
           hueco('Mi rutina: ____________________________', 80)
           + mt(tabla([('Día', '20%'), ('¿La hice?', '30%'), ('¿Hizo falta avisarme?', '50%')], vacias(2, 3), 44)))
    + paso(2, 'La recuerdo sin aviso', 'Un día no te avisen. ¿Te acordaste tú solo? Cuéntalo.', RENG)
    + antes(['Elegí una rutina', 'La ensayé varios días', 'La recuerdo sin aviso']))

# ---------- GUÍA GENERAL ----------
piezas = [('Elegir', 'Tres rutinas: recoger, dejar la clase ordenada y pedir la palabra.'), ('Explicar', 'Una norma corta, con ejemplo y demostración.'),
          ('Ensayar', 'La clase lo ensaya; una pareja observa.'), ('Reforzar', 'Describir lo que se ve, sin premios.'),
          ('Observar', 'Se mira la conducta, nunca la rapidez.'), ('En casa', 'La misma secuencia con la mochila y la mesa.')]
col = ['#C4A470', '#C4A470', '#C4A470', '#C4A470', '#C4A470', '#C4A470']
g1 = ('<div class="card borde"><b>Ensayar una rutina, en tres pasos.</b> Una rutina se aprende explicándola, ensayándola y reforzándola. Casi todos nos quedamos en el primero.</div>'
      '<div class="card"><h3>Qué es</h3>Tras las vacaciones, la clase necesita volver a sus rutinas. No es mala intención: se enfrían. Se enseñan con ejemplo y se ensayan con la clase delante.</div>'
      '<h3>Los seis pasos</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i + 1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i, (a, b) in enumerate(piezas)) + '</div>'
      '<div class="tres"><div class="osc"><h3>1. Explica</h3>Una norma corta con ejemplo.</div><div class="osc"><h3>2. Ensaya</h3>La clase ensaya, una pareja observa.</div><div class="osc"><h3>3. Refuerza</h3>Describe lo que ves, sin premios.</div></div>'
      '<div class="card"><h3>Para el maestro</h3>Reto 1: explica la norma con un ejemplo y deja que un alumno la demuestra; la clase ensaya con una pareja observadora. Reto 2: parejas, tres conductas (recoge, deja ordenado, levanta la mano). Reto 3: la familia no avisa el tercer día. En todos, se observa la conducta, nunca la rapidez.</div>'
      f'<p><i>{CRED01}</i></p>')
rub = [('Recoge', '1', 'Recoge con recordatorio.', 'Recoge con una señal.', 'Recoge sin que se lo digan.', 'Recoge y deja la clase ordenada.'),
       ('Pide la palabra', '1 · 2', 'Habla sin levantar la mano.', 'Levanta la mano con recordatorio.', 'Levanta la mano y espera.', 'Espera y ayuda a otros a hacerlo.'),
       ('Observa conductas', '2', 'Juzga a la persona.', 'Mira a la persona, no a la conducta.', 'Marca lo que ve sin juzgar.', 'Describe la conducta con precisión.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Conducta</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n, c in [('1 · Empiezo', '#C4A470'), ('2 · Avanzo', '#F0CD5A'), ('3 · Lo consigo', '#8FCFAE'), ('4 · Brillo', '#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i, r in enumerate(rub, 1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por conducta en cada reto y quédate con el que más se repite. Se observa la conducta, nunca la rapidez.</p>'
      '<div class="tres"><div class="card">Reto: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Aula · Guía general', 'Ensayamos las rutinas', g1) + pag('Rúbrica', 'Rúbrica de las rutinas', g2)

docs = {'aula-rutinas-guia-general': guia,
        'aula-rutinas-reto1-ensayamos-recoger-y-pedir-la-palabra': r1,
        'aula-rutinas-reto2-pareja-observadora': r2,
        'aula-rutinas-reto3-mi-rutina-en-casa': r3}
if __name__ == '__main__':
    render(docs, pathlib.Path(__file__).resolve().parent)
