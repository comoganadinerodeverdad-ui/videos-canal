# -*- coding: utf-8 -*-
# Fichas de la competencia específica 3 (Lengua, tercer ciclo). Uso: python3 gen.py  (desde cualquier carpeta del repo)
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
ICO = '''<svg class="ico" viewBox="0 0 90 70"><path d="M8 8h54a8 8 0 0 1 8 8v24a8 8 0 0 1-8 8H34L18 62V48H8a8 8 0 0 1-6-8V16a8 8 0 0 1 6-8z" fill="#F1EAD6"/><circle cx="22" cy="28" r="4.5" fill="#2D3E36"/><circle cx="37" cy="28" r="4.5" fill="#2D3E36"/><circle cx="52" cy="28" r="4.5" fill="#2D3E36"/><circle cx="76" cy="14" r="11" fill="#F0CD5A"/></svg>'''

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
PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Competencia específica 3 · Decreto 66/2022 (Cantabria), BOC n.º 135</span>{NVIMG}</footer>'
CRED = 'Me inspiro en Montserrat Vilà i Santasusana (coord.), «El discurso oral formal». Aplicación a primaria: idea propia.'
CRIT = 'Producir textos orales y multimodales, con coherencia, claridad y registro adecuados, para expresar ideas, sentimientos y conceptos; construir conocimiento; establecer vínculos personales; y participar con autonomía y una actitud cooperativa y empática en interacciones orales variadas.'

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

def t(n, h): return f'Reto {n} · Expresión oral · Hoja {h}'

def linea(t): return f'<p style="margin-top:9px">{t}</p>'
def hueco(t, alto): return f'<div class="caja" style="flex:none;height:{alto}px;margin-top:8px">{t}</div>'


def maestro(titulo, deva, dur, agr, imp, material, previa, pasos, observar, ejemplo, nosale):
    normas = ['Nadie está obligado a hablar ante toda la clase: se puede empezar en pareja.','Se puede inventar lo que se cuenta; no hace falta hablar de la vida propia.','Se comenta lo que se ha hecho, nunca cómo es la persona.','Quedarse en blanco es normal: se mira el dibujo y se sigue.']
    p1 = (f'<div class="card borde"><b>De qué va.</b> {deva}</div><div class="tres"><div class="osc"><h3>Duración</h3>{dur}</div><div class="osc"><h3>Agrupamiento</h3>{agr}</div><div class="osc"><h3>Impresión</h3>{imp}</div></div>'
          f'<div class="dos"><div class="card"><h3>Material</h3><ul>{"".join(f"<li>{x}</li>" for x in material)}</ul></div><div class="card"><h3>Preparación previa</h3><ol>{"".join(f"<li>{x}</li>" for x in previa)}</ol></div></div>'
          f'<div class="card borde"><h3>Normas para hablar con confianza</h3><ul class="v">{"".join(f"<li>{x}</li>" for x in normas)}</ul></div><p><i>{CRED}</i></p>')
    p2 = ''.join(f'<div class="card"><div class="paso"><span class="num">{i}</span><div><h3>{n}<span class="pill">{m}</span><span class="pill">Sesión {s}</span></h3><b>Tú:</b> {tu}<br><b>El alumnado:</b> {al}<br><i><b>Ojo:</b> {ojo}</i></div></div></div>'
                 for i, (n, m, s, tu, al, ojo) in enumerate(pasos, 1))
    p3 = ('<h3>Qué observar en cada pieza</h3>' + tabla([('Pieza','24%'),('Nivel 3 (lo consigue) se ve así','40%'),('Necesita ayuda si…','36%')], observar)
          + f'<div class="dos"><div class="card"><h3>Ejemplo</h3>{ejemplo}</div><div class="card"><h3>Si algo no sale</h3><ul>{"".join(f"<li>{x}</li>" for x in nosale)}</ul></div></div>'
          + '<p><b>Anota el nivel de cada pieza en la rúbrica de la guía general. Hablar mucho no es una pieza: se observa cómo se entiende, a quién se dirige y cómo escucha.</b></p>')
    return (pag('Guía del maestro · 1 de 3: Preparación', f'Guía del maestro: {titulo}', p1)
            + pag('Guía del maestro · 2 de 3: Paso a paso', titulo, p2)
            + pag('Guía del maestro · 3 de 3: Qué observar y cómo ayudar', titulo, p3))
def dibujos(rotulos, alto=170):
    return '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;margin-top:8px">' + ''.join(f'<div class="caja" style="height:{alto}px">{a}<small>{b}</small></div>' for a,b in rotulos) + '</div>'
