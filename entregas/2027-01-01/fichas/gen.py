# -*- coding: utf-8 -*-
"""Fichas del 1-ene-2027 «La aduana del diez» (mates, aula y casa; sin criterio).
Guía general (2 hojas) + 2 retos de 7 hojas (4 del alumnado + 3 «Guía del maestro»), según la norma de fichas.
Uso: python3 gen.py → PDF en esta carpeta. Obra: Zoltán Dienes, «Building up Mathematics» (Hutchinson, 1960)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'fichas_plantilla'))
from lib_fichas import *
import lib_fichas as LF
CRED01 = 'Me inspiro en Zoltán Dienes, «Building up Mathematics». Aplicación a primaria: idea propia.'
LF.CRED = CRED01
LF.PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Mates · Aula y casa · Zoltán Dienes, «Building up Mathematics»</span>{LF.NVIMG}</footer>'
TIPO = 'Valor posicional'
def filas_vacias(n, k): return [['' for _ in range(k)] for _ in range(n)]

# ---------- RETO 1 · El cambio ----------
T1 = 'El cambio'
r1 = pag(t(1, '1 de 4: Tiro los garbanzos', TIPO), T1, NF + intro(
    'Tiras doce garbanzos sobre la mesa. La aduana solo deja pasar nueve en cada cajón. Cuando llegas a diez, haces el canje y cuentas lo que hay en cada cajón.',
    'Tiras los garbanzos y los pones en el cajón de unidades. Cuando hay diez, los cambias por una barra de diez (un palillo atado) en el cajón de decenas.',
    ['Que canjeas diez por una pieza del cajón de al lado', 'Que dices cuántas hay en cada cajón', 'Que explicas el cambio con tus palabras'],
    ['Lápiz', 'Doce garbanzos', 'Palillos atados en grupos de diez', 'Dos vasos'])
    + paso(1, 'Tiro los garbanzos', 'Tira doce garbanzos y anota cuántos hay en cada cajón.',
           cajas([('Cajón de unidades', '¿Cuántos garbanzos hay?'), ('Cajón de decenas', '¿Cuántas barras hay?')])))
r1 += pag(t(1, '2 de 4: Hago el canje', TIPO), T1, NF
    + paso(2, 'Anoto cada tirada', 'Cada vez que tiras, anota antes y después del canje.',
           mt(tabla([('Tirada', '12%'), ('Unidades antes', '20%'), ('¿Canjeo?', '18%'), ('Unidades después', '22%'), ('Decenas', '28%')], filas_vacias(4, 5), 44))))
r1 += pag(t(1, '3 de 4: Lo explica alguien', TIPO), T1, NF
    + paso(3, 'Lo explica otra persona', 'Pide a alguien de casa que te diga lo que has hecho. Marca lo que dice.', mt(tabla(REV, [[f, '', '', ''] for f in ['Explica por qué se cambia diez', 'Dice cuántos hay en cada cajón', 'Dice el número total']], 52)), False)
    + paso(3, 'Lo que voy a cambiar', 'Escribe cómo explicarías mejor el canje.', RENG))
r1 += pag(t(1, '4 de 4: Versión final', TIPO), T1, NF
    + paso(4, 'Mi explicación', 'Explica con tus palabras por qué diez garbanzos se cambian por una barra.', RENG)
    + antes(['Tres tiradas anotadas', 'Explico el canje', 'Digo el número total']))
r1 += maestro(T1, 'Tirar garbanzos, canjear diez por una barra y decir qué hay en cada cajón. Se mira si el niño explica por qué se cambia diez, no si hace la cuenta rápido.',
    '1 sesión de 30 min', 'Individual o en familia', 'Hojas 1 a 4',
    ['Garbanzos (doce por tirada)', 'Palillos atados en grupos de diez', 'Dos vasos'],
    ['Ata los palillos en grupos de diez.', 'Deja que tire primero el niño.', 'Imprime las cuatro hojas.'],
    [('Tirada', '10 min', 1, 'Pregunta: «¿Cuántos han caído en unidades?».', 'Tiran y cuentan.', 'Si se le olvida contar, cuenta con él en voz alta.'),
     ('Canje', '10 min', 1, 'Pregunta: «¿Por qué cambias diez?».', 'Hacen el canje y anotan.', 'Cualquier razón razonable vale: diez es lo que cabe en el cajón.'),
     ('Explicar', '5 min', 1, 'Pide que lo cuente a otra persona.', 'Lo explican.', 'La explicación es lo que se observa.'),
     ('Versión final', '5 min', 1, 'Recoge el número total.', 'Escriben la explicación final.', 'Una frase basta.')],
    [['Canjea', 'Cambia diez por una barra sin ayuda.', 'Cambia solo si se le dice.'], ['Explica', 'Dice por qué diez se cambia.', 'Dice solo que hay que cambiar.'], ['Razona', 'Dice el total con el valor de cada cajón.', 'Cuenta todo de uno en uno.']],
    'Doce garbanzos: «He cambiado diez por una barra; me quedan dos sueltos. Son una barra y dos: doce.»',
    ['Si no caben en el vaso, usa un cajón más grande.', 'Si confunde los cajones, pon etiquetas en los vasos.'])

# ---------- RETO 2 · El contrabandista ----------
T2 = 'El contrabandista'
r2 = pag(t(2, '1 de 4: Adivino', TIPO), T2, NF + intro(
    'El adulto esconde una barra y algunos garbanzos sueltos. Dice «ahora tengo 23». Adivina cuántos garbanzos hay fuera de la aduana.',
    'Ves las barras que están a la vista, cuentas los garbanzos que hay en tus cajones y deduces cuántos sueltos faltan.',
    ['Que razonas con decenas y unidades', 'Que dices cómo lo sabes', 'Que comprobáis juntos'],
    ['Lápiz', 'Garbanzos', 'Palillos atados en grupos de diez', 'Un vaso o cajón'])
    + paso(1, 'Adivino', 'Escribe cuántos garbanzos crees que hay fuera y por qué.', hueco('Creo que hay ______ garbanzos sueltos, porque…', 200)))
r2 += pag(t(2, '2 de 4: Lo compruebo', TIPO), T2, NF
    + paso(2, 'Cuento y calculo', 'Cuenta lo que ves y calcula lo que falta. Después mira si era correcto.',
           mt(tabla([('Barras a la vista', '18%'), ('Garbanzos a la vista', '20%'), ('Total que dice el adulto', '22%'), ('Sueltos fuera (lo calculo)', '20%'), ('¿Acerté?', '20%')], filas_vacias(3, 5), 48))))
r2 += pag(t(2, '3 de 4: Lo revisa alguien', TIPO), T2, NF
    + paso(3, 'Lo revisa otra persona', 'Pide a alguien de casa que te diga cómo lo has calculado. Marca lo que dice.', mt(tabla(REV, [[f, '', '', ''] for f in ['Razona con las barras', 'Dice cómo lo sabe', 'Lo comprueba con el adulto']], 52)), False)
    + paso(3, 'Lo que voy a cambiar', 'Escribe cómo calcularías mejor la próxima vez.', RENG))
r2 += pag(t(2, '4 de 4: Versión final', TIPO), T2, NF
    + paso(4, 'Mi razonamiento', 'Escribe cómo has calculado los garbanzos que faltaban.', RENG)
    + antes(['Dos adivinanzas', 'Una razón para cada una', 'Comprobación con el adulto']))
r2 += maestro(T2, 'El adulto esconde una barra y dice el total. El niño deduce los garbanzos sueltos con los cajones. Se observa si razona con el valor posicional.',
    '1 sesión de 30 min', 'Parejas', 'Hojas 1 a 4 por pareja',
    ['Barras de diez (palillos atados)', 'Garbanzos sueltos', 'Un vaso o cajón por pareja'],
    ['Esconde una barra y unos garbanzos en el cajón.', 'Di el total en voz alta.', 'Imprime las cuatro hojas.'],
    [('Adivinar', '10 min', 1, 'Di el total: «Ahora tengo 23».', 'Escriben cuántos sueltos hay.', 'Acepta una adivinanza razonada aunque no acierte.'),
     ('Contar', '10 min', 1, 'Pregunta: «¿Qué ves en el cajón?».', 'Cuentan barras y garbanzos.', 'Si se pierde, cuenta barras de diez en voz alta.'),
     ('Revisar', '10 min', 2, 'Modela cómo se calcula lo que falta.', 'Se explican por parejas.', 'Se observa la explicación, no el acierto.'),
     ('Versión final', '5 min', 2, 'Recoge las razones en la pizarra.', 'Escriben su razonamiento.', 'Lo que importa es decir cómo lo sabe.')],
    [['Razona', 'Usa barras y sueltos para deducir.', 'Adivina sin razón.'], ['Explica', 'Dice cómo lo ha sabido.', 'Dice solo el número.'], ['Comprueba', 'Cuenta para verificar.', 'No comprueba.']],
    'Veintitrés: «Hay dos barras, eso son veinte. Me faltan tres sueltos.» Si al contar salen tres, la razón estaba bien.',
    ['Si se pierde, usa solo barras y un número pequeño.', 'Si acierta siempre, dale un total mayor.'])

# ---------- GUÍA GENERAL ----------
piezas = [('El material', 'Garbanzos para unidades, barras para decenas y vasos por cajón.'), ('La regla', 'Diez se cambian por una pieza del cajón de al lado.'),
          ('Las tiradas', 'Se tira, se cuenta y se anota.'), ('El canje', 'Diez por una barra: deshacer el canje al restar.'),
          ('La explicación', 'Se explica con las palabras propias.'), ('El contrabandista', 'Se deduce lo que falta con los cajones.')]
col = ['#C4A470', '#8FCFAE', '#8DBBD6', '#F0CD5A', '#F1EAD6', '#C4A470']
g1 = ('<div class="card borde"><b>La aduana del diez, en una frase.</b> Con garbanzos y palillos, el valor posicional se entiende tocando: nueve como máximo por cajón, y al llegar a diez se cambia por una pieza del cajón de al lado.</div>'
      '<div class="card"><h3>Qué es</h3>Un juego para casa o para el aula. Restar con llevada es deshacer un canje: se pide prestado a la aduana. Nadie tiene que hacer la cuenta rápido; lo que importa es explicar el cambio.</div>'
      '<h3>Lo que se observa</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i + 1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i, (a, b) in enumerate(piezas)) + '</div>'
      '<div class="tres"><div class="osc"><h3>1. Prepara</h3>Pon los garbanzos y los palillos en la mesa.</div><div class="osc"><h3>2. Deja jugar</h3>Espera antes de explicar el canje.</div><div class="osc"><h3>3. Observa</h3>Mira si explica por qué se cambia diez.</div></div>'
      f'<div class="tres"><div class="card" style="background:#C4A470"><h3>1 · {T1}</h3>Canjea · Explica</div><div class="card" style="background:#8FCFAE"><h3>2 · {T2}</h3>Razona · Comprueba</div><div class="card" style="background:#8DBBD6"><h3>Cómo se usa</h3>Primero el reto 1, después el 2.</div></div>'
      f'<p><i>{CRED01}</i></p>')
rub = [('Canjea', '1', 'No canjea o lo hace si se le dice.', 'Canjea diez con ayuda.', 'Canjea diez sin ayuda.', 'Canjea y deshace el canje para comprobar.'),
       ('Explica', '1 · 2', 'Dice solo el número.', 'Dice que hay que cambiar.', 'Dice por qué diez se cambia.', 'Explica el canje a otra persona.'),
       ('Razona', '2', 'Adivina sin razón.', 'Usa barras o sueltos con ayuda.', 'Deduce lo que falta con los cajones.', 'Propone otra forma de comprobar.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Pieza</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n, c in [('1 · Empiezo', '#C4A470'), ('2 · Avanzo', '#F0CD5A'), ('3 · Lo consigo', '#8FCFAE'), ('4 · Brillo', '#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i, r in enumerate(rub, 1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por pieza en cada reto y quédate con el que más se repite.</p>'
      '<div class="tres"><div class="card">Reto: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Mates · Aula y casa · Guía general', 'La aduana del diez', g1) + pag('Rúbrica', 'Rúbrica de la aduana', g2)

docs = {'mates-aduana-guia-general': guia,
        'mates-aduana-reto1-el-cambio': r1,
        'mates-aduana-reto2-el-contrabandista': r2}
if __name__ == '__main__':
    render(docs, pathlib.Path(__file__).resolve().parent)
