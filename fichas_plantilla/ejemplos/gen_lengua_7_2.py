# -*- coding: utf-8 -*-
# Fichas del criterio 7.2 (Lengua, tercer ciclo). Uso: python3 gen.py  (desde cualquier carpeta del repo)
import base64, pathlib, subprocess
from playwright.sync_api import sync_playwright
AQUI = pathlib.Path(__file__).resolve().parent
REPO = next(d for d in AQUI.parents if (d/'produccion'/'assets'/'logo_nv.png').exists() and (d/'reel_feedback'/'fonts').exists())  # raíz del repo, esté donde esté la carpeta
def b64(p): return base64.b64encode(p.read_bytes()).decode()
F = REPO/'reel_feedback'/'fonts'
def face(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{b64(F/f)});font-weight:{w}}}"
FONTS = face('Lora','Lora.ttf','400 700')+face('Pop','Poppins-Regular.ttf',400)+face('Pop','Poppins-SemiBold.ttf',600)+face('Pop','Poppins-Bold.ttf',700)

PIZ = '''<svg class="piz" viewBox="0 0 90 120"><rect x="6" y="4" width="78" height="88" rx="9" fill="#C4A470"/><rect x="13" y="11" width="64" height="70" rx="4" fill="#3C5548"/>
<circle cx="33" cy="33" r="10" fill="#fff"/><circle cx="57" cy="33" r="10" fill="#fff"/><circle cx="35" cy="34" r="4.5" fill="#1B261F"/><circle cx="55" cy="34" r="4.5" fill="#1B261F"/>
<path d="M32 54q13 12 26 0" fill="none" stroke="#F1EAD6" stroke-width="3.5" stroke-linecap="round"/><path d="M33 92v16M57 92v16" stroke="#C4A470" stroke-width="5"/>
<ellipse cx="29" cy="111" rx="10" ry="5" fill="#C4A470"/><ellipse cx="61" cy="111" rx="10" ry="5" fill="#C4A470"/></svg>'''
LIBRO = '''<svg class="ico" viewBox="0 0 90 70"><path d="M4 10q22-8 41 2q19-10 41-2v52q-22-6-41 3q-19-9-41-3z" fill="#F1EAD6"/><path d="M45 12v53" stroke="#C4A470" stroke-width="3"/>
<path d="M13 24h22M13 35h22M13 46h22M55 24h22M55 35h22M55 46h22" stroke="#2D3E36" stroke-width="3.5" stroke-linecap="round"/><circle cx="76" cy="10" r="9" fill="#C4A470"/></svg>'''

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
PIE = '<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Criterio: Decreto 66/2022 (Cantabria), BOC n.º 135</span><span class="nv">NV</span></footer>'
CRED = 'Me inspiro en Aidan Chambers, «Dime». Aplicación a primaria: idea propia.'
CRIT = 'Compartir la experiencia de lectura, en soportes diversos, participando en comunidades lectoras en el ámbito escolar o social.'

def pag(tag, titulo, cuerpo): return f'<section class="pag"><header><span class="tag">{tag}</span><h1>{titulo}</h1>{LIBRO}{PIZ}</header><main>{cuerpo}</main>{PIE}</section>'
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
REV = [('Mira y marca','38%'),('Sí','8%'),('A mejorar','13%'),('Lo que dice mi compañero','41%')]