REV = [('Mira y marca','38%'),('Sí','8%'),('A mejorar','13%'),('Lo que dice mi compañero','41%')]
def revision(filas, ins):
    return paso(3,'Revísalo con un compañero', ins, mt(tabla(REV, [[f,'','',''] for f in filas], 52)), False) + paso(3,'Lo que voy a cambiar','Elige una sola cosa y escribe cómo la vas a hacer.', RENG)

# RETO 1
T1 = 'Un minuto, tres dibujos'
r1 = pag(t(1,'1 de 4: Elijo qué voy a enseñar'), T1, NF + intro(
    'Tienes <b>un minuto</b> para enseñar a alguien algo que sabes hacer: un juego, una receta sencilla, un truco, cómo cuidar una planta…',
    'Lo preparas con tres dibujos, sin texto para leer. Ensayas, mejoras una cosa y lo cuentas.',
    ['Que se entienda el orden','Que hables para quien escucha','Que expliques las palabras difíciles','Que respondas preguntas'],
    ['Lápiz y colores','Un reloj','Un compañero'])
    + paso(1,'Antes de dibujar, decido','Completa las cuatro cajas.', cajas([('¿Qué voy a enseñar?',''),('¿Quién me va a escuchar?',''),('¿Qué quiero que aprenda?',''),('Una palabra difícil y cómo la explico','')])))
r1 += pag(t(1,'2 de 4: Mis tres dibujos y el ensayo'), T1, NF
    + paso(2,'Dibuja tu explicación','Un dibujo por idea. Debajo, como mucho <b>una palabra</b>.', dibujos([('Primero',''),('Después',''),('Al final','')], 230), False)
    + paso(2,'Piensa cómo empiezas y cómo acabas','Escribe solo la primera frase y la última.', '<div class="caja" style="margin-top:8px">Empiezo diciendo…</div><div class="caja" style="margin-top:8px">Acabo diciendo…</div>')
    + '<div class="card borde"><b>Ensayo en voz alta.</b> He tardado ______ segundos. Me he parado en el dibujo número ______ .</div>')
r1 += pag(t(1,'3 de 4: Reviso con un compañero'), T1, NF + revision(['¿Se entiende qué va primero y qué después?','¿Usa palabras que entiende quien escucha?','¿Mira a quien escucha y no solo al papel?','¿Se oye bien y sin correr?'],'Cuéntaselo a tu compañero. Él escucha todo el minuto y después marca.'))
r1 += pag(t(1,'4 de 4: Lo cuento de verdad'), T1, NF
    + paso(4,'Cuéntalo y deja que pregunten','Lleva tus dibujos. Al terminar di: «¿Alguna pregunta?».', crece=False)
    + '<div class="card crece"><h3>Me han preguntado…</h3>' + RENG + '</div><div class="card crece"><h3>He contestado…</h3>' + RENG + '</div>'
    + '<div class="card crece"><h3>Esta vez me ha salido mejor…</h3>' + RENG + '</div>'
    + antes(['He dibujado tres ideas','He ensayado en voz alta','He mejorado una cosa','He mirado a quien escuchaba','He respondido una pregunta','He dicho qué he mejorado']))
r1 += maestro(T1, 'Una explicación oral corta con apoyo de tres dibujos. Al no haber texto para leer, el alumnado tiene que decirlo con sus palabras.',
    '2 sesiones de 45 min','Individual y parejas','4 hojas por alumno', ['4 hojas del reto por alumno','Lápices de colores','Un reloj o cronómetro'],
    ['Prepara tu propio minuto para modelarlo.','Forma parejas.','Imprime y grapa las 4 hojas.'],
    [('Modela','10 min',1,'Cuenta tu minuto con tres dibujos y deja un fallo a propósito.','Dicen qué se ha entendido y qué no.','El ejemplo no tiene que ser perfecto.'),
     ('Decidir y dibujar (hojas 1 y 2)','30 min',1,'Pregunta: «¿Quién te va a escuchar?».','Eligen y dibujan.','Si escriben párrafos, que los cambien por una palabra.'),
     ('Ensayar y revisar (hoja 3)','20 min',2,'Cronometra por parejas.','Ensayan, escuchan y marcan.','Una sola cosa para mejorar.'),
     ('Contar (hoja 4)','25 min',2,'Organiza grupos pequeños.','Cuentan, preguntan y responden.','No hace falta que hablen ante toda la clase.')],
    [['2 Coherencia y claridad','Sigue un orden y se entiende.','Salta de una idea a otra.'],['4 Construir conocimiento','Quien escucha aprende algo concreto.','Nombra el tema, pero no explica cómo.'],['5 Crear vínculos','Mira y se dirige a quien escucha.','Habla mirando al suelo o al papel.']],
    '«Os voy a enseñar a hacer un barco de papel. Primero se dobla la hoja por la mitad… Y al final se abre por abajo. ¿Alguna pregunta?»',
    ['Si se bloquea: que señale el dibujo y diga solo qué ve.','Si va muy rápido: una pausa al cambiar de dibujo.','Si da mucho apuro: que empiece con una sola persona.'])

