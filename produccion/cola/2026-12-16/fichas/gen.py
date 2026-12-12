# -*- coding: utf-8 -*-
# Fichas del criterio 7.2 (Matemáticas, tercer ciclo). Uso: python3 gen.py  (desde cualquier carpeta del repo)
import base64, pathlib, subprocess
from playwright.sync_api import sync_playwright
AQUI = pathlib.Path(__file__).resolve().parent
REPO = AQUI.parents[3]
def b64(p): return base64.b64encode(p.read_bytes()).decode()
F = REPO/'reel_feedback'/'fonts'
def face(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{b64(F/f)});font-weight:{w}}}"
FONTS = face('Lora','Lora.ttf','400 700')+face('Pop','Poppins-Regular.ttf',400)+face('Pop','Poppins-SemiBold.ttf',600)+face('Pop','Poppins-Bold.ttf',700)

PIZ = '''<svg class="piz" viewBox="0 0 90 120"><rect x="6" y="4" width="78" height="88" rx="9" fill="#C4A470"/><rect x="13" y="11" width="64" height="70" rx="4" fill="#3C5548"/>
<circle cx="33" cy="33" r="10" fill="#fff"/><circle cx="57" cy="33" r="10" fill="#fff"/><circle cx="35" cy="34" r="4.5" fill="#1B261F"/><circle cx="55" cy="34" r="4.5" fill="#1B261F"/>
<path d="M32 54q13 12 26 0" fill="none" stroke="#F1EAD6" stroke-width="3.5" stroke-linecap="round"/><path d="M33 92v16M57 92v16" stroke="#C4A470" stroke-width="5"/>
<ellipse cx="29" cy="111" rx="10" ry="5" fill="#C4A470"/><ellipse cx="61" cy="111" rx="10" ry="5" fill="#C4A470"/></svg>'''
ICO = '''<svg class="ico" viewBox="0 0 90 70"><rect x="5" y="6" width="58" height="58" rx="10" fill="#F1EAD6"/><path d="M20 24h14M27 17v14M40 24h14M20 48h14M40 43h14M40 53h14" stroke="#2D3E36" stroke-width="4.5" stroke-linecap="round"/><circle cx="72" cy="20" r="14" fill="#F0CD5A"/><path d="M67 16q1-7 8-5q5 4-3 9v3M72 28v1" fill="none" stroke="#1B261F" stroke-width="3" stroke-linecap="round"/></svg>'''

