# -*- coding: utf-8 -*-
"""Fichas del 1-ene-2027 «Ensaya la rutina» (aula, vuelta de vacaciones; sin criterio).
Guía general (2 hojas) + 3 retos de 7 hojas (4 del alumnado + 3 «Guía del maestro»), según la norma de fichas.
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

# ---------- RETO 1 · Ensayamos recoger y pedir la palabra ----------
T1 = 'Ensayamos recoger y pedir la palabra'
r1 = pag(t(1, '1 de 4: Vamos a ensayar', TIPO), T1, NF + intro(
    'Hoy vas a ensayar dos rutinas: recoger y pedir la palabra levantando la mano. Lo que importa es cómo lo haces, no lo rápido que lo haces.',
    'Primero lo haces despacio, con ayuda. Después lo repites tú solo, sin que nadie te lo recuerde.',
    ['Que recoges sin que te lo digan', 'Que levantas la mano y esperas el turno', 'Que dices qué has hecho'],
    ['Lápiz', 'Material de la clase (cuadernos, lápices)', 'Un espacio para ensayar'])
    + paso(1, 'Recojo', 'Recoge el material de la mesa y déjalo en su sitio.',
           cajas([('Lo que hago', 'Escribe lo que has recogido'), ('Lo que dice quien observa', 'Sí, no o a veces')])))
r1 += pag(t(1, '2 de 4: Pido la palabra', TIPO), T1, NF
    + paso(2, 'Levanto la mano', 'Quieres decir algo: levanta la mano y espera a que te den la palabra.',
           mt(tabla([('Intento', '14%'), ('¿Levanté la mano?', '22%'), ('¿Esperé el turno?', '22%'), ('¿Hizo falta recordármelo?', '42%')], vacias(4, 4), 44))))
r1 += pag(t(1, '3 de 4: Lo cuento', TIPO), T1, NF
    + paso(3, 'Cuento lo que he hecho', 'Di con tus palabras qué rutina has ensayado y cómo te ha salido.', mt(tabla(REV, [[f, '', '', ''] for f in ['Recoger', 'Dejar la clase ordenada', 'Pedir la palabra']], 52)), False)
    + paso(3, 'Lo que voy a cambiar', 'Escribe qué harías distinto la próxima vez.', RENG))
r1 += pag(t(1, '4 de 4: Lo ensayo solo', TIPO), T1, NF
    + paso(4, 'Lo repito sin ayuda', 'Repite la rutina sin que nadie te lo diga. Marca cuando lo has conseguido.', RENG)
    + antes(['Recogí dos veces', 'Pedí la palabra levantando la mano', 'Lo conté con mis palabras']))
r1 += maestro(T1, 'Ensayar recoger y pedir la palabra con ejemplo y señal. Se observa la conducta: si recoge y pide la palabra sin recordatorio, no la rapidez.',
    '1 sesión de 20 min', 'Individual o en parejas', 'Hojas 1 a 4',
    ['Material de la clase', 'Una señal acordada (una palmada)'],
    ['Elige la norma y di el ejemplo en voz alta.', 'Un alumno la demuestra delante de la clase.', 'Imprime las cuatro hojas.'],
    [('Explicar', '5 min', 1, 'Di la norma con un ejemplo.', 'Escuchan y miran la demostración.', 'Una norma corta basta.'),
     ('Ensayar', '8 min', 1, 'Da la señal y la clase ensaya.', 'Ensayan y una pareja observa.', 'Mira la conducta: recoge y espera el turno.'),
     ('Reforzar', '4 min', 2, 'Describe lo que ves, sin premios.', 'Escuchan la descripción.', 'Sin premios: se describe, no se alaba.'),
     ('Repetir en casa', '3 min', 2, 'Propón la misma secuencia en casa.', 'Lo cuentan en la siguiente sesión.', 'Se observa si lo recuerda sin aviso.')],
    [['Recoge', 'Recoge sin que se lo digan.', 'Recoge solo con recordatorio.'], ['Pide la palabra', 'Levanta la mano y espera.', 'Habla sin levantar la mano.'], ['Explica', 'Dice qué ha hecho y por qué.', 'Dice solo que lo ha hecho.']],
    'Un niño levanta la mano, espera y dice: «Yo recogí mi mesa sin que me lo dijeran». Se observa la conducta, no la velocidad.',
    ['Si necesita recordatorios, dale una señal visual.', 'Si se cansa, ensaya una sola rutina cada día.'])

# ---------- RETO 2 · Pareja observadora ----------
T2 = 'Pareja observadora'
r2 = pag(t(2, '1 de 4: Miro lo que hace mi pareja', TIPO), T2, NF + intro(
    'Una persona de la pareja ensaya la rutina. La otra observa y marca lo que ve. Se mira lo que se hace, no a la persona.',
    'Marcar «sí» o «no» es decir lo que se ha visto, sin valorar.',
    ['Que observas conductas, no personas', 'Que marcas sí o no', 'Que explicas lo que has visto'],
    ['Lápiz', 'Esta hoja', 'Una rutina ya explicada por el maestro'])
    + paso(1, 'Observo', 'Mira a tu pareja mientras ensaya. Marca lo que ves.', hueco('Lo que he visto: ____________________________', 160)))
r2 += pag(t(2, '2 de 4: Marco sí o no', TIPO), T2, NF
    + paso(2, 'Marco lo que veo', 'Marca sí o no en cada conducta.',
           mt(tabla([('Conducta', '46%'), ('Sí', '18%'), ('No', '18%'), ('Lo que he visto', '18%')], [[c, '', '', ''] for c in CONDUCTAS], 52))))
r2 += pag(t(2, '3 de 4: Lo digo sin juzgar', TIPO), T2, NF
    + paso(3, 'Lo digo con mis palabras', 'Di lo que has visto, sin dar nota ni premio.', mt(tabla(REV, [[f, '', '', ''] for f in CONDUCTAS], 52)), False)
    + paso(3, 'Lo que voy a cambiar', 'Escribe cómo observarías mejor la próxima vez.', RENG))
r2 += pag(t(2, '4 de 4: Cambiamos', TIPO), T2, NF
    + paso(4, 'Cambiamos de papel', 'Ahora tu pareja te observa a ti. Escribe lo que ha visto.', RENG)
    + antes(['He marcado lo que he visto', 'No he juzgado a la persona', 'Hemos cambiado de papel']))
r2 += maestro(T2, 'Una pareja observa y marca sí o no en tres conductas. Se observan conductas, no personas.',
    '1 sesión de 20 min', 'Parejas', 'Hojas 1 a 4 por pareja',
    ['Esta hoja por persona', 'Lápices'],
    ['Explica las tres conductas antes de empezar.', 'Recuerda: se mira lo que se hace, no a la persona.', 'Imprime las cuatro hojas.'],
    [('Explicar', '5 min', 1, 'Lee las tres conductas.', 'Escuchan.', 'Que entiendan qué van a mirar.'),
     ('Observar', '8 min', 1, 'Da la señal de inicio.', 'Una ensaya, la otra marca.', 'Solo sí o no, sin comentarios.'),
     ('Decir', '4 min', 2, 'Pregunta: «¿Qué has visto?».', 'Lo cuentan sin juzgar.', 'Se corrige el juicio, no la observación.'),
     ('Cambiar', '3 min', 2, 'Pide el cambio de papel.', 'Cambian y repiten.', 'Ambas personas observan y son observadas.')],
    [['Observa', 'Mira conductas concretas.', 'Mira a la persona.'], ['Marca', 'Marca sí o no con criterio.', 'Marca sin mirar.'], ['Dice', 'Dice lo visto sin juzgar.', 'Juzga la persona.']],
    'Sí: «ha recogido sin que se lo dijeran». No: «no ha dejado la clase ordenada». Eso es lo que se ve, no el carácter de nadie.',
    ['Si una pareja se distrae, cambia la conducta a observar.', 'Si hay juicios, vuelve a leer la norma.'])

# ---------- RETO 3 · Mi rutina en casa ----------
T3 = 'Mi rutina en casa'
r3 = pag(t(3, '1 de 4: Elijo mi rutina', TIPO), T3, NF + intro(
    'En casa también hay rutinas: guardar la mochila, dejar la mesa libre. Elige una y ensáyala.',
    'Lo que importa es que la hagas tú y que la recuerdes sin que nadie te avise.',
    ['Que eliges una rutina de casa', 'Que la ensayas', 'Que la recuerdas sin aviso'],
    ['Lápiz', 'Tu mochila o tu mesa', 'Un adulto de casa'])
    + paso(1, 'Elijo', 'Escribe qué rutina vas a ensayar en casa.', hueco('Mi rutina: ____________________________', 120)))
r3 += pag(t(3, '2 de 4: La ensayo', TIPO), T3, NF
    + paso(2, 'La hago tú solo', 'Ensaya la rutina. Marca lo que haces.',
           mt(tabla([('Día', '16%'), ('¿La hice?', '20%'), ('¿Hizo falta avisarme?', '34%'), ('Lo que he notado', '30%')], vacias(4, 4), 44))))
r3 += pag(t(3, '3 de 4: La recuerdo', TIPO), T3, NF
    + paso(3, 'La recuerdo sin aviso', 'Un día, no digas nada. Mira si te acuerdas tú solo.', mt(tabla(REV, [[f, '', '', ''] for f in ['Mochila', 'Mesa libre', 'Otra rutina de casa']], 52)), False)
    + paso(3, 'Lo que voy a cambiar', 'Escribe qué te ayudaría a recordarla.', RENG))
r3 += pag(t(3, '4 de 4: Lo cuento', TIPO), T3, NF
    + paso(4, 'Lo que he hecho', 'Cuenta cómo te ha ido con tus palabras.', RENG)
    + antes(['He elegido una rutina', 'La he ensayado varios días', 'La recuerdo sin aviso']))
r3 += maestro(T3, 'Elegir una rutina de casa, ensayarla varios días y recordarla sin aviso. Se observa si la recuerda, no la rapidez.',
    'Varios días', 'Familia', 'Hojas 1 a 4',
    ['Esta hoja', 'Un adulto de casa'],
    ['Explica la hoja a la familia.', 'Pide que no avisen el tercer día.', 'Imprime las cuatro hojas.'],
    [('Elegir', '5 min', 1, 'Pregunta: «¿Qué rutina de casa te gustaría ensayar?».', 'Escriben su rutina.', 'Una rutina concreta, no varias.'),
     ('Ensayar', '2 días', 1, 'Recuerda la rutina en voz baja, sin aviso.', 'La ensayan en casa.', 'Se observa la conducta del día a día.'),
     ('Recordar', '1 día', 2, 'No avisar el tercer día.', 'Lo hacen sin aviso.', 'Lo que importa es que lo recuerde.'),
     ('Contar', '5 min', 2, 'Pide que lo cuenten a la clase.', 'Lo cuentan con sus palabras.', 'Una frase basta.')],
    [['Elige', 'Elige una rutina concreta.', 'No elige ninguna.'], ['Ensaya', 'La hace varios días.', 'La hace solo un día.'], ['Recuerda', 'La recuerda sin aviso.', 'Necesita aviso siempre.']],
    'Un niño dice: «Dejo la mochila en la silla al entrar, y el tercer día ya no me lo dijeron». Se observa la conducta.',
    ['Si la familia avisa sin querer, reconócelo y sigue.', 'Si la rutina es demasiado grande, elige una más pequeña.'])

# ---------- GUÍA GENERAL ----------
piezas = [('Elegir', 'Tres rutinas: recoger, dejar la clase ordenada y pedir la palabra.'), ('Explicar', 'Una norma corta, con ejemplo y demostración.'),
          ('Ensayar', 'La clase lo ensaya; una pareja observa.'), ('Reforzar', 'Describir lo que se ve, sin premios.'),
          ('Observar', 'Se mira la conducta, nunca la rapidez.'), ('En casa', 'La misma secuencia con la mochila y la mesa.')]
col = ['#C4A470', '#C4A470', '#C4A470', '#C4A470', '#C4A470', '#C4A470']
g1 = ('<div class="card borde"><b>Ensayar una rutina, en tres pasos.</b> Una rutina se aprende explicándola, ensayándola y reforzándola. Casi todos nos quedamos en el primero.</div>'
      '<div class="card"><h3>Qué es</h3>Tras las vacaciones, la clase necesita volver a sus rutinas. No es mala intención: se enfrían. Se enseñan con ejemplo y se ensayan con la clase delante.</div>'
      '<h3>Los seis pasos</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i + 1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i, (a, b) in enumerate(piezas)) + '</div>'
      '<div class="tres"><div class="osc"><h3>1. Explica</h3>Una norma corta con ejemplo.</div><div class="osc"><h3>2. Ensaya</h3>La clase ensaya, una pareja observa.</div><div class="osc"><h3>3. Refuerza</h3>Describe lo que ves, sin premios.</div></div>'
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