# RETO 2
T2 = 'Mismo mensaje, dos oyentes'
r2 = pag(t(2,'1 de 4: Mi mensaje'), T2, NF + intro(
    'Quieres proponer un <b>rincón de juegos de mesa</b> para los días de lluvia. Se lo vas a contar a un compañero y después a la directora del cole.',
    'El mensaje es el mismo. Cambia cómo lo dices según quién escucha.',
    ['Que el mensaje se entienda','Que cambies el tono y las palabras','Que des una razón','Que escuches la respuesta'],
    ['Lápiz','Un compañero que haga de oyente'])
    + paso(1,'Primero, las ideas','Escríbelas con pocas palabras.', cajas([('¿Qué propongo?',''),('¿Por qué es buena idea?',''),('¿Qué necesito?',''),('¿Qué pueden preguntarme?','')])))
r2 += pag(t(2,'2 de 4: Dos maneras de decirlo'), T2, NF + paso(2,'Prepara las dos versiones','Escribe cómo lo dirías a cada persona.',
    mt(tabla([('Parte','18%'),('A un compañero','41%'),('A la directora','41%')], [['Saludo','',''],['Lo que propongo','',''],['La razón','',''],['Lo que pido','',''],['Despedida','','']], 96)), False)
    + '<div class="card crece"><b>Lo que más ha cambiado es…</b>' + RENG + '</div>')
r2 += pag(t(2,'3 de 4: Lo represento y lo reviso'), T2, NF + revision(['¿Se entiende lo que propone en las dos versiones?','¿Saluda y se despide según quién escucha?','¿Da al menos una razón?','¿Escucha y contesta sin interrumpir?'],'Tu compañero hace primero de amigo y después de directora. Luego marca.'))
r2 += pag(t(2,'4 de 4: Un tercer oyente'), T2, NF
    + paso(4,'Ahora se lo cuentas a alguien de 1.º','Cambia las palabras difíciles y haz las frases más cortas.', '<div class="caja" style="margin-top:8px;min-height:150px">Así se lo digo (puedo dibujar)</div>', False)
    + '<div class="card crece"><h3>Una palabra que he cambiado y por qué</h3>' + RENG + '</div>'
    + '<div class="card crece"><h3>Antes hablaba… y ahora me fijo en…</h3>' + RENG + '</div>'
    + antes(['He escrito mis ideas','He preparado dos versiones','He representado las dos','He escuchado la respuesta','He adaptado el mensaje','He explicado qué he cambiado']))
r2 += maestro(T2, 'El mismo mensaje contado a dos personas distintas, para trabajar el registro con una situación que se entiende enseguida.',
    '2 sesiones de 45 min','Parejas','4 hojas por alumno', ['4 hojas del reto por alumno','Dos carteles: «compañero» y «directora»'],
    ['Representa tú las dos versiones de otro mensaje.','Forma parejas.','Imprime y grapa las 4 hojas.'],
    [('Dos saludos','10 min',1,'Saluda como a un amigo y como en una reunión. Pregunta qué cambia.','Comparan.','No es «hablar bien o mal»: es adaptarse.'),
     ('Ideas y versiones (hojas 1 y 2)','35 min',1,'Pregunta: «¿Se lo dirías así a la directora?».','Escriben las dos versiones.','Frases cortas, no un discurso.'),
     ('Representar (hoja 3)','25 min',2,'Reparte los carteles.','Representan, escuchan y marcan.','Que no lean: que miren y lo digan.'),
     ('Tercer oyente (hoja 4)','20 min',2,'Pregunta: «¿Lo entendería alguien de 1.º?».','Adaptan el mensaje.','Valora los ejemplos y las frases cortas.')],
    [['2 Registro','Cambia saludo, palabras y tono según el oyente.','Lo dice igual a las tres personas.'],['3 Ideas','Da una razón unida a la propuesta.','Solo dice que le gustaría.'],['6 Cooperación y empatía','Escucha la respuesta y contesta a ella.','Interrumpe o repite lo mismo.']],
    'A un compañero: «¿Ponemos juegos para cuando llueva?». A la directora: «Buenos días. Queríamos proponerle un rincón de juegos para los días de lluvia».',
    ['Si no ve diferencias: represéntalas exageradas.','Si lee: dobla la hoja y deja solo las ideas.','Si le cuesta: dale el inicio de la frase.'])