def maestro(titulo, deva, dur, agr, imp, material, previa, normas, pasos, observar, ejemplo, nosale):
    p1 = (f'<div class="card borde"><b>De qué va.</b> {deva}</div><div class="tres"><div class="osc"><h3>Duración</h3>{dur}</div><div class="osc"><h3>Agrupamiento</h3>{agr}</div><div class="osc"><h3>Impresión</h3>{imp}</div></div>'
          f'<div class="dos"><div class="card"><h3>Material</h3><ul>{"".join(f"<li>{x}</li>" for x in material)}</ul></div><div class="card"><h3>Preparación previa</h3><ol>{"".join(f"<li>{x}</li>" for x in previa)}</ol></div></div>'
          f'<div class="card borde"><h3>{normas[0]}</h3><ul class="v">{"".join(f"<li>{x}</li>" for x in normas[1])}</ul></div><p><i>{CRED}</i></p>')
    p2 = ''.join(f'<div class="card"><div class="paso"><span class="num">{i}</span><div><h3>{n}<span class="pill">{m}</span><span class="pill">Sesión {s}</span></h3><b>Tú:</b> {tu}<br><b>El alumnado:</b> {al}<br><i><b>Ojo:</b> {ojo}</i></div></div></div>'
                 for i, (n, m, s, tu, al, ojo) in enumerate(pasos, 1))
    p3 = ('<h3>Qué observar en cada pieza</h3>' + tabla([('Pieza','24%'),('Nivel 3 (lo consigue) se ve así','40%'),('Necesita ayuda si…','36%')], observar)
          + f'<div class="dos"><div class="card"><h3>Ejemplo</h3>{ejemplo}</div><div class="card"><h3>Si algo no sale</h3><ul>{"".join(f"<li>{x}</li>" for x in nosale)}</ul></div></div>'
          + '<p><b>Anota el nivel de cada pieza en la rúbrica de la guía general. No hace falta corregir la ortografía de la conversación: se observa cómo comparte y cómo participa.</b></p>')
    return (pag('Guía del maestro · 1 de 3: Preparación', f'Guía del maestro: {titulo}', p1)
            + pag('Guía del maestro · 2 de 3: Paso a paso', titulo, p2)
            + pag('Guía del maestro · 3 de 3: Qué observar y cómo ayudar', titulo, p3))

# ---------- RETO 1 ----------
T1 = 'Mis cuatro tarjetas de lector'
def t(n, h): return f'Reto {n} · Conversación · Hoja {h}'
r1 = pag(t(1,'1 de 4: Preparo mis tarjetas'), T1, NF + intro(
    'En clase vamos a hablar de libros como se habla de una película al salir del cine. ¡Sin examen!',
    'Piensas en un libro o un cuento que hayas leído, preparas cuatro tarjetas y compartes una en el corro.',
    ['Que cuentes lo que te pasó al leer','Que pongas ejemplos del libro','Que escuches a los demás','Que compartas de más de una manera'],
    ['Un libro leído','Lápiz','Un compañero'])
    + paso(1,'Rellena tus cuatro tarjetas','Escribe o dibuja en cada una. No hay respuestas malas.<br>Libro: ______________________________________',
      cajas([('Algo que me ha gustado','Una parte, un personaje, un dibujo…'),('Algo que no me ha gustado','Decirlo también vale.'),('Algo que me ha dejado con dudas','«No entiendo…», «Me pregunto…»'),('Algo que se repite o me suena','Dentro del libro, en otro libro o en tu vida.')])))
r1 += pag(t(1,'2 de 4: Preparo lo que voy a contar'), T1, NF + paso(2,'Elige una tarjeta y cuenta más',
    'Rodea la tarjeta que vas a llevar al corro: <b>Gustó · No gustó · Dudas · Me suena</b><br>Ahora escribe lo que vas a decir. Pon un ejemplo del libro. Puedes empezar así:',
    '<p class="chips"><span>Me llamó la atención cuando…</span><span>No entiendo…</span><span>Me recuerda a…</span></p><div class="renglones"></div>'))
r1 += pag(t(1,'3 de 4: Ensayo con un compañero'), T1, NF + paso(3,'Cuéntaselo a un compañero','Dilo en voz alta, sin leerlo todo. Tu compañero escucha y marca. Después te dice: «Dime más sobre…».',
    '<div style="margin-top:9px">' + tabla(REV, [['¿Se entiende de qué parte hablas?','','',''],['¿Pones un ejemplo del libro?','','',''],['¿Cuentas lo que te pasó al leer?','','',''],['¿Se te oye y miras a quien escucha?','','','']], 50) + '</div>', False)
    + paso(3,'Lo que voy a cambiar','Escribe qué vas a decir mejor y qué te preguntó tu compañero.','<div class="renglones"></div>'))
r1 += pag(t(1,'4 de 4: Comparto en el corro y en el mural'), T1, NF + paso(4,'Cuéntalo en el corro y haz tu tarjeta para el mural',
    'Primero cuéntalo de viva voz. Después escribe aquí tu tarjeta: título, autor, tu idea y un dibujo.',
    '<p style="margin-top:8px"><b>Título y autor:</b> ____________________________________________</p><div class="renglones" style="flex:1.2"></div><div class="caja" style="margin-top:8px">Mi dibujo</div>')
    + paso('★','Una idea de otra persona que me ha hecho pensar','Escríbela con tus palabras.','<div class="renglones" style="flex:none;height:66px"></div>', False)
    + antes(['He puesto título y autor','He dado un ejemplo del libro','He hablado en el corro','He escuchado sin interrumpir','He dejado mi tarjeta en el mural','He apuntado una idea de otra persona']))