CSS = FONTS + '''
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'Pop';color:#1B261F;font-size:13px;line-height:1.45}
.pag{width:210mm;height:297mm;background:#F1EAD6;display:flex;flex-direction:column;overflow:hidden;page-break-after:always}
header{background:#2D3E36;color:#F1EAD6;border-bottom:7px solid #C4A470;padding:20px 40px 16px;position:relative;min-height:128px}
header .tag{display:inline-block;background:#C4A470;color:#1B261F;border-radius:20px;padding:3px 14px;font-weight:700;font-size:12px}
header h1{font-family:'Lora';font-size:29px;line-height:1.15;margin-top:10px;max-width:520px}
header .piz{position:absolute;right:36px;top:16px;width:70px}header .ico{position:absolute;right:130px;top:36px;width:76px}
main{flex:1;padding:14px 40px 10px;display:flex;flex-direction:column;gap:11px;min-height:0}
footer{background:#2D3E36;color:#F1EAD6;font-size:10.5px;padding:9px 40px;display:flex;justify-content:space-between;align-items:center}
footer b{color:#F0CD5A}.nv{width:28px;height:28px;border-radius:50%;background:#C4A470;color:#1B261F;font-weight:700;display:flex;align-items:center;justify-content:center}
.nf{display:flex;gap:40px;font-weight:600}.nf div{border-bottom:2px solid #1B261F;padding-bottom:3px}.nf div:first-child{flex:1}.nf div:last-child{width:210px}
.card{background:#fff;border-radius:12px;padding:11px 15px}.borde{border:2px solid #C4A470}
.dos{display:grid;grid-template-columns:1fr 1fr;gap:11px}.tres{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
h3{font-family:'Lora';font-size:16px;line-height:1.25;margin-bottom:3px}
.paso{display:flex;gap:12px}.num{flex:none;width:32px;height:32px;border-radius:50%;background:#C4A470;border:2px solid #1B261F;font-weight:700;display:flex;align-items:center;justify-content:center}
.crece{flex:1;display:flex;flex-direction:column;min-height:0}.chips span{display:inline-block;background:#2D3E36;color:#F1EAD6;border-radius:14px;padding:3px 13px;margin-left:8px;font-size:12px}
ul.v{list-style:none}ul.v li:before{content:"✓ ";font-weight:700;color:#2D3E36}ul,ol{padding-left:18px}ul.v{padding-left:0}
.caja{border:1.8px dashed #9a8a68;border-radius:10px;padding:7px 11px;font-weight:600;flex:1}.caja small{display:block;font-weight:400;font-size:11.5px;color:#4a5a50}
.rejilla{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:9px;margin-top:9px;min-height:0}
.renglones{flex:1;margin-top:8px;min-height:60px;background:repeating-linear-gradient(to bottom,transparent 0,transparent 31px,#b9b9b9 31px,#b9b9b9 32.5px)}
table{width:100%;border-collapse:collapse;background:#fff;font-size:12px}th{background:#C4A470;text-align:left}th,td{border:1.5px solid #1B261F;padding:6px 8px;vertical-align:top}
.antes{background:#2D3E36;color:#F1EAD6;border-radius:12px;padding:10px 16px;display:grid;grid-template-columns:130px 1fr 1fr;gap:4px 12px;font-size:12px}
.antes h3{color:#F0CD5A;grid-row:span 3}.antes span:before{content:"☐ ";font-size:15px}
.osc{background:#2D3E36;color:#F1EAD6;border-radius:12px;padding:9px 13px}.osc h3{color:#F0CD5A;font-size:14px}
.pill{background:#2D3E36;color:#fff;border-radius:10px;font-size:10px;padding:1px 9px;margin-left:6px;font-family:'Pop'}
'''

NVIMG = f'<img src="data:image/png;base64,{b64(REPO/"produccion"/"assets"/"logo_nv.png")}" style="width:30px;height:30px">'
PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Criterio: Decreto 66/2022 (Cantabria), BOC n.º 135</span>{NVIMG}</footer>'
CRED = 'Me inspiro en Jo Boaler, «Mentalidades matemáticas». Aplicación a primaria: idea propia.'
CRIT = 'Elegir actitudes positivas ante retos matemáticos, tales como la perseverancia y la responsabilidad, valorando el error como una oportunidad de aprendizaje.'

def pag(tag, titulo, cuerpo): return f'<section class="pag"><header><span class="tag">{tag}</span><h1>{titulo}</h1>{ICO}{PIZ}</header><main>{cuerpo}</main>{PIE}</section>'
NF = '<div class="nf"><div>Nombre:</div><div>Fecha:</div></div>'
def paso(n, t, ins, dentro='', crece=True):
    return f'<div class="card {"crece" if crece else ""}"><div class="paso"><span class="num">{n}</span><div><h3>{t}</h3><p>{ins}</p></div></div>{dentro}</div>'
def intro(reto, consiste, fijamos, nec):
    return (f'<div class="card borde"><b>El reto.</b> {reto}</div><div class="dos"><div class="card"><h3>En qué consiste</h3>{consiste}</div>'
            f'<div class="card"><h3>En qué nos vamos a fijar</h3><ul class="v">{"".join(f"<li>{x}</li>" for x in fijamos)}</ul></div></div>'
            f'<div class="chips"><b>Necesitas:</b>{"".join(f"<span>{x}</span>" for x in nec)}</div>')
