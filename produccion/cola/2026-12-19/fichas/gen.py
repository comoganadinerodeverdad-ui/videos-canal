# -*- coding: utf-8 -*-
# Fichas del reel «Me aburro» (19-dic): juego libre y curiosidad, sin criterio. Uso: python3 gen.py  (desde cualquier carpeta del repo)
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
COHETE = '''<svg class="ico" viewBox="0 0 90 70"><path d="M45 2c10 8 14 18 14 28v22H31V30c0-10 4-20 14-28z" fill="#C4A470" stroke="#F1EAD6" stroke-width="2"/><circle cx="45" cy="28" r="7" fill="#8DBBD6" stroke="#F1EAD6" stroke-width="2"/>
<path d="M31 38l-10 14h10zM59 38l10 14h-10z" fill="#8FCFAE"/><path d="M38 54l7 14 7-14z" fill="#F0CD5A"/><path d="M8 10l2 5 5 1-4 3 1 5-4-3-4 3 1-5-4-3 5-1zM80 34l2 4 4 1-3 2 1 4-4-2-3 2 1-4-3-2 4-1z" fill="#F0CD5A"/></svg>'''
LUPA = '''<svg class="ico" viewBox="0 0 90 70"><circle cx="36" cy="30" r="21" fill="#8DBBD6" stroke="#F1EAD6" stroke-width="5"/><path d="M51 45l20 19" stroke="#C4A470" stroke-width="9" stroke-linecap="round"/>
<path d="M30 36c2-8 8-12 12-12" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M76 6c0 7 6 10 6 10s-6 3-6 10c0-7-6-10-6-10s6-3 6-10z" fill="#F0CD5A"/></svg>'''
ICO = COHETE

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
.renglones{flex:1;margin-top:8px;min-height:60px;}
table{width:100%;border-collapse:collapse;background:#fff;font-size:12px}th{background:#C4A470;text-align:left}th,td{border:1.5px solid #1B261F;padding:6px 8px;vertical-align:top}
.antes{background:#2D3E36;color:#F1EAD6;border-radius:12px;padding:10px 16px;display:grid;grid-template-columns:130px 1fr 1fr;gap:4px 12px;font-size:12px}
.antes h3{color:#F0CD5A;grid-row:span 3}.antes span:before{content:"☐ ";font-size:15px}
.osc{background:#2D3E36;color:#F1EAD6;border-radius:12px;padding:9px 13px}.osc h3{color:#F0CD5A;font-size:14px}
.pill{background:#2D3E36;color:#fff;border-radius:10px;font-size:10px;padding:1px 9px;margin-left:6px;font-family:'Pop'}
'''

NVIMG = f'<img src="data:image/png;base64,{b64(REPO/"produccion"/"assets"/"logo_nv.png")}" style="width:30px;height:30px">'
PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Juego libre y curiosidad · En casa o en clase</span>{NVIMG}</footer>'
CRED = 'Me inspiro en Catherine L\'Ecuyer, «Educar en el asombro». Aplicación a primaria: idea propia.'

def pag(tag, titulo, cuerpo, ico=None): return f'<section class="pag"><header><span class="tag">{tag}</span><h1>{titulo}</h1>{ico or ICO}{PIZ}</header><main>{cuerpo}</main>{PIE}</section>'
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
    return paso(3,'Revísalo con un compañero', ins, mt(tabla(REV, [[f,'','',''] for f in filas], 52)), False) + paso(3,'Lo que voy a cambiar','Escribe qué vas a probar o a hacer de otra manera.', RENG)

def t(n, h): return f'Reto {n} · {"Inventar" if n == 1 else "Observar"} · Hoja {h}'

def linea(t): return f'<p style="margin-top:9px">{t}</p>'
def hueco(t, alto): return f'<div class="caja" style="flex:none;height:{alto}px;margin-top:8px">{t}</div>'


def maestro(titulo, deva, dur, agr, imp, material, previa, pasos, observar, ejemplo, nosale, ico=None):
    normas = ['No des la solución: pregunta «¿y qué se te ocurre?».','Que proteste o se aburra al principio es normal: espera un poco.','Lo que no sale a la primera también vale: se prueba otra vez.','Comenta lo que ha hecho («has cambiado la idea»), no cómo es.']
    p1 = (f'<div class="card borde"><b>De qué va.</b> {deva}</div><div class="tres"><div class="osc"><h3>Duración</h3>{dur}</div><div class="osc"><h3>Agrupamiento</h3>{agr}</div><div class="osc"><h3>Impresión</h3>{imp}</div></div>'
          f'<div class="dos"><div class="card"><h3>Material</h3><ul>{"".join(f"<li>{x}</li>" for x in material)}</ul></div><div class="card"><h3>Preparación previa</h3><ol>{"".join(f"<li>{x}</li>" for x in previa)}</ol></div></div>'
          f'<div class="card borde"><h3>Acompañar sin dirigir</h3><ul class="v">{"".join(f"<li>{x}</li>" for x in normas)}</ul></div><p><i>{CRED}</i></p>')
    p2 = ''.join(f'<div class="card"><div class="paso"><span class="num">{i}</span><div><h3>{n}<span class="pill">{m}</span><span class="pill">Sesión {s}</span></h3><b>Tú:</b> {tu}<br><b>El alumnado:</b> {al}<br><i><b>Ojo:</b> {ojo}</i></div></div></div>'
                 for i, (n, m, s, tu, al, ojo) in enumerate(pasos, 1))
    p3 = ('<h3>Qué observar en cada pieza</h3>' + tabla([('Pieza','24%'),('Nivel 3 (lo consigue) se ve así','40%'),('Necesita ayuda si…','36%')], observar)
          + f'<div class="dos"><div class="card"><h3>Ejemplo</h3>{ejemplo}</div><div class="card"><h3>Si algo no sale</h3><ul>{"".join(f"<li>{x}</li>" for x in nosale)}</ul></div></div>'
          + '<p><b>Anota el nivel de cada pieza en la rúbrica de la guía general. No se mira si el resultado es bonito: se mira cómo piensa, prueba y pregunta.</b></p>')
    return (pag('Guía del maestro · 1 de 3: Preparación', f'Guía del maestro: {titulo}', p1, ico)
            + pag('Guía del maestro · 2 de 3: Paso a paso', titulo, p2, ico)
            + pag('Guía del maestro · 3 de 3: Qué observar y cómo ayudar', titulo, p3, ico))
def dibujos(rotulos, alto=170):
    return '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;margin-top:8px">' + ''.join(f'<div class="caja" style="height:{alto}px">{a}<small>{b}</small></div>' for a,b in rotulos) + '</div>'
REV = [('Mira y marca','38%'),('Sí','8%'),('A mejorar','13%'),('Lo que dice mi compañero','41%')]
def revision(filas, ins):
    return paso(3,'Revísalo con un compañero', ins, mt(tabla(REV, [[f,'','',''] for f in filas], 52)), False) + paso(3,'Lo que voy a cambiar','Elige una sola cosa y escribe cómo la vas a hacer.', RENG)

# RETO 1 · Mi caja de inventos (se observa: planifica y cambia la idea)
T1 = 'Mi caja de inventos'
r1 = pag(t(1,'1 de 4: Tengo ideas'), T1, NF + intro(
    'Tienes una <b>caja de cartón</b> y cosas de casa que ya nadie usa. ¿En qué la puedes convertir? Un cohete, una casa, un coche, un robot… Tú decides.',
    'Imaginas varias ideas, eliges una, la dibujas, la construyes y cuentas qué cambiaste por el camino.',
    ['Que tengas más de una idea','Que hagas un plan antes de empezar','Que pruebes si funciona','Que cambies la idea si no sale'],
    ['Una caja de cartón','Cinta adhesiva','Papeles y cartulinas','Tijeras (con un adulto)','Colores'])
    + paso(1,'Antes de tocar la caja, imagina','Escribe o dibuja tres ideas distintas. Después elige una.', cajas([('Idea 1',''),('Idea 2',''),('Idea 3',''),('Elijo la idea número… porque…','')])))
r1 += pag(t(1,'2 de 4: Hago un plan'), T1, NF
    + paso(2,'Dibuja tu invento','Dibuja cómo quieres que quede. Pon flechas y nombres a las partes.', '<div class="caja" style="margin-top:8px;height:330px;flex:none">Así será mi invento</div>', False)
    + paso(2,'Lo que necesito','Escribe los materiales y marca si ya los tienes.', mt(tabla([('Material','46%'),('¿Lo tengo?','16%'),('Si no lo tengo, uso…','38%')], [['','',''],['','',''],['','',''],['','','']], 34)), False)
    + '<div class="card crece"><b>Primero haré… y después…</b>' + RENG + '</div>')
r1 += pag(t(1,'3 de 4: Construyo y pruebo'), T1, NF
    + paso(3,'Construye y prueba cada parte','Cada vez que pruebes algo, apúntalo. Si no sale, no pasa nada: es parte del invento.',
        mt(tabla([('Lo que he probado','40%'),('¿Ha funcionado?','18%'),('Lo que he cambiado','42%')], [['','',''],['','',''],['','',''],['','',''],['','','']], 62)), False)
    + '<div class="card crece"><h3>Mi idea ha cambiado así</h3>Antes quería… y ahora…' + RENG + '</div>')
r1 += pag(t(1,'4 de 4: Mi invento terminado'), T1, NF
    + paso(4,'Así ha quedado','Dibújalo como es de verdad (o pega una foto).', '<div class="caja" style="margin-top:8px;height:290px;flex:none">Mi invento</div>', False)
    + '<div class="dos"><div class="card"><b>Se llama…</b><div class="renglones" style="height:64px;flex:none"></div></div><div class="card"><b>Sirve para…</b><div class="renglones" style="height:64px;flex:none"></div></div></div>'
    + '<div class="card crece"><b>Se lo enseño a alguien y me dice…</b>' + RENG + '</div>'
    + antes(['He tenido varias ideas','He hecho un plan','He probado las partes','He cambiado algo','He recogido el material','Lo he enseñado']))
r1 += maestro(T1, 'Un reto de juego libre con una caja de cartón. No hay modelo que copiar: la idea es suya. Se observa cómo planifica, prueba y cambia la idea.',
    '2 ratos de 45 min','Solo, en pareja o en familia','4 hojas por niño o niña', ['Cajas de cartón (una por niño o pareja)','Cinta, papeles, cartulinas, tubos, tapones','Tijeras y colores'],
    ['Junta material sencillo en una caja común.','No enseñes ejemplos terminados: cortan la imaginación.','Imprime y grapa las 4 hojas.'],
    [('Ideas (hoja 1)','10 min',1,'Pregunta: «¿En qué se puede convertir esta caja?».','Escriben o dibujan tres ideas.','Si dice «no sé», espera. Las ideas llegan después del aburrimiento.'),
     ('Plan (hoja 2)','15 min',1,'Pide un dibujo con flechas antes de cortar nada.','Dibujan y hacen la lista de material.','Si falta algo, que busque con qué sustituirlo.'),
     ('Construir y probar (hoja 3)','45 min',2,'Acompaña sin tocar: «¿Qué has probado?».','Construyen, prueban y apuntan.','Lo que no sale es lo más interesante: que lo apunte.'),
     ('Enseñarlo (hoja 4)','15 min',2,'Organiza una pequeña exposición o enseñadlo en casa.','Cuentan su invento y qué cambiaron.','Valora el cambio de idea, no lo bonito que ha quedado.')],
    [['1 Imaginar','Propone varias ideas distintas.','Copia la idea de otro o se queda en una.'],['2 Planificar','Dibuja y prevé el material antes de empezar.','Empieza a cortar sin saber qué hará.'],['3 Cambiar la idea','Si algo no sale, busca otra manera.','Abandona o pide que se lo hagan.'],['4 Construir y probar','Prueba cada parte y la mejora.','Lo da por terminado sin probarlo.']],
    '«Quería que fuera un cohete con alas, pero las alas se caían. Las he hecho más pequeñas y las he pegado por dentro.»',
    ['Si se bloquea: dale solo un material más y espera.','Si pide que se lo hagas: «¿qué probarías tú?».','Si se frustra: que lo deje un rato y vuelva luego.'])

# RETO 2 · Cinco minutos de mirar (se observa la curiosidad)
T2 = 'Cinco minutos de mirar'
r2 = pag(t(2,'1 de 4: Elijo qué mirar'), T2, NF + intro(
    'Elige algo que tengas cerca: una planta, la ventana, una piedra, una cuchara, una hoja del suelo. Lo vas a mirar <b>cinco minutos</b>, sin prisa.',
    'Miras despacio, apuntas lo que descubres, te haces preguntas y buscas la respuesta a una de ellas.',
    ['Que mires con calma','Que te fijes en los detalles','Que te hagas preguntas','Que busques una respuesta'],
    ['Un reloj','Lápiz y colores','Una lupa (si tienes)'], ) .replace('','')
    + paso(1,'Antes de mirar','Completa las cuatro cajas.', cajas([('¿Qué voy a mirar?',''),('¿Dónde está?',''),('¿Qué creo que voy a ver?',''),('¿Lo había mirado bien alguna vez?','')])), LUPA)
r2 += pag(t(2,'2 de 4: Miro cinco minutos'), T2, NF
    + paso(2,'Mira y dibuja','Pon el reloj. Durante cinco minutos solo miras y dibujas lo que ves, con todos los detalles.', '<div class="caja" style="margin-top:8px;height:300px;flex:none">Lo que veo</div>', False)
    + paso(2,'Mis sentidos','Escribe lo que descubres con cada sentido. Si uno no sirve, déjalo en blanco.',
        mt(tabla([('Sentido','22%'),('Lo que he descubierto','78%')], [['Veo (forma, color, tamaño)',''],['Toco (¿es suave, áspero, frío?)',''],['Oigo',''],['Huelo','']], 52)), False), LUPA)
r2 += pag(t(2,'3 de 4: Me hago preguntas'), T2, NF
    + paso(3,'Me pregunto…','Escribe todas las preguntas que se te ocurran. No hace falta saber la respuesta.',
        mt(tabla([('Mi pregunta','58%'),('¿Cómo lo puedo averiguar?','42%')], [['¿Por qué…?',''],['¿Cómo…?',''],['¿Qué pasaría si…?',''],['¿Para qué…?',''],['','']], 72)), False)
    + '<div class="card crece"><b>Rodea con un círculo tu pregunta favorita y escribe por qué te interesa.</b>' + RENG + '</div>', LUPA)
r2 += pag(t(2,'4 de 4: Busco una respuesta'), T2, NF
    + paso(4,'Averígualo','Prueba, pregunta a alguien o búscalo en un libro.', '<div class="caja" style="margin-top:8px;flex:none;height:70px">Mi pregunta favorita es…</div>', False)
    + '<div class="card crece"><h3>Lo que he averiguado</h3>Lo he averiguado probando / preguntando / en un libro (rodea).' + RENG + '</div>'
    + '<div class="card crece"><h3>Ahora me pregunto…</h3>' + RENG + '</div>'
    + antes(['He mirado cinco minutos','He dibujado los detalles','He usado mis sentidos','He hecho varias preguntas','He elegido mi favorita','He buscado la respuesta']), LUPA)
r2 += maestro(T2, 'Un rato de observación tranquila de algo cotidiano. Mirar despacio despierta preguntas. Se observa la curiosidad: qué se pregunta y cómo busca la respuesta.',
    '2 ratos de 30 min','Solo o en pareja','4 hojas por niño o niña', ['Objetos cotidianos o algo del patio o la calle','Lupas (si hay)','Un reloj o cronómetro'],
    ['Elige un lugar tranquilo, sin pantallas cerca.','Mira tú también algo cinco minutos y apunta tus preguntas.','Imprime y grapa las 4 hojas.'],
    [('Elegir (hoja 1)','5 min',1,'Pregunta: «¿Qué miras todos los días sin verlo?».','Eligen qué mirar.','Mejor algo pequeño y cercano que algo espectacular.'),
     ('Mirar (hoja 2)','15 min',1,'Pon el reloj y mira tú también en silencio.','Miran, dibujan y usan los sentidos.','Los primeros minutos cuesta: es normal que diga «ya está».'),
     ('Preguntas (hoja 3)','15 min',2,'Lee tus preguntas en voz alta para animar.','Escriben preguntas y eligen una.','Todas valen. No corrijas las «raras»: suelen ser las mejores.'),
     ('Averiguar (hoja 4)','20 min',2,'Ayuda a buscar, pero que pruebe o pregunte él o ella.','Buscan la respuesta y anotan nuevas preguntas.','Si no hay respuesta, también vale: la pregunta sigue viva.')],
    [['5 Observar','Se fija en detalles que antes no veía.','Mira un momento y dice «ya está».'],['6 Preguntar','Hace varias preguntas propias y distintas.','Solo describe, sin preguntarse nada.'],['4 Probar y buscar','Busca la respuesta probando o preguntando.','Espera a que se la den.']],
    '«Las hojas de la planta tienen pelitos. ¿Para qué sirven? He tocado otra planta y no tiene. ¿Será por el frío?»',
    ['Si dice que se aburre: espera. Después del aburrimiento suele llegar la primera pregunta.','Si no se le ocurren preguntas: empieza tú la frase «¿Qué pasaría si…?».','Si quiere la respuesta ya: «¿Cómo lo podrías averiguar tú?».'], LUPA)

# GUÍA GENERAL
col = ['#C4A470','#8FCFAE','#8DBBD6','#F0CD5A','#F1EAD6','#C4A470']
piezas = [('Imaginar','Propone ideas propias y distintas.'),('Planificar','Piensa antes de hacer: dibuja, prevé material.'),
          ('Cambiar la idea','Si algo no sale, busca otra manera.'),('Probar y buscar','Prueba, comprueba y busca respuestas.'),
          ('Observar','Mira con calma y se fija en detalles.'),('Preguntar','Se hace preguntas propias.')]
g1 = ('<div class="card borde"><b>«Me aburro».</b> Es la frase que más se oye en vacaciones. Muchas veces la respuesta rápida es una pantalla. Estas fichas proponen otra: esperar un poco, dejar cosas sencillas a mano y acompañar sin dirigir. Del aburrimiento puede salir el juego.</div>'
      '<div class="card"><h3>Qué hacer cuando dice «me aburro»</h3><ul class="v"><li>No le llenes todas las horas: deja ratos libres, sin pantalla.</li><li>Ten a mano cosas sencillas: cajas, papeles, cinta, colores, una lupa.</li><li>Si protesta, espera. Es normal: nadie le está diciendo qué hacer.</li><li>Cuando empiece a inventar, no corrijas. Pregunta «¿qué estás haciendo?».</li></ul></div>'
      '<h3>Lo que se observa</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i+1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i,(a,b) in enumerate(piezas)) + '</div>'
      '<div class="tres"><div class="osc"><h3>1. Espera</h3>El aburrimiento dura un rato. Déjalo.</div><div class="osc"><h3>2. Deja material</h3>Sencillo y a mano, sin instrucciones.</div><div class="osc"><h3>3. Observa</h3>Mira y pregunta. No lo hagas tú.</div></div>'
      f'<div class="dos"><div class="card" style="background:#C4A470"><h3>Reto 1 · {T1}</h3>Imagina, dibuja y construye con material de casa. Piezas 1 · 2 · 3 · 4</div><div class="card" style="background:#8DBBD6"><h3>Reto 2 · {T2}</h3>Observa algo y apunta preguntas. Piezas 4 · 5 · 6</div></div><p><i>{CRED}</i></p>')
rub = [('Imaginar','1','Espera a que le den una idea.','Tiene una idea, parecida a algo visto.','Propone varias ideas propias.','Combina ideas de forma sorprendente.'),
       ('Planificar','1','Empieza sin pensar qué hará.','Piensa algo, sin dibujarlo.','Dibuja un plan y prevé el material.','Ordena los pasos y prevé problemas.'),
       ('Cambiar la idea','1','Abandona si algo no sale.','Cambia con ayuda.','Busca otra manera cuando algo falla.','Mejora su idea a partir del fallo.'),
       ('Probar y buscar','1 · 2','Lo da por terminado sin probar.','Prueba si se le pide.','Prueba y busca respuestas por su cuenta.','Compara varias pruebas y saca conclusiones.'),
       ('Observar','2','Mira un momento y lo deja.','Ve lo evidente.','Mira con calma y se fija en detalles.','Descubre detalles que nadie había visto.'),
       ('Preguntar','2','No se hace preguntas.','Pregunta lo que se le sugiere.','Hace preguntas propias y distintas.','Encadena preguntas nuevas a partir de lo que averigua.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Pieza</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n,c in [('1 · Empiezo','#C4A470'),('2 · Avanzo','#F0CD5A'),('3 · Lo consigo','#8FCFAE'),('4 · Brillo','#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i,r in enumerate(rub,1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> no es un examen. Marca lo que veas en cada reto y fíjate en cómo cambia de una vez a otra.</p>'
      '<div class="tres"><div class="card">Reto: ______</div><div class="card">Fecha: ______</div><div class="card">Lo que más ha cambiado: ____</div></div>')
guia = pag('Primaria · En casa o en clase · Guía general', 'Me aburro: acompañar sin dirigir', g1) + pag('Rúbrica', 'Qué se observa en los retos', g2)

docs = {'me-aburro-guia-general': guia, 'me-aburro-reto1-mi-caja-de-inventos': r1, 'me-aburro-reto2-cinco-minutos-de-mirar': r2}
with sync_playwright() as p:
    import os; nav = p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else p.chromium.launch(); pg = nav.new_page(viewport={'width':794,'height':1123})
    for nombre, cuerpo in docs.items():
        h = f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{cuerpo}'
        pg.set_content(h); pg.evaluate('document.fonts.ready'); pg.emulate_media(media='print')
        pg.evaluate('''()=>{const raya=(p,css)=>{const d=document.createElement('div');d.style.cssText='position:absolute;'+css;p.appendChild(d)};
          document.querySelectorAll('.renglones,.cuadricula').forEach(e=>{e.style.position='relative';e.style.overflow='hidden';const h=e.clientHeight,w=e.clientWidth;
          if(e.classList.contains('renglones')){for(let y=31;y<h;y+=32)raya(e,`left:0;right:0;top:${y}px;border-top:1.5px solid #b9b9b9`)}
          else{for(let y=0;y<h;y+=22)raya(e,`left:0;right:0;top:${y}px;border-top:1px solid #c9c9c9`);for(let x=0;x<w;x+=22)raya(e,`top:0;bottom:0;left:${x}px;border-left:1px solid #c9c9c9`)}})}''')
        mal = pg.evaluate('''()=>[...document.querySelectorAll('.pag')].map((s,i)=>{const m=s.querySelector('main');let max=0;
          m.querySelectorAll('*').forEach(e=>{if(!e.closest('svg'))max=Math.max(max,e.getBoundingClientRect().bottom)});
          const o=[...m.querySelectorAll('.card,.rejilla,.caja')].some(e=>e.scrollHeight>e.clientHeight+3);
          return [i+1,Math.round(max-m.getBoundingClientRect().bottom),o]}).filter(x=>x[1]>0||x[2])''')
        print(nombre, 'desbordes:', mal)
        pg.pdf(path=str(AQUI/f'{nombre}.pdf'), format='A4', print_background=True)