r1 += maestro(T1,
    'El alumnado comparte lo que le ha pasado al leer, con las cuatro preguntas básicas de Chambers: qué ha gustado, qué no, qué desconcierta y qué patrones o conexiones aparecen. Lo comparte de viva voz y en un mural.',
    '2 sesiones de 45 min','Individual, parejas y corro','4 hojas por alumno',
    ['4 hojas del reto por alumno','Un libro leído por cada alumno','Un mural o corcho','Un libro corto que hayas leído tú'],
    ['Elige un libro y rellena tus propias cuatro tarjetas.','Prepara el espacio para sentarse en corro.','Pon un título al mural: «Nuestra comunidad lectora».','Imprime y grapa las 4 hojas.'],
    ('Cómo conversar',['Todo comentario sirve, también «no me gustó».','En vez de «¿por qué?», di «dime más».','No corrijas la opinión ni busques la respuesta correcta.','Tú también eres lector: comparte una duda de verdad.']),
    [('Presenta el reto','10 min',1,'Pregunta: «¿Qué hacéis al salir del cine?». Cuenta una de tus tarjetas.','Escuchan y comentan.','No pidas resúmenes del argumento.'),
     ('Tarjetas (hoja 1)','20 min',1,'Lee las cuatro tarjetas y da un ejemplo de cada una.','Escriben o dibujan.','Si dejan una vacía, no pasa nada: se puede llenar en el corro.'),
     ('Preparar (hoja 2)','15 min',1,'Pide que elijan una tarjeta y busquen la parte del libro.','Escriben lo que van a contar.','Ayuda a encontrar el ejemplo, sin dictarlo.'),
     ('Ensayo (hoja 3)','15 min',2,'Muestra cómo se dice «dime más».','Ensayan por parejas y anotan cambios.','Se escucha primero; se marca después.'),
     ('Corro y mural (hoja 4)','30 min',2,'Modera con las cuatro preguntas y enlaza unas intervenciones con otras.','Comparten, escuchan y cuelgan su tarjeta.','Da tiempo de silencio antes de que contesten.')],
    [['1 Compartir','Cuenta algo suyo sobre la lectura.','Solo repite el título o calla.'],['2 Experiencia de lectura','Explica qué le pasó y pone un ejemplo.','Solo resume o dice «está bien».'],['3 Soportes diversos','Lo comparte de viva voz y en la tarjeta.','Solo consigue hacerlo de una forma.'],['4 Participando','Escucha y responde a lo que oye.','No sigue lo que dicen los demás.']],
    '«Me llamó la atención cuando la niña esconde la carta. No entiendo si tenía miedo o vergüenza. Me recuerda a cuando yo guardo un secreto».',
    ['Si no ha terminado un libro: puede hablar de la parte leída o de un cuento escuchado en clase.','Si le cuesta hablar en grupo: que lea su tarjeta o la cuente primero en parejas.','Si todos dicen lo mismo: pregunta quién vio algo distinto.'])

# ---------- RETO 2 ----------
T2 = 'Conversamos sobre un cuento'
r2 = pag(t(2,'1 de 4: Escucho y pienso'), T2, NF + intro(
    'Vamos a escuchar el mismo cuento y a descubrir qué ha visto cada persona del grupo.',
    'Escuchas el cuento, preparas tus ideas, conversas en grupo y escribís un mensaje para quien aún no lo conoce.',
    ['Que aportes tus ideas','Que recojas ideas de otras personas','Que digas «dime más»','Que compartáis el cuento fuera del grupo'],
    ['El cuento','Lápiz','Tu grupo'])
    + paso(1,'Justo después de escuchar','Escribe o dibuja rápido, antes de hablar.<br>Cuento: ______________________________________',
      cajas([('Mi primera impresión','Con tres palabras o un dibujo.'),('El momento que recuerdo','¿Qué pasaba?'),('Una duda para mi grupo','Algo que quieras preguntar.'),('Esto me suena','A otro cuento, una película o algo vivido.')])))