def cajas(l): return '<div class="rejilla">' + ''.join(f'<div class="caja">{a}<small>{b}</small></div>' for a, b in l) + '</div>'
def tabla(cab, filas, alto=34):
    return '<table><tr>' + ''.join(f'<th style="width:{w}">{c}</th>' for c, w in cab) + '</tr>' + ''.join(
        f'<tr style="height:{alto}px">' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in filas) + '</table>'
def antes(l): return '<div class="antes"><h3>Antes de entregar</h3>' + ''.join(f'<span>{x}</span>' for x in l) + '</div>'
def mt(h): return f'<div style="margin-top:9px">{h}</div>'
RENG = '<div class="renglones"></div>'
REV = [('Mira y marca','38%'),('Sí','8%'),('A mejorar','13%'),('Lo que dice mi compañero','41%')]
def revision(filas, ins):
    return paso(3,'Revísalo con un compañero', ins, mt(tabla(REV, [[f,'','',''] for f in filas], 52)), False) + paso(3,'Lo que voy a cambiar','Escribe qué vas a probar o a explicar mejor.', RENG)

def maestro(titulo, deva, dur, agr, imp, material, previa, pasos, observar, ejemplo, nosale):
    normas = ['El error no se borra ni se tacha: se rodea.','Antes de dar una pista, pregunta: «¿Hasta dónde te ha salido?».','Elogia la estrategia y el intento, no solo el resultado.','Nadie tiene que enseñar su error delante de la clase si no quiere.']
    p1 = (f'<div class="card borde"><b>De qué va.</b> {deva}</div><div class="tres"><div class="osc"><h3>Duración</h3>{dur}</div><div class="osc"><h3>Agrupamiento</h3>{agr}</div><div class="osc"><h3>Impresión</h3>{imp}</div></div>'
          f'<div class="dos"><div class="card"><h3>Material</h3><ul>{"".join(f"<li>{x}</li>" for x in material)}</ul></div><div class="card"><h3>Preparación previa</h3><ol>{"".join(f"<li>{x}</li>" for x in previa)}</ol></div></div>'
          f'<div class="card borde"><h3>Cómo tratamos el error</h3><ul class="v">{"".join(f"<li>{x}</li>" for x in normas)}</ul></div><p><i>{CRED}</i></p>')
    p2 = ''.join(f'<div class="card"><div class="paso"><span class="num">{i}</span><div><h3>{n}<span class="pill">{m}</span><span class="pill">Sesión {s}</span></h3><b>Tú:</b> {tu}<br><b>El alumnado:</b> {al}<br><i><b>Ojo:</b> {ojo}</i></div></div></div>'
                 for i, (n, m, s, tu, al, ojo) in enumerate(pasos, 1))
    p3 = ('<h3>Qué observar en cada pieza</h3>' + tabla([('Pieza','24%'),('Nivel 3 (lo consigue) se ve así','40%'),('Necesita ayuda si…','36%')], observar)
          + f'<div class="dos"><div class="card"><h3>Soluciones y ejemplo</h3>{ejemplo}</div><div class="card"><h3>Si algo no sale</h3><ul>{"".join(f"<li>{x}</li>" for x in nosale)}</ul></div></div>'
          + '<p><b>Anota el nivel de cada pieza en la rúbrica de la guía general. Acertar no es una pieza: se observa cómo afronta el reto y qué hace con el error.</b></p>')
    return (pag('Guía del maestro · 1 de 3: Preparación', f'Guía del maestro: {titulo}', p1)
            + pag('Guía del maestro · 2 de 3: Paso a paso', titulo, p2)
            + pag('Guía del maestro · 3 de 3: Qué observar y cómo ayudar', titulo, p3))
def t(n, h): return f'Reto {n} · Resolución de problemas · Hoja {h}'