# RETO 3
T3 = 'La pregunta que tira del hilo'
r3 = pag(t(3,'1 de 4: Preparo algo que contar'), T3, NF + intro(
    'En grupos de tres, una persona cuenta, otra pregunta y otra observa. La pregunta tiene que salir de <b>lo que acaba de oír</b>.',
    'Cuentas, preguntas y observas. Después se cambian los papeles.',
    ['Que esperes tu turno','Que preguntes sobre lo que has oído','Que mires a quien habla','Que cuentes lo que has aprendido'],
    ['Lápiz','Dos compañeros'])
    + paso(1,'Algo que me gusta, que me pasó o que me invento','Tú eliges. Dibuja o escribe solo pistas.', dibujos([('Qué es',''),('Qué ocurre',''),('Cómo me siento','o cómo se siente mi personaje')], 430)))
r3 += pag(t(3,'2 de 4: Preguntas que tiran del hilo'), T3, NF + paso(2,'Escucha primero, pregunta después','Cuando te toque preguntar, completa estas frases con lo que has oído.',
    mt(tabla([('Empieza así','36%'),('Mi pregunta','64%')], [['Has dicho que… ¿cómo…?',''],['¿Qué pasó justo después de…?',''],['¿Qué sentiste cuando…?',''],['No he entendido… ¿me lo explicas?','']], 100)), False)
    + '<div class="card crece"><b>Te he entendido así</b> (repítelo con tus palabras antes de preguntar).' + RENG + '</div>')
r3 += pag(t(3,'3 de 4: Soy quien observa'), T3, NF + paso(3,'Observa la conversación','Marca cada vez que lo veas. Después cuenta a tu grupo una cosa que ha ido bien.',
    mt(tabla([('Lo que veo','40%'),('Turno 1','20%'),('Turno 2','20%'),('Turno 3','20%')], [['Espera a que termine de hablar','','',''],['Pregunta sobre lo que ha oído','','',''],['Mira a quien habla','','',''],['Contesta a la pregunta que le hacen','','','']], 66)), False)
    + paso(3,'Una cosa que ha ido bien y una para probar','Habla de lo que se ha hecho, no de cómo es la persona.', RENG))
r3 += pag(t(3,'4 de 4: Lo que me llevo'), T3, NF
    + paso(4,'Cierra la conversación','Piensa en lo que habéis hablado.', crece=False)
    + '<div class="card crece"><h3>He aprendido de mi compañero que…</h3>' + RENG + '</div>'
    + '<div class="card crece"><h3>La mejor pregunta que he oído fue…</h3>' + RENG + '</div>'
    + '<div class="card crece"><h3>En la próxima conversación voy a…</h3>' + RENG + '</div>'
    + antes(['He contado algo','He esperado mi turno','He preguntado sobre lo oído','He observado sin interrumpir','He dicho algo que ha ido bien','He elegido qué mejorar']))
r3 += maestro(T3, 'Conversación en tríos con papeles que rotan. Trabaja escuchar, preguntar y responder, no solo exponer.',
    '2 sesiones de 45 min','Grupos de tres','4 hojas por alumno', ['4 hojas del reto por alumno','Una tarjeta por papel: cuenta, pregunta, observa'],
    ['Prepara una anécdota inventada para modelar.','Forma los tríos.','Imprime y grapa las 4 hojas.'],
    [('Modela','10 min',1,'Cuenta algo y pide preguntas. Compara una que sigue el hilo y otra que no.','Distinguen las dos.','«¿Te gustó?» cierra; «¿qué pasó después?» abre.'),
     ('Preparar (hojas 1 y 2)','25 min',1,'Recuerda que se puede inventar.','Preparan pistas y leen los inicios.','Nadie tiene que contar nada personal.'),
     ('Conversar y observar (hojas 2 y 3)','35 min',2,'Marca turnos de 5 minutos.','Rotan los tres papeles.','Quien observa no interviene.'),
     ('Cierre (hoja 4)','15 min',2,'Recoge buenas preguntas en la pizarra.','Escriben qué se llevan.','Guarda la lista para otras conversaciones.')],
    [['5 Crear vínculos','Se interesa por lo que cuenta el otro.','Espera su turno para hablar de lo suyo.'],['6 Cooperación y empatía','Pregunta sobre lo oído y respeta turnos.','Interrumpe o cambia de tema.'],['1 Texto oral','Contesta con frases completas y ejemplos.','Contesta solo sí o no.']],
    '«Has dicho que el perro del cuento se escondió. ¿Cómo lo encontraron?»',
    ['Si no salen preguntas: que repita primero lo que ha oído.','Si solo habla uno: una ficha por turno.','Si hay risas que molestan: parar y repasar las normas.'])