r2 += pag(t(2,'2 de 4: Conversamos en grupo'), T2, NF + paso(2,'Hablad por turnos y apuntad','Cada persona dice una idea. Escribe con pocas palabras lo que diga <b>tu grupo</b>, no solo lo tuyo.',
    '<div style="margin-top:9px">' + tabla([('De qué hablamos','28%'),('Lo que se ha dicho','72%')], [['<b>Nos ha gustado</b>',''],['<b>No nos ha gustado</b>',''],['<b>Tenemos dudas sobre</b>',''],['<b>Se repite o nos suena</b>','']], 150) + '</div>')
    + '<div class="card"><b>Si alguien dice algo corto, anímalo:</b> «Dime más» · «¿En qué parte lo has visto?» · «A mí me pasó distinto».</div>')
r2 += pag(t(2,'3 de 4: Miro cómo he participado'), T2, NF + paso(3,'Revisad por parejas','Tu compañero de grupo marca cómo has participado. Después cambiáis.',
    '<div style="margin-top:9px">' + tabla(REV, [['¿Has dicho al menos una idea?','','',''],['¿Has esperado tu turno?','','',''],['¿Has respondido a lo que dijo otra persona?','','',''],['¿Has hablado de una parte del cuento?','','','']], 52) + '</div>', False)
    + paso(3,'Lo que voy a cambiar','En la próxima conversación quiero…','<div class="renglones"></div>'))
r2 += pag(t(2,'4 de 4: Compartimos fuera del grupo'), T2, NF + paso(4,'Escribid un mensaje a otra clase o a casa',
    'Decid qué cuento es, de qué habéis hablado y qué duda os queda. <b>Sin contar el final.</b> Terminad con una pregunta para quien lo lea.','<div class="renglones"></div>')
    + '<div class="card"><b>Cómo lo vamos a compartir</b> (marca): ☐ cartel en el pasillo ☐ audio para otra clase ☐ nota para casa ☐ rincón de la biblioteca</div>'
    + antes(['Está el título y el autor','No contamos el final','Hay una idea del grupo','Hay una duda abierta','Termina con una pregunta','Hemos elegido cómo compartirlo']))
r2 += maestro(T2,
    'Todo el alumnado parte del mismo cuento. Cada grupo conversa con las cuatro preguntas básicas, recoge ideas ajenas y lleva la conversación fuera del grupo, a otra clase o a casa.',
    '2 sesiones de 45 min','Grupos de cuatro','4 hojas por alumno',
    ['Un cuento o álbum corto','4 hojas del reto por alumno','Material para cartel o grabadora de audio'],
    ['Lee el cuento antes y anota tus propias dudas.','Forma grupos de cuatro.','Decide a quién irá el mensaje.','Imprime y grapa las 4 hojas.'],
    ('Normas de la conversación',['Se habla por turnos y se escucha a quien habla.','Se puede no estar de acuerdo: «A mí me pasó distinto».','En vez de «¿por qué?», se dice «dime más».','Nadie tiene que adivinar lo que piensa el maestro.']),
    [('Leer en voz alta','10 min',1,'Lee sin interrumpir para preguntar.','Escuchan.','Deja unos segundos de silencio al terminar.'),
     ('Pensar (hoja 1)','10 min',1,'Pide que anoten antes de hablar.','Escriben o dibujan solos.','Primero piensa cada uno; así no manda la primera voz.'),
     ('Conversar (hoja 2)','25 min',1,'Pasa por los grupos y di «dime más».','Hablan por turnos y apuntan.','Si discuten, que busquen la parte en el cuento.'),
     ('Revisar (hoja 3)','15 min',2,'Explica la tabla con un ejemplo.','Revisan por parejas.','Se marca cómo participa, no si tiene razón.'),
     ('Compartir (hoja 4)','30 min',2,'Ayuda a elegir destinatario y soporte.','Escriben el mensaje y lo preparan.','Antes de enviar nada a casa o grabar, sigue las normas de tu centro; sin datos personales.')],
    [['4 Participando','Aporta y responde a las ideas de otras personas.','Habla sin escuchar o no habla.'],['5 Comunidades lectoras','Usa ideas del grupo para construir la suya.','Solo apunta lo propio.'],['6 Ámbito escolar o social','El mensaje anima a otra persona a hablar del cuento.','El mensaje solo resume.'],['3 Soportes diversos','Adapta el mensaje al soporte elegido.','No cambia nada según quién lo recibe.']],
    '«Hemos leído un cuento sobre un faro. Nos gustó el final de la tormenta, aunque a una parte del grupo le dio miedo. No sabemos quién encendió la luz. ¿Tú qué crees?».',
    ['Si el grupo se queda callado: saca una de las cuatro preguntas.','Si habla siempre la misma persona: repartid una ficha de turno.','Si alguien no quiere hablar: puede señalar su dibujo y que le pregunten.'])