# ---------- RETO 1 ----------
T1 = 'Detectives del error'
r1 = pag(t(1,'1 de 4: Lo intento'), T1, NF + intro(
    'Una camiseta cuesta 20 €. Sube un 10 % y, después, baja un 10 %. ¿Cuánto cuesta ahora?',
    'Lo resuelves, investigas el error de otra persona, lo revisas y pruebas con un reto nuevo.',
    ['Que no abandones','Que señales dónde está el error','Que expliques qué pista te da','Que lo intentes otra vez'],
    ['Lápiz','Calculadora para comprobar','Un compañero'])
    + paso(1,'Resuélvelo a tu manera','Escribe o dibuja todos los pasos. Si te equivocas, no borres: rodea y sigue.', '<p style="margin-top:8px"><b>Creo que ahora cuesta:</b> __________ €</p><div class="caja" style="margin-top:8px">Mis pasos</div>'))
r1 += pag(t(1,'2 de 4: Investigo el error'), T1, NF + paso(2,'El cuaderno de Leo','Leo es un personaje inventado. Ha contestado que la camiseta vuelve a costar 20 €. Mira sus pasos y rodea el que falla.',
    mt(tabla([('Paso','14%'),('Lo que hizo Leo','86%')], [['1','El 10 % de 20 € son 2 €.'],['2','La camiseta sube: 20 + 2 = 22 €.'],['3','Después baja un 10 %: quito los mismos 2 €.'],['4','22 − 2 = 20 €.']], 40)), False)
    + paso(2,'La pista','El paso que falla es el número ____. ¿Por qué falla? ¿El 10 % de qué cantidad hay que quitar?', RENG)
    + paso(2,'Arréglalo','Escribe los pasos bien hechos.', '<div class="caja" style="margin-top:8px">La camiseta cuesta ahora ________ €</div>'))
r1 += pag(t(1,'3 de 4: Reviso con un compañero'), T1, NF + revision(['¿Se ve qué paso falla?','¿Explica por qué falla?','¿Están todos los pasos corregidos?','¿Se ha comprobado el resultado?'],'Explícale tu investigación. Tu compañero escucha y marca.'))
r1 += pag(t(1,'4 de 4: Nuevo intento'), T1, NF + paso(4,'Ahora un reto nuevo','Un juego cuesta 30 €. Baja un 20 % y, después, sube un 20 %. ¿Cuánto cuesta al final? Usa la pista que has encontrado.', '<p style="margin-top:8px"><b>Antes de calcular, creo que costará:</b> más / menos / igual que al principio (rodea).</p>'+RENG)
    + paso('★','Lo que me ha enseñado el error','Completa: «Antes pensaba que… Ahora sé que…».','<div class="renglones" style="flex:none;height:100px"></div>', False)
    + antes(['He escrito mis pasos','No he borrado los errores','He dicho qué paso fallaba','He usado la pista','He comprobado el resultado','He escrito lo que aprendí']))
r1 += maestro(T1, 'El alumnado resuelve un problema de porcentajes, busca el fallo en una solución inventada y usa esa pista en un problema nuevo.',
    '2 sesiones de 45 min','Individual y parejas','4 hojas por alumno', ['4 hojas del reto por alumno','Calculadora','Monedas o billetes de juguete (opcional)'],
    ['Resuelve tú los dos problemas.','Decide las parejas.','Imprime y grapa las 4 hojas.'],
    [('Presenta el reto','10 min',1,'Lee el problema. Pide una apuesta rápida sin calcular.','Apuestan.','No digas si aciertan.'),
     ('Intento (hoja 1)','20 min',1,'Pasa por las mesas y pregunta «¿hasta dónde te sale?».','Resuelven a su manera.','No des el procedimiento.'),
     ('Investigar (hoja 2)','25 min',1,'Presenta a Leo: su error nos ayuda.','Localizan el paso, explican y corrigen.','La clave: el segundo 10 % es de 22 €, no de 20 €.'),
     ('Revisar (hoja 3)','15 min',2,'Modela cómo marcar la tabla.','Se explican por parejas.','Se revisa la explicación, no a la persona.'),
     ('Nuevo intento (hoja 4)','30 min',2,'Recoge dos o tres pistas en la pizarra.','Resuelven y escriben lo aprendido.','Compara con su apuesta.')],
    [['1 Actitud','Sigue probando cuando no le sale.','Deja la hoja en blanco o borra todo.'],['5 Valorar el error','Rodea el paso y explica por qué falla.','Dice «está mal» sin más.'],['6 Aprender','Usa la pista en el problema nuevo.','Repite el mismo fallo.']],
    'Camiseta: 10 % de 22 € = 2,20 €; 22 − 2,20 = <b>19,80 €</b>. Juego: 30 − 6 = 24 €; 24 + 4,80 = <b>28,80 €</b>.',
    ['Si no sabe calcular el 10 %: dividir entre diez con monedas.','Si cree que da igual: probar con 100 €.','Si se frustra: que explique solo el paso 1 y siga desde ahí.'])

