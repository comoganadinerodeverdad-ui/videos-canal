# -*- coding: utf-8 -*-
"""Fichas del 30-dic «Primero adivina» (Conocimiento del medio 5.º y 6.º, criterio 2.1).
Guía general (2 hojas) + 3 experimentos de 7 hojas cada uno (4 del alumnado + 3 «Guía del maestro»).
Uso: python3 gen.py → PDF en esta carpeta. Texto del criterio: tabla del Decreto 66/2022 (Drive de Nico); pendiente de cotejar con el BOC n.º 135."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'fichas_plantilla'))
from lib_fichas import *
import lib_fichas as LF
CRED30 = 'Me inspiro en Richard White y Richard Gunstone, «Probing Understanding». Aplicación a primaria: idea propia.'
LF.CRED = CRED30
LF.PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Conocimiento del medio · Criterio 2.1 · Decreto 66/2022 (Cantabria)</span>{LF.NVIMG}</footer>'
CRIT21 = 'Formular preguntas y realizar predicciones razonadas sobre el medio natural, social o cultural mostrando y manteniendo la curiosidad.'
def te(n, h): return f'Experimento {n} · Predecir, observar, explicar · Hoja {h}'
def filas_vacias(n, k): return [['' for _ in range(k)] for _ in range(n)]

# ---------- EXPERIMENTO 1 · ¿Flota o se hunde? ----------
E1 = '¿Flota o se hunde?'
e1 = pag(te(1, '1 de 4: Predigo'), E1, NF + intro(
    'Seis objetos sobre la mesa: un corcho, una canica, una llave, un clip, un tapón de botella y una hoja de papel. Antes de meterlos al agua, predices si flotan o se hunden, y <b>explicas por qué</b>.',
    'Para cada objeto escribes tu predicción con un «porque». No se trata de acertar: se mira la razón.',
    ['Que la predicción tenga un «porque»', 'Que cada objeto tenga su predicción', 'Que compares después con lo que pasa'],
    ['Lápiz', 'Un vaso o cubeta de agua', 'Los seis objetos']) + paso(1, 'Predigo con un porque', 'Escribe «Creo que…» y «porque…» en cada fila.',
    mt(tabla([('Objeto', '24%'), ('Creo que… (flota / se hunde)', '34%'), ('Porque…', '42%')], filas_vacias(6, 3), 40))))
e1 += pag(te(1, '2 de 4: Lo pruebo'), E1, NF
    + paso(2, 'Lo meto en el agua', 'Mete cada objeto con cuidado. Mira qué pasa y anótalo. Compara con tu predicción.',
           mt(tabla([('Objeto', '28%'), ('¿Flota o se hunde?', '36%'), ('¿Coincide con mi predicción?', '36%')], filas_vacias(6, 3), 40)))
    + '<div class="card crece">' + linea('El objeto que más me ha sorprendido: ______________________. Porque: ____________________________________________') + RENG + '</div>')
e1 += pag(te(1, '3 de 4: Lo revisamos'), E1, NF
    + paso(3, 'Revisarlo con un compañero', 'Tu compañero lee tu predicción y tu resultado. Marca lo que ve.', mt(tabla(REV, [[f, '', '', ''] for f in ['La predicción tiene un porque', 'Se prueba cada objeto', 'Se explica qué ha cambiado']], 52)), False)
    + paso(3, 'Lo que voy a cambiar', 'Escribe qué razón explicarías mejor.', RENG))
e1 += pag(te(1, '4 de 4: Versión final'), E1, NF
    + paso(4, 'Mi explicación final', 'Explica con tus palabras qué hace que un objeto flote o se hunda.', RENG)
    + antes(['Seis predicciones con porque', 'Seis resultados anotados', 'Una frase de lo que cambió']))
e1 += maestro(E1, 'Predecir, probar y explicar con seis objetos. Lo que se evalúa es la razón de la predicción, no el acierto.',
    '1 sesión de 45 min', 'Parejas', 'Hojas 1 a 4 por pareja',
    ['Vaso o cubeta de agua por pareja', 'Seis objetos', 'Toallitas de papel'],
    ['Prepara los seis objetos y las cubetas.', 'No digas qué flota antes de probar.', 'Imprime las cuatro hojas.'],
    [('Predecir', '15 min', 1, 'Pregunta: «¿Por qué crees que flota?».', 'Escriben «Creo que… porque…».', 'Acepta cualquier razón que tenga sentido, aunque sea falsa.'),
     ('Probar', '15 min', 1, 'Pide que lo metan con cuidado.', 'Lo prueban y anotan.', 'Si el resultado no coincide, pregunta qué han visto.'),
     ('Revisar', '10 min', 2, 'Modela cómo marcar la tabla.', 'Se explican por parejas.', 'Se revisa la explicación, no a la persona.'),
     ('Versión final', '5 min', 2, 'Recoge tres conclusiones en la pizarra.', 'Escriben su frase final.', 'La frase tiene que decir por qué.')],
    [['Predice', 'Escribe una razón para cada objeto.', 'Escribe solo flota o se hunde.'], ['Prueba', 'Prueba los seis y anota lo que ve.', 'Prueba dos o tres.'], ['Explica', 'Dice qué ha cambiado y por qué.', 'No explica el resultado.']],
    'Corcho: «Flota porque es ligero.» Canica: «Se hunde porque es pesada y pequeña.» Hoja de papel: «Flota, pero se hunde si la mojo.»',
    ['Si no flota ninguno, usa un corcho.', 'Si todos predicen igual, pide otra razón.'])

# ---------- EXPERIMENTO 2 · El hielo ----------
E2 = 'El hielo'
e2 = pag(te(2, '1 de 4: Predigo'), E2, NF + intro(
    'Dos vasos iguales: uno con agua dulce y otro con agua con sal. Pones un cubito de hielo en cada uno. ¿Se derrite antes en agua dulce o en agua salada?',
    'Predices con un «porque». Después mides el tiempo que tarda cada cubito en derretirse.',
    ['Que la predicción tenga un «porque»', 'Que mides el tiempo', 'Que explicas la diferencia'],
    ['Lápiz', 'Dos vasos iguales', 'Cubitos de hielo del mismo tamaño', 'Un reloj o cronómetro']) + paso(1, 'Creo que…, porque…', 'Escribe tu predicción. Seguridad: no se bebe ni se calienta nada.', hueco('Creo que el hielo se derrite antes en…  porque…', 200)))
e2 += pag(te(2, '2 de 4: Mido'), E2, NF
    + paso(2, 'Anoto cada dos minutos', 'Anota si queda hielo en cada vaso.', mt(tabla([('Minuto', '16%'), ('Agua dulce: ¿queda hielo?', '42%'), ('Agua salada: ¿queda hielo?', '42%')], [[str(m), '', ''] for m in range(0, 12, 2)], 40))))
e2 += pag(te(2, '3 de 4: Lo revisamos'), E2, NF
    + paso(3, 'Revisarlo con un compañero', 'Tu compañero lee tu predicción y tus datos. Marca lo que ve.', mt(tabla(REV, [[f, '', '', ''] for f in ['La predicción tiene un porque', 'Los datos están anotados con claridad', 'Se explica la diferencia']], 52)), False)
    + paso(3, 'Lo que voy a cambiar', 'Escribe qué explicarías mejor.', RENG))
e2 += pag(te(2, '4 de 4: Versión final'), E2, NF
    + paso(4, 'Mi explicación', 'Explica con tus palabras por qué se derrite antes en uno de los vasos.', RENG)
    + antes(['Predicción con porque', 'Datos anotados cada dos minutos', 'Explicación de la diferencia']))
e2 += maestro(E2, 'Predecir y medir el tiempo que tarda el hielo en derretirse en agua dulce y en agua salada. Se evalúa la razón de la predicción y la claridad de los datos.',
    '2 sesiones de 30 min', 'Parejas', 'Hojas 1 a 4 por pareja',
    ['Dos vasos iguales por pareja', 'Agua dulce y agua con sal (dos cucharadas por 250 ml)', 'Cubitos de hielo del mismo tamaño', 'Cronómetro'],
    ['Prepara los vasos y el hielo. Nada de calor ni de bebidas.', 'Pesa la sal y apunta la cantidad.', 'Imprime las cuatro hojas.'],
    [('Predecir', '10 min', 1, 'Pregunta: «¿Por qué crees que tarda más o menos?».', 'Escriben «Creo que… porque…».', 'Acepta una razón razonada aunque no acierte.'),
     ('Medir', '20 min', 1, 'Pide que miren el reloj cada dos minutos.', 'Anotan si queda hielo.', 'Si se les olvida, señala el reloj en voz alta.'),
     ('Revisar', '10 min', 2, 'Modela cómo marcar la tabla.', 'Se explican por parejas.', 'La explicación es lo que se observa.'),
     ('Versión final', '10 min', 2, 'Recoge las diferencias en la pizarra.', 'Escriben su explicación.', 'Se valora el porqué, no que coincida.')],
    [['Predice', 'Da una razón para su predicción.', 'Escribe solo dulce o salada.'], ['Mide', 'Anota cada dos minutos sin saltarse.', 'Anota uno o dos datos.'], ['Explica', 'Dice qué pasó y por qué.', 'Dice solo cuál se derrite antes.']],
    'Sal: «La sal hace que el agua esté más fría y el hielo se derrite más despacio.» Hay que comprobarlo con los datos.',
    ['Si los vasos no son iguales, cámbialos antes de empezar.', 'Si el hielo es de tamaños distintos, usa cubitos iguales.'])

# ---------- EXPERIMENTO 3 · La rampa ----------
E3 = 'La rampa'
e3 = pag(te(3, '1 de 4: Ordeno lo que creo'), E3, NF + intro(
    'Una rampa de cartón con cuatro superficies: cartón, plástico, tela y papel de lija. Dejas caer un cubo pequeño por cada una. ¿Qué material resbala más?',
    'Ordenas los cuatro materiales de más a menos resbaladizo, con un «porque», antes de probar.',
    ['Que la predicción tenga un «porque»', 'Que ordenas los cuatro', 'Que comparas el orden previsto con el real'],
    ['Lápiz', 'Una rampa de cartón', 'Cuatro superficies', 'Un cubo pequeño']) + paso(1, 'Mi orden', 'Escribe del que más resbala al que menos, y por qué.', cajas([('1.º más resbala', 'Porque…'), ('2.º', 'Porque…'), ('3.º', 'Porque…')])))
e3 += pag(te(3, '2 de 4: Lo pruebo'), E3, NF
    + paso(2, 'Dejo caer el cubo', 'Deja caer el cubo por cada superficie. Mide hasta dónde llega.', mt(tabla([('Superficie', '28%'), ('Orden previsto', '18%'), ('Orden real', '18%'), ('Distancia (cm)', '36%')], filas_vacias(4, 4), 44))))
e3 += pag(te(3, '3 de 4: Lo revisamos'), E3, NF
    + paso(3, 'Revisarlo con un compañero', 'Tu compañero compara tu orden previsto con el real. Marca lo que ve.', mt(tabla(REV, [[f, '', '', ''] for f in ['La predicción tiene un porque', 'Se miden las cuatro superficies', 'Se compara el orden previsto con el real']], 52)), False)
    + paso(3, 'Lo que voy a cambiar', 'Escribe qué cambiarías en tu predicción.', RENG))
e3 += pag(te(3, '4 de 4: Versión final'), E3, NF
    + paso(4, 'Mi explicación final', 'Explica con tus palabras qué material resbala más y por qué.', RENG)
    + antes(['Orden previsto con porque', 'Distancias anotadas', 'Explicación de lo que cambió']))
e3 += maestro(E3, 'Ordenar cuatro superficies según cuánto resbala un cubo, predecir antes y comparar. Se evalúa la razón de la predicción y la comparación.',
    '1 sesión de 40 min', 'Grupos de tres', 'Hojas 1 a 4 por grupo',
    ['Una rampa de cartón por grupo', 'Cuatro superficies (cartón, plástico, tela, papel de lija)', 'Cubo pequeño', 'Regla'],
    ['Fija la rampa con cinta para que no se mueva.', 'Usa siempre el mismo cubo y la misma altura.', 'Imprime las cuatro hojas.'],
    [('Ordenar', '10 min', 1, 'Pregunta: «¿Qué creéis que frena el cubo?».', 'Escriben el orden con su porqué.', 'Acepta cualquier razón, aunque el orden no coincida.'),
     ('Probar', '15 min', 1, 'Pide que midan igual cada vez.', 'Dejan caer el cubo y miden.', 'Si la distancia varía mucho, repite la medida.'),
     ('Revisar', '10 min', 2, 'Modela cómo comparar los dos órdenes.', 'Se explican entre ellos.', 'Lo que se observa es la comparación.'),
     ('Versión final', '5 min', 2, 'Recoge las conclusiones.', 'Escriben su explicación.', 'Se valora que expliquen el cambio.')],
    [['Predice', 'Ordena con una razón.', 'Ordena sin razón.'], ['Mide', 'Mide cada superficie igual.', 'Mide una o dos.'], ['Compara', 'Explica qué cambió y por qué.', 'Solo dice si acertó.']],
    'Papel de lija: «Frena el cubo porque tiene rugosidades que se enganchan.» Plástico: «Resbala más porque es liso.»',
    ['Si el cubo no baja, aumenta un poco la altura.', 'Si todos ordenan igual, pide que digan una razón distinta.'])

# ---------- GUÍA GENERAL ----------
piezas = [('Formular preguntas', 'Se pregunta lo que no se sabe.'), ('Realizar predicciones', 'Se adivina antes de mirar.'), ('Razonadas', 'Con un «porque».'),
          ('Sobre el medio', 'Natural, social o cultural.'), ('Mostrando curiosidad', 'Se nota el interés.'), ('Manteniéndola', 'La curiosidad dura más de un intento.')]
col = ['#C4A470', '#8FCFAE', '#8DBBD6', '#F0CD5A', '#F1EAD6', '#C4A470']
g1 = (f'<div class="card borde"><b>Criterio 2.1 (tercer ciclo), literal.</b> «{CRIT21}»</div>'
      '<div class="card"><h3>Qué es este criterio</h3>Pide que el alumnado pregunte, prediga con razones y mantenga la curiosidad. Lo que se observa es la razón de la predicción y lo que hace después. Acertar no es una pieza.</div>'
      '<h3>Las piezas que se observan</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i + 1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i, (a, b) in enumerate(piezas)) + '</div>'
      '<div class="tres"><div class="osc"><h3>1. Pregunta</h3>Lee el reto y deja que pregunten.</div><div class="osc"><h3>2. Predice</h3>Espera a que escriban el «porque».</div><div class="osc"><h3>3. Observa</h3>Mira las piezas y usa la rúbrica.</div></div>'
      f'<div class="tres"><div class="card" style="background:#C4A470"><h3>1 · {E1}</h3>Piezas 1 · 2 · 3</div><div class="card" style="background:#8FCFAE"><h3>2 · {E2}</h3>Piezas 2 · 3 · 6</div><div class="card" style="background:#8DBBD6"><h3>3 · {E3}</h3>Piezas 3 · 4 · 5</div></div>'
      f'<p><i>{CRED30}</i></p>')
rub = [('Pregunta', '1 · 2', 'No formula preguntas.', 'Formula una pregunta si se le ayuda.', 'Formula preguntas sobre lo que observa.', 'Formula preguntas que llevan a probar algo.'),
       ('Predice con razones', '1 · 2 · 3', 'Adivina sin razón.', 'Da una razón si se le pide.', 'Predice con un «porque» en cada caso.', 'Compara razones y explica cuál es mejor.'),
       ('Mantiene la curiosidad', '2 · 3', 'Deja el experimento a la primera.', 'Repite si se le anima.', 'Repite cambiando algo por su cuenta.', 'Propone una nueva pregunta para seguir.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Pieza</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n, c in [('1 · Empiezo', '#C4A470'), ('2 · Avanzo', '#F0CD5A'), ('3 · Lo consigo', '#8FCFAE'), ('4 · Brillo', '#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Experimento {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i, r in enumerate(rub, 1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por pieza en cada experimento y quédate con el que más se repite.</p>'
      '<div class="tres"><div class="card">Experimento: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Conocimiento del medio · 5.º y 6.º · Guía general', 'Primero adivina', g1) + pag('Rúbrica', 'Rúbrica del criterio 2.1', g2)

docs = {'cm-criterio21-guia-general': guia,
        'cm-exp1-flota-o-se-hunde': e1,
        'cm-exp2-el-hielo': e2,
        'cm-exp3-la-rampa': e3}
if __name__ == '__main__':
    render(docs, pathlib.Path(__file__).resolve().parent)