# ---------- GUÍA GENERAL ----------
col = ['#C4A470','#8FCFAE','#8DBBD6','#F0CD5A','#F1EAD6','#C4A470']
piezas = [('Compartir','Cuenta a otras personas algo suyo sobre lo leído.'),('La experiencia de lectura','Lo que le ha pasado al leer, no solo el argumento.'),
          ('En soportes diversos','De viva voz, en papel, en audio o en pantalla.'),('Participando','Escucha, responde y aporta.'),
          ('En comunidades lectoras','Construye ideas con otros lectores.'),('En el ámbito escolar o social','En el aula, el centro o en casa.')]
g1 = (f'<div class="card borde"><b>Criterio 7.2 (tercer ciclo), literal.</b> «{CRIT}»</div>'
      '<div class="card"><h3>Qué es este criterio</h3>Pide que el alumnado hable de sus lecturas con otras personas. No basta con comprobar que ha leído: se observa cómo comparte lo que le ha pasado y cómo conversa. La propuesta usa las cuatro preguntas básicas de Aidan Chambers: qué ha gustado, qué no, qué desconcierta y qué patrones o conexiones aparecen.</div>'
      '<h3>Las piezas que se observan</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i+1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i,(a,b) in enumerate(piezas)) + '</div>'
      '<div class="tres"><div class="osc"><h3>1. Cuenta el reto</h3>Lee en voz alta el reto de la ficha.</div><div class="osc"><h3>2. Deja conversar</h3>Pensar, hablar, revisar y compartir.</div><div class="osc"><h3>3. Observa</h3>Mira las piezas y usa la rúbrica.</div></div>'
      f'<div class="dos"><div class="card" style="background:#C4A470"><h3>1 · {T1}</h3>Piezas 1 · 2 · 3 · 4</div><div class="card" style="background:#8FCFAE"><h3>2 · {T2}</h3>Piezas 3 · 4 · 5 · 6</div></div><p><i>{CRED}</i></p>')
rub = [('Compartir','1 · 2','Comparte si se le acompaña y pregunta a pregunta.','Comparte una idea breve cuando se le pide.','Comparte por sí mismo lo que ha pensado.','Comparte e invita a otros a hacerlo.'),
       ('Experiencia de lectura','1','Dice el título o repite lo oído.','Dice si le gustó, sin ejemplo.','Explica qué le pasó con un ejemplo del texto.','Relaciona ejemplos con otras lecturas o con su vida.'),
       ('Soportes diversos','1 · 2','Usa un soporte con mucha ayuda.','Se maneja en un soporte.','Comparte de al menos dos formas.','Adapta lo que cuenta al soporte y a quien lo recibe.'),
       ('Participando','1 · 2','Apenas escucha o interviene.','Interviene, pero sin enlazar con los demás.','Escucha y responde a lo que oye.','Ayuda a que otros amplíen sus ideas.'),
       ('Comunidad lectora','2','Solo atiende a su idea.','Recoge ideas si se le recuerda.','Usa ideas ajenas para construir la suya.','Compara miradas y abre nuevas preguntas.'),
       ('Escolar o social','2','No lleva la lectura fuera de su sitio.','Participa en el mensaje con ayuda.','Prepara algo para otra clase o para casa.','Propone cómo seguir la conversación con otros.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Pieza</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n,c in [('1 · Empiezo','#C4A470'),('2 · Avanzo','#F0CD5A'),('3 · Lo consigo','#8FCFAE'),('4 · Brillo','#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i,r in enumerate(rub,1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por pieza en cada reto y quédate con el que más se repite.</p>'
      '<div class="tres"><div class="card">Actividad: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Lengua · 6.º de primaria · Guía general', 'Hablar de lo que leemos', g1) + pag('Rúbrica', 'Rúbrica del criterio 7.2', g2)

docs = {'lengua-7-2-reto1-mis-cuatro-tarjetas': r1, 'lengua-7-2-reto2-conversamos-sobre-un-cuento': r2, 'lengua-7-2-guia-general': guia}
with sync_playwright() as p:
    nav = p.chromium.launch(**({'executable_path': '/opt/pw-browsers/chromium'} if pathlib.Path('/opt/pw-browsers/chromium').exists() else {})); pg = nav.new_page(viewport={'width':794,'height':1123})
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