# ---------- RETO 2 ----------
T2 = 'Mi escalera de intentos'
r2 = pag(t(2,'1 de 4: Primer peldaño'), T2, NF + intro(
    'En una granja hay gallinas y conejos. Se cuentan 10 cabezas y 28 patas. ¿Cuántos animales hay de cada tipo?',
    'Pruebas varias estrategias y apuntas cada intento antes de pedir ayuda. Cada intento es un peldaño.',
    ['Que pruebes más de una estrategia','Que apuntes también lo que no sale','Que pidas ayuda diciendo dónde te has atascado','Que compruebes la solución'],
    ['Lápiz','Fichas o botones','Un compañero'])
    + paso(1,'Mi primer intento','Haz un dibujo o prueba con unos números.', '<div class="caja" style="margin-top:8px">Mi intento</div><p style="margin-top:8px">¿Me salen 28 patas? Sí / No. Me salen ______ patas. ¿Sobran o faltan?</p>'))
r2 += pag(t(2,'2 de 4: Subo la escalera'), T2, NF + paso(2,'Dos peldaños más','Cambia algo cada vez. Escribe qué has cambiado y qué pasa.',
    '<div class="rejilla" style="grid-template-columns:1fr">' + '<div class="caja">Peldaño 2: probar con una tabla<small>Conejos | Gallinas | Patas</small></div><div class="caja">Peldaño 3: otra idea<small>Dibujo, fichas u operaciones.</small></div></div>')
    + '<div class="card borde"><b>¿Atascado?</b> Antes de pedir ayuda, completa: «He probado con ______ y me he atascado cuando ______».</div>')
r2 += pag(t(2,'3 de 4: Reviso con un compañero'), T2, NF + revision(['¿Hay al menos dos intentos distintos?','¿Cada intento dice qué se ha cambiado?','¿Ha comprobado cabezas y patas?','¿Se entiende cómo lo ha pensado?'],'Enséñale tu escalera. Tu compañero marca.'))
r2 += pag(t(2,'4 de 4: Lo cuento y subo otro peldaño'), T2, NF + paso(4,'Mi solución','Escribe la respuesta y la estrategia que mejor te ha funcionado.', '<p style="margin-top:8px">Hay ______ conejos y ______ gallinas.</p>'+RENG)
    + paso('★','Otro reto para usar tu estrategia','En un aparcamiento hay 12 vehículos, entre motos y coches. Se cuentan 34 ruedas. ¿Cuántos hay de cada?','<div class="renglones" style="flex:none;height:170px"></div>', False)
    + antes(['He hecho varios intentos','No he borrado ninguno','He comprobado cabezas y patas','He contado mi estrategia','He probado el segundo reto','He escrito la respuesta']))
