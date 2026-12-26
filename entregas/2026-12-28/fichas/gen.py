# -*- coding: utf-8 -*-
"""Fichas del 28-dic «Déjalos jugar» (familias y patio; sin criterio).
Guía general (2 hojas) + 3 retos de 7 hojas cada uno (4 del alumnado + 3 «Guía del maestro»), según la norma de fichas.
Uso: python3 gen.py  → PDF en esta carpeta. Texto de la spec aprobada por Nico (produccion/cola/2026-12-28/carrusel.md)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'fichas_plantilla'))
from lib_fichas import *
import lib_fichas as LF
LF.CRED = 'Me inspiro en Peter Gray, «Free to Learn». Aplicación a primaria: idea propia.'
LF.PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Familias y patio · Peter Gray, «Free to Learn»</span>{LF.NVIMG}</footer>'

TIPO = 'Juego libre'
CRED28 = 'Me inspiro en Peter Gray, «Free to Learn». Aplicación a primaria: idea propia.'
def pie_t(): return PIE

# ---------- RETO 1 · Mi caja de inventos ----------
T1 = 'Mi caja de inventos'
r1 = pag(t(1, '1 de 4: Elijo tres objetos', TIPO), T1, NF + intro(
    'Hay una caja con objetos de casa: una cuerda, un globo, dos tapas, una pelota, un calcetín y un cartón. Elige <b>tres</b> y busca un juego para jugar con ellos.',
    'Eliges tres objetos sin decidir antes a qué jugar. Luego inventas el juego: lo dibujas o lo cuentas.',
    ['Que propongas tú, sin que nadie te diga el juego', 'Que elijas las reglas', 'Que digas qué cambiarías'],
    ['Lápiz', 'Objetos de la caja', 'Un compañero o familia'])
    + paso(1, 'Elijo tres objetos', 'Escribe los tres que has elegido y por qué los has elegido.',
           cajas([('Objeto 1', 'Por qué lo elijo'), ('Objeto 2', 'Por qué lo elijo'), ('Objeto 3', 'Por qué lo elijo')])))
r1 += pag(t(1, '2 de 4: Invento el juego', TIPO), T1, NF
    + paso(2, 'Dibujo mi juego', 'Dibuja cómo se juega. Pon en el dibujo los tres objetos.', hueco('Dibujo mi juego', 430))
    + '<div class="card">' + linea('Se juega así: ____________________________________________________________') + linea('Se gana cuando: ____________________________________________________________') + '</div>')
r1 += pag(t(1, '3 de 4: Lo prueba otra persona', TIPO), T1, NF
    + paso(3, 'Lo prueba alguien', 'Enseña tu juego a una persona de casa. Pídele que te diga lo que ha entendido y marca.', mt(tabla(REV, [[f, '', '', ''] for f in ['Se entienden las reglas', 'Se puede jugar con los objetos', 'Se puede cambiar una regla']], 52)), False)
    + paso(3, 'Lo que voy a cambiar', 'Escribe una regla que cambiarías después de la prueba.', RENG))
r1 += pag(t(1, '4 de 4: Versión final', TIPO), T1, NF
    + paso(4, 'Versión final', 'Escribe tu juego de forma que se entienda sin explicarlo.', RENG)
    + antes(['Tengo tres objetos', 'Las reglas están escritas o dibujadas', 'He cambiado una regla']))
r1 += maestro(T1, 'Un juego inventado con tres objetos de casa. Lo importante no es que sea original, sino que el niño o la niña proponga y decida.',
    '1 sesión de 30 min (o una tarde en casa)', 'Individual o en familia', 'Hojas 1 a 4 por niño o niña',
    ['Caja con objetos de casa', 'Lápices y folios', 'Las 4 hojas impresas o en el móvil'],
    ['Llena una caja con seis objetos de casa.', 'No propongas tú el juego.', 'Ten a mano las cuatro hojas.'],
    [('Caja y elección', '10 min', 1, 'Pide que elijan tres objetos sin decir aún el juego.', 'Miran la caja y eligen.', 'Si no saben por dónde empezar, pregunta qué harían con el globo.'),
     ('Invento', '10 min', 1, 'Pregunta: «¿Cómo se juega?».', 'Dibujan y cuentan el juego.', 'No corrijas la idea: pregunta cómo se gana.'),
     ('Revisar', '5 min', 1, 'Pide que otra persona lo pruebe.', 'Se lo enseñan a alguien.', 'Sirve que se entienda sin explicación larga.'),
     ('Versión final', '5 min', 1, 'Recoge las reglas.', 'Escriben la versión final.', 'Lo que importa es que proponga.')],
    [['Propone', 'Dice el juego sin ayuda.', 'Espera a que se lo digan.'], ['Decide', 'Elige las reglas y cambia una.', 'Sigue reglas ajenas sin pensar.'], ['Revisa', 'Escucha la prueba y mejora algo.', 'No mira lo que pasa.']],
    'Globo, dos tapas y cuerda: «Se lanza el globo por encima de la cuerda; si cae en una tapa, cuenta un punto.»',
    ['Si no hay objetos, usa lo que haya en casa.', 'Si todos eligen lo mismo, pide una variante.'])

# ---------- RETO 2 · Inventamos un juego con tres reglas ----------
T2 = 'Inventamos un juego con tres reglas'
r2 = pag(t(2, '1 de 4: Proponemos', TIPO), T2, NF + intro(
    'En el patio hay niños de ocho y de once años que quieren jugar juntos. No saben a qué. Pactan tres reglas y juegan.',
    'Con tu grupo de edades mezcladas, proponéis juegos y pactáis tres reglas. Lo probáis y cambiáis una si hace falta.',
    ['Quién propone', 'Quién cede', 'Cómo se ponen de acuerdo'],
    ['Lápiz', 'Un balón o una cuerda', 'Un grupo de tres o cuatro'])
    + paso(1, 'Cada uno propone un juego', 'Escribe la propuesta de cada miembro del grupo.',
           cajas([('Propuesta de ____', 'Qué se hace'), ('Propuesta de ____', 'Qué se hace'), ('Propuesta de ____', 'Qué se hace')])))
r2 += pag(t(2, '2 de 4: Pactamos tres reglas', TIPO), T2, NF
    + paso(2, 'Tres reglas del grupo', 'Escribid tres reglas. Anotad quién la propone y si todos están de acuerdo.',
           mt(tabla([('Regla', '50%'), ('¿Quién la propone?', '25%'), ('¿Todos de acuerdo?', '25%')], [['', '', ''] for _ in range(3)], 70)))
    + '<div class="card crece">' + linea('Una regla que nos costó acordar: ________________________________________________') + RENG + '</div>')
r2 += pag(t(2, '3 de 4: Lo revisamos entre todos', TIPO), T2, NF
    + paso(3, 'Revisar el juego', 'Juega y revisa con el grupo. Marca lo que pasó.', mt(tabla(REV, [[f, '', '', ''] for f in ['Las reglas se entienden', 'Todos han propuesto algo', 'Se ha cambiado una regla']], 52)), False)
    + paso(3, 'Lo que vamos a cambiar', 'Escribe qué cambiaríais para que juegue todo el grupo.', RENG))
r2 += pag(t(2, '4 de 4: Versión final', TIPO), T2, NF
    + paso(4, 'Cómo ha ido el juego', 'Escribe cómo ha ido, con las tres reglas finales.', RENG)
    + antes(['Hemos propuesto todos', 'Las tres reglas están escritas', 'Hemos cambiado una regla']))
r2 += maestro(T2, 'Un juego con tres reglas que pacta un grupo de edades mezcladas. Lo que se mira es quién propone, quién cede y cómo se ponen de acuerdo.',
    '2 sesiones de 30 min (patio o casa)', 'Grupos de tres o cuatro, edades mezcladas', 'Hojas 1 a 4 por grupo',
    ['Balón o cuerda', 'Lápices', 'Hoja 2 impresa para cada grupo'],
    ['Forma grupos de edades mezcladas.', 'No propongas tú el juego ni las reglas.', 'Ten a mano las hojas.'],
    [('Proponer', '10 min', 1, 'Pregunta a cada uno: «¿Qué juego propones?».', 'Cada uno propone una idea.', 'Si nadie propone, pide que lo diga el más pequeño primero.'),
     ('Pactar', '15 min', 1, 'Pregunta: «¿Cómo decidís?».', 'Acuerdan tres reglas.', 'Si discuten, deja que lo intenten solos un minuto.'),
     ('Revisar', '10 min', 2, 'Pide que juegue todo el grupo.', 'Juegan y revisan.', 'Sirve que cambien una regla si nadie juega.'),
     ('Versión final', '5 min', 2, 'Recoge las reglas.', 'Escriben la versión final.', 'Lo importante es que estén de acuerdo.')],
    [['Propone', 'Hace una propuesta clara.', 'Espera a que otro proponga.'], ['Cede', 'Acepta una regla que no era la suya.', 'Impone la suya siempre.'], ['Acuerda', 'Llega a tres reglas con el grupo.', 'Abandona si no se hace lo que quiere.']],
    'Regla: «El que se queda sin pelota, cuenta hasta diez y entra otra vez.» Quién propone: uno de ocho años; quién cede: una de once.',
    ['Si no hay acuerdo, reduce a dos reglas.', 'Si siempre cede el mismo, cambia de rol.'])

# ---------- RETO 3 · Diario de juego ----------
T3 = 'Diario de juego'
r3 = pag(t(3, '1 de 4: Cada día apunto', TIPO), T3, NF + intro(
    'Durante una semana apuntas a qué juegas, con quién y qué reglas has cambiado.',
    'Cada día escribes una línea. No hay respuestas buenas ni malas: anotas lo que pasó.',
    ['Qué juegos has hecho', 'Con quién', 'Qué has cambiado'],
    ['Lápiz', 'Esta hoja', 'Un poco de tiempo cada día'])
    + paso(1, 'Mi semana de juego', 'Escribe cada día: a qué jugaste, con quién y qué regla cambiaste.',
           mt(tabla([('Día', '14%'), ('A qué he jugado', '30%'), ('Con quién', '24%'), ('Regla que he cambiado', '32%')], [[d, '', '', ''] for d in ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']], 44))))
r3 += pag(t(3, '2 de 4: Lo que cambió', TIPO), T3, NF
    + paso(2, 'Lo que más me ha gustado', 'Dibuja el juego del día que más te gustó.', hueco('Dibujo', 300))
    + '<div class="card crece">' + linea('Lo que cambió al jugar distinto fue: __________________________________________________') + RENG + '</div>')
r3 += pag(t(3, '3 de 4: Lo leo otra vez', TIPO), T3, NF
    + paso(3, 'Lo leo con alguien', 'Enseña tu diario a una persona de casa. Marca lo que te dice.', mt(tabla(REV, [[f, '', '', ''] for f in ['Escribo lo que pasó', 'Explico una regla cambiada', 'Digo qué haría distinto']], 52)), False)
    + paso(3, 'Lo que haría distinto', 'Escribe una cosa que harías distinta la semana que viene.', RENG))
r3 += pag(t(3, '4 de 4: Versión final', TIPO), T3, NF
    + paso(4, 'Mi resumen de la semana', 'Escribe en pocas líneas qué has aprendido sobre jugar.', RENG)
    + antes(['He apuntado siete días', 'He escrito una regla cambiada', 'He dicho qué haría distinto']))
r3 += maestro(T3, 'Un diario de una semana: a qué juegan, con quién y qué reglas cambian. Mira si reconoce lo que hizo distinto.',
    '1 semana, 10 min al día', 'Individual', 'Hojas 1 a 4',
    ['La hoja 1 impresa para cada niño o niña', 'Lápices y, si hace falta, un folio'],
    ['Revisa con la familia que la tabla se entiende.', 'No corrijas lo que apunta.'],
    [('Registro', '7 días', 1, 'Pregunta cada día: «¿A qué has jugado hoy?».', 'Apunta una línea al día.', 'Si no recuerda, pide que lo cuente y lo escriba.'),
     ('Lo que cambió', '10 min', 1, 'Pregunta: «¿Qué fue distinto de otras veces?».', 'Dibujan y escriben el cambio.', 'Sirve cualquier cambio, por pequeño que sea.'),
     ('Revisar', '10 min', 1, 'Pide que lo cuente a una persona.', 'Se lo explican.', 'La explicación es lo que se observa.'),
     ('Resumen', '10 min', 1, 'Recoge lo que haría distinto.', 'Escriben el resumen.', 'Una frase basta.')],
    [['Registro', 'Apunta siete días con una línea cada uno.', 'Apunta uno o dos días.'], ['Cambio', 'Dice qué regla cambió y por qué.', 'No recuerda ninguna.'], ['Reflexión', 'Dice qué haría distinto y por qué.', 'Escribe sin decir nada.']],
    'Lunes: «Jugué a las tapas con mi hermana; cambiamos la regla de la cuerda.» Lo que haría distinto: «Dejar que elija el otro.»',
    ['Si no quiere escribir, puede dibujar.', 'Si olvida días, anota los que recuerde.'])

# ---------- GUÍA GENERAL ----------
piezas = [('Proponen', 'Cada niño o niña propone un juego.'), ('Deciden', 'Eligen a qué jugar y cómo.'), ('Cambian reglas', 'Las reglas se pactan y se cambian.'),
          ('Edades mezcladas', 'Los mayores enseñan y los pequeños imitan.'), ('Se apartan', 'El adulto prepara el espacio y no dirige.'), ('Miran lo que pasa', 'Se observa quién propone y quién cede.')]
col = ['#C4A470', '#8FCFAE', '#8DBBD6', '#F0CD5A', '#F1EAD6', '#C4A470']
g1 = ('<div class="card borde"><b>Juego libre, en una frase.</b> Dejar jugar, sin plan del adulto, es la forma natural en que los niños aprenden a resolver problemas y a llevarse con otros (Peter Gray, «Free to Learn»).</div>'
      '<div class="card"><h3>Qué es el juego libre</h3>Lo eligen ellos, lo dirigen ellos y pueden dejarlo. Cuando el adulto propone demasiado, el juego deja de ser suyo. Estas tres ideas son para dejar jugar en vacaciones y en el patio.</div>'
      '<h3>Lo que se observa</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i + 1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i, (a, b) in enumerate(piezas)) + '</div>'
      '<div class="tres"><div class="osc"><h3>1. Prepara</h3>Llena la caja de objetos y aparta el plan.</div><div class="osc"><h3>2. Deja jugar</h3>Espera antes de ayudar.</div><div class="osc"><h3>3. Observa</h3>Mira quién propone y quién cede.</div></div>'
      f'<div class="tres"><div class="card" style="background:#C4A470"><h3>1 · {T1}</h3>Propone · Decide</div><div class="card" style="background:#8FCFAE"><h3>2 · {T2}</h3>Cede · Acuerda</div><div class="card" style="background:#8DBBD6"><h3>3 · {T3}</h3>Reflexiona</div></div>'
      f'<p><i>{CRED28}</i></p>')
rub = [('Propone', '1', 'Espera a que le digan a qué jugar.', 'Propone una idea si se le anima.', 'Propone un juego y lo explica.', 'Propone y anima a otros a unirse.'),
       ('Decide y cede', '2', 'Hace lo que decide otro.', 'Cede cuando se le pide.', 'Pacta reglas con los demás.', 'Cambia una regla para que juegue todo el grupo.'),
       ('Reflexiona', '3', 'No recuerda lo que hizo.', 'Apunta lo que hizo.', 'Dice qué ha cambiado.', 'Propone otra forma de jugar a partir de ello.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Pieza</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n, c in [('1 · Empiezo', '#C4A470'), ('2 · Avanzo', '#F0CD5A'), ('3 · Lo consigo', '#8FCFAE'), ('4 · Brillo', '#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i, r in enumerate(rub, 1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por pieza en cada reto y quédate con el que más se repite.</p>'
      '<div class="tres"><div class="card">Juego: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Familias y patio · Guía general', 'Déjalos jugar', g1) + pag('Rúbrica', 'Rúbrica del juego libre', g2)

docs = {'familias-juego-libre-guia-general': guia,
        'familias-juego-reto1-mi-caja-de-inventos': r1,
        'familias-juego-reto2-inventamos-un-juego': r2,
        'familias-juego-reto3-diario-de-juego': r3}
if __name__ == '__main__':
    render(docs, pathlib.Path(__file__).resolve().parent)