# GUÍA GENERAL
col = ['#C4A470','#8FCFAE','#8DBBD6','#F0CD5A','#F1EAD6','#C4A470']
piezas = [('Textos orales y multimodales','Habla y se apoya en dibujos, gestos o imágenes.'),('Coherencia, claridad y registro','Se entiende el orden y adapta cómo habla.'),
          ('Expresar ideas y sentimientos','Dice qué piensa o qué se siente y por qué.'),('Construir conocimiento','Explica algo que el oyente aprende.'),
          ('Crear vínculos','Se dirige a quien escucha y se interesa.'),('Autonomía, cooperación y empatía','Participa, espera turno y responde a lo que oye.')]
g1 = (f'<div class="card borde"><b>Competencia específica 3 de Lengua, literal.</b> «{CRIT}»</div>'
      '<div class="card"><h3>Qué pide</h3>No es solo exponer un trabajo: también conversar. Hablar en público y en grupo se enseña, se ensaya y se mejora una cosa cada vez.</div>'
      '<h3>Las piezas que se observan</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i+1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i,(a,b) in enumerate(piezas)) + '</div>'
      '<div class="tres"><div class="osc"><h3>1. Modela</h3>Habla tú primero.</div><div class="osc"><h3>2. Deja ensayar</h3>En pareja antes que en grupo.</div><div class="osc"><h3>3. Observa</h3>Mira las piezas y usa la rúbrica.</div></div>'
      f'<div class="tres"><div class="card" style="background:#C4A470"><h3>1 · {T1}</h3>Piezas 1 · 2 · 4 · 5</div><div class="card" style="background:#8FCFAE"><h3>2 · {T2}</h3>Piezas 2 · 3 · 6</div><div class="card" style="background:#8DBBD6"><h3>3 · La pregunta</h3>Piezas 1 · 5 · 6</div></div><p><i>{CRED}</i></p>')
rub = [('Texto oral y multimodal','1 · 3','Dice palabras sueltas.','Cuenta con ayuda.','Cuenta con frases completas y se apoya en un dibujo o gesto.','Combina voz, gesto e imagen para que se entienda mejor.'),
       ('Claridad y registro','1 · 2','Cuesta seguirle.','Sigue un orden con ayuda.','Se entiende y adapta cómo habla a quien escucha.','Corrige sobre la marcha si ve que no se entiende.'),
       ('Ideas y sentimientos','2','No dice qué piensa.','Dice su idea sin razón.','Dice su idea o sentimiento y por qué.','Añade ejemplos que ayudan a entenderlo.'),
       ('Conocimiento','1','Solo nombra el tema.','Da algún dato suelto.','Explica algo que el oyente aprende.','Resuelve dudas con ejemplos nuevos.'),
       ('Vínculos','1 · 3','No mira a quien escucha.','Mira de vez en cuando.','Se dirige a quien escucha y se interesa.','Anima a participar a quien habla menos.'),
       ('Cooperación y empatía','2 · 3','Interrumpe o no participa.','Participa si se le pregunta.','Espera turno y responde a lo que oye.','Enlaza lo que dicen varias personas.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Pieza</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n,c in [('1 · Empiezo','#C4A470'),('2 · Avanzo','#F0CD5A'),('3 · Lo consigo','#8FCFAE'),('4 · Brillo','#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:100px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i,r in enumerate(rub,1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por pieza en cada reto y quédate con el que más se repite.</p>'
      '<div class="tres"><div class="card">Actividad: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Lengua · 5.º y 6.º de primaria · Guía general', 'Hablar también se enseña', g1) + pag('Rúbrica', 'Rúbrica de la competencia 3', g2)

docs = {'lengua-ce3-reto1-un-minuto-tres-dibujos': r1, 'lengua-ce3-reto2-mismo-mensaje-dos-oyentes': r2, 'lengua-ce3-reto3-la-pregunta-que-tira-del-hilo': r3, 'lengua-ce3-guia-general': guia}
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