r2 += maestro(T2, 'Un problema con varias formas de resolverse. El alumnado apunta cada intento y explica dónde se atasca antes de pedir ayuda.',
    '2 sesiones de 45 min','Individual y parejas','4 hojas por alumno', ['4 hojas del reto por alumno','Fichas o botones para cabezas','Palillos para patas'],
    ['Resuelve el problema de dos formas.','Prepara las fichas por parejas.','Imprime y grapa las 4 hojas.'],
    [('Presenta el reto','10 min',1,'Lee el problema y aclara qué es una cabeza y una pata.','Cuentan con sus palabras qué se pide.','No enseñes todavía ninguna estrategia.'),
     ('Primer intento (hoja 1)','15 min',1,'Deja tiempo de atasco.','Prueban a su manera.','Que no salga es lo esperado.'),
     ('Escalera (hoja 2)','30 min',1,'Pregunta «¿qué vas a cambiar?».','Hacen otros dos intentos.','La ayuda va después de la frase del atasco.'),
     ('Revisar (hoja 3)','15 min',2,'Muestra dos intentos inventados.','Revisan por parejas.','Valora que sean distintos.'),
     ('Contar (hoja 4)','30 min',2,'Recoge estrategias en la pizarra.','Explican y resuelven el segundo reto.','No hay una única estrategia buena.')],
    [['2 Retos','Empieza aunque no sepa el camino.','Espera a que se lo expliquen.'],['3 Perseverancia','Cambia de estrategia cuando no sale.','Repite lo mismo o abandona.'],['4 Responsabilidad','Apunta sus intentos y comprueba.','No revisa lo que hace.']],
    'Granja: <b>4 conejos y 6 gallinas</b> (16 + 12 = 28). Aparcamiento: <b>5 coches y 7 motos</b> (20 + 14 = 34).',
    ['Si no sabe empezar: que dibuje 10 cabezas y ponga dos patas a cada una.','Si prueba al azar: pregunta qué pasa al cambiar una gallina por un conejo.','Si acaba enseguida: que busque otra estrategia.'])

# ---------- RETO 3 ----------
T3 = 'El reto en pareja: el huerto'
r3 = pag(t(3,'1 de 4: Nos organizamos'), T3, NF + intro(
    'Tenemos 24 metros de valla para un huerto en forma de rectángulo. Con lados de metros enteros, ¿cómo lo hacemos para tener la mayor superficie?',
    'En pareja, repartís tareas, probáis huertos distintos y decidís con datos.',
    ['Que cada uno cumpla su tarea','Que probéis varios huertos','Que corrijáis los que no gastan 24 metros','Que expliquéis la decisión'],
    ['Lápiz y regla','Papel cuadriculado','Tu pareja'])
    + paso(1,'Repartimos las tareas','Escribid los nombres. A mitad del reto os cambiáis.', '<p style="margin-top:10px">Dibuja los huertos: __________________</p><p style="margin-top:8px">Comprueba la valla: __________________</p>')
    + paso(1,'Antes de calcular, apostamos','¿Creéis que todos los huertos con 24 m de valla tienen la misma superficie? Sí / No. ¿Por qué?', RENG))
r3 += pag(t(3,'2 de 4: Probamos huertos'), T3, NF + paso(2,'Apuntad todos los intentos','Si un huerto no gasta 24 m, no lo borréis: marcadlo y escribid qué os enseña.',
    mt(tabla([('Largo','14%'),('Ancho','14%'),('Valla (m)','18%'),('Superficie (m²)','20%'),('¿Qué aprendemos?','34%')], [['']*5 for _ in range(6)], 46)), False)
    + paso(2,'Dibujad el que creéis mejor','Cada cuadrito es un metro.','<div style="flex:1;margin-top:8px;min-height:150px;background-image:linear-gradient(#c9c9c9 1px,transparent 1px),linear-gradient(90deg,#c9c9c9 1px,transparent 1px);background-size:22px 22px"></div>'))
r3 += pag(t(3,'3 de 4: Revisamos con otra pareja'), T3, NF + revision(['¿Todos los huertos válidos gastan 24 m?','¿Han probado huertos distintos?','¿Cada persona ha hecho su tarea?','¿Se entiende por qué eligen ese?'],'Intercambiad las hojas con otra pareja. La otra pareja marca.'))
r3 += pag(t(3,'4 de 4: Decidimos y contamos'), T3, NF + paso(4,'Nuestra decisión','Elegimos el huerto de ______ × ______ metros, con ______ m². Explicad cómo lo sabéis.', RENG)
    + paso('★','Y con 20 metros de valla…','Primero apostad qué huerto ganará. Después comprobadlo.','<div class="renglones" style="flex:none;height:136px"></div>', False)
    + antes(['Hemos repartido tareas','Hemos cambiado de tarea','Hemos probado varios huertos','Hemos marcado los fallos','Hemos explicado la decisión','Hemos probado con 20 m']))
r3 += maestro(T3, 'Problema abierto de perímetro y superficie para resolver en pareja. Reparten tareas, registran todos los intentos y justifican.',
    '2 sesiones de 45 min','Parejas','4 hojas por alumno', ['4 hojas del reto por alumno','Papel cuadriculado','Cuerda de 24 nudos o palillos (opcional)'],
    ['Haz tú la tabla completa.','Forma parejas.','Imprime y grapa las 4 hojas.'],
    [('Presenta el reto','10 min',1,'Repasa qué es perímetro y qué es superficie.','Apuestan.','No digas que el cuadrado es un rectángulo todavía.'),
     ('Organizar (hoja 1)','10 min',1,'Explica las dos tareas.','Reparten y escriben la apuesta.','Cambian de tarea a la mitad.'),
     ('Probar (hoja 2)','30 min',1,'Pregunta «¿os quedan huertos por probar?».','Rellenan la tabla y dibujan.','El fallo típico es confundir perímetro y superficie.'),
     ('Revisar (hoja 3)','15 min',2,'Empareja las parejas.','Revisan la hoja de otros.','Se señala con respeto y con datos.'),
     ('Decidir (hoja 4)','30 min',2,'Pregunta si un cuadrado es un rectángulo.','Justifican y prueban con 20 m.','Deja que discutan antes de responder.')],
    [['3 Perseverancia','Sigue probando huertos hasta agotar opciones.','Se queda con el primero.'],['4 Responsabilidad','Cumple su tarea y ayuda a comprobar.','Deja todo a su pareja.'],['5 Valorar el error','Corrige huertos que no gastan 24 m.','Los borra o no los detecta.']],
    'Con 24 m: 1×11, 2×10, 3×9, 4×8, 5×7 y 6×6. El mayor es <b>6×6 = 36 m²</b>. Con 20 m: <b>5×5 = 25 m²</b>.',
    ['Si mezclan perímetro y superficie: rodear con cuerda y contar cuadritos.','Si no ven que 6×6 vale: preguntar qué tiene que cumplir un rectángulo.','Si una persona lo hace todo: cambiar ya las tareas.'])

# ---------- GUÍA GENERAL ----------
col = ['#C4A470','#8FCFAE','#8DBBD6','#F0CD5A','#F1EAD6','#C4A470']
piezas = [('Elegir actitudes positivas','Decide seguir, probar o pedir ayuda concreta.'),('Ante retos matemáticos','Problemas que no salen a la primera.'),
          ('Perseverancia','Cambia de estrategia y continúa.'),('Responsabilidad','Hace su parte y revisa lo que hace.'),
          ('Valorar el error','No lo esconde: lo mira.'),('Oportunidad de aprendizaje','Usa lo que ha visto en el siguiente intento.')]
g1 = (f'<div class="card borde"><b>Criterio 7.2 (tercer ciclo), literal.</b> «{CRIT}»</div>'
      '<div class="card"><h3>Qué es este criterio</h3>No pide solo resultados. Pide observar qué hace el alumnado cuando un problema cuesta y qué hace con sus errores. Decir «ánimo» no basta: estas actividades le dan algo concreto que hacer cuando no sale.</div>'
      '<h3>Las piezas que se observan</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i+1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i,(a,b) in enumerate(piezas)) + '</div>'
      '<div class="tres"><div class="osc"><h3>1. Cuenta el reto</h3>Lee en voz alta el reto de la ficha.</div><div class="osc"><h3>2. Deja atascarse</h3>Espera antes de ayudar.</div><div class="osc"><h3>3. Observa</h3>Mira las piezas y usa la rúbrica.</div></div>'
      f'<div class="tres"><div class="card" style="background:#C4A470"><h3>1 · {T1}</h3>Piezas 1 · 5 · 6</div><div class="card" style="background:#8FCFAE"><h3>2 · {T2}</h3>Piezas 2 · 3 · 4</div><div class="card" style="background:#8DBBD6"><h3>3 · El reto en pareja</h3>Piezas 3 · 4 · 5</div></div><p><i>{CRED}</i></p>')
rub = [('Actitud','1','Abandona si no se le acompaña.','Sigue cuando se le anima.','Elige por sí mismo seguir o pedir ayuda concreta.','Además anima a otros a seguir.'),
       ('Retos','2','Espera a que se lo expliquen.','Empieza con una pista.','Empieza aunque no conozca el camino.','Busca variantes del reto.'),
       ('Perseverancia','2 · 3','Hace un solo intento.','Repite con pequeños cambios.','Cambia de estrategia cuando no sale.','Compara estrategias y explica cuál conviene.'),
       ('Responsabilidad','2 · 3','No termina su parte.','Hace su parte si se le recuerda.','Hace su parte y la comprueba.','Ayuda a organizar y revisar el trabajo.'),
       ('Valorar el error','1 · 3','Lo borra o lo esconde.','Ve que hay un fallo.','Señala dónde está y explica por qué.','Saca una regla útil para otros problemas.'),
       ('Aprendizaje','1','Repite el mismo fallo.','Lo corrige con ayuda.','Usa la pista en el siguiente intento.','La aplica a un problema distinto.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Pieza</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n,c in [('1 · Empiezo','#C4A470'),('2 · Avanzo','#F0CD5A'),('3 · Lo consigo','#8FCFAE'),('4 · Brillo','#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i,r in enumerate(rub,1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por pieza en cada reto y quédate con el que más se repite.</p>'
      '<div class="tres"><div class="card">Actividad: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Matemáticas · 6.º de primaria · Guía general', 'El error también enseña', g1) + pag('Rúbrica', 'Rúbrica del criterio 7.2', g2)

docs = {'mates-7-2-reto1-detectives-del-error': r1, 'mates-7-2-reto2-mi-escalera-de-intentos': r2, 'mates-7-2-reto3-el-huerto-en-pareja': r3, 'mates-7-2-guia-general': guia}
with sync_playwright() as p:
    nav = p.chromium.launch(); pg = nav.new_page(viewport={'width':794,'height':1123})
    for nombre, cuerpo in docs.items():
        h = f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{cuerpo}'
        pg.set_content(h); pg.evaluate('document.fonts.ready'); pg.emulate_media(media='print')
        mal = pg.evaluate('''()=>[...document.querySelectorAll('.pag')].map((s,i)=>{const m=s.querySelector('main');let max=0;
          m.querySelectorAll('*').forEach(e=>{if(!e.closest('svg'))max=Math.max(max,e.getBoundingClientRect().bottom)});
          const o=[...m.querySelectorAll('.card,.rejilla,.caja')].some(e=>e.scrollHeight>e.clientHeight+3);
          return [i+1,Math.round(max-m.getBoundingClientRect().bottom),o]}).filter(x=>x[1]>0||x[2])''')
        print(nombre, 'desbordes:', mal)
        pg.pdf(path=str(AQUI/f'{nombre}.pdf'), format='A4', print_background=True)
