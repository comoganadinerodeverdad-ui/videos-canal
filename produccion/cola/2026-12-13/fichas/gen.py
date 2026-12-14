# -*- coding: utf-8 -*-
# Fichas del criterio 2.1 (Matemáticas, tercer ciclo). Uso: python3 gen.py  (desde cualquier carpeta del repo)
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
.renglones{flex:1;margin-top:8px;min-height:60px;}
table{width:100%;border-collapse:collapse;background:#fff;font-size:12px}th{background:#C4A470;text-align:left}th,td{border:1.5px solid #1B261F;padding:6px 8px;vertical-align:top}
.antes{background:#2D3E36;color:#F1EAD6;border-radius:12px;padding:10px 16px;display:grid;grid-template-columns:130px 1fr 1fr;gap:4px 12px;font-size:12px}
.antes h3{color:#F0CD5A;grid-row:span 3}.antes span:before{content:"☐ ";font-size:15px}
.osc{background:#2D3E36;color:#F1EAD6;border-radius:12px;padding:9px 13px}.osc h3{color:#F0CD5A;font-size:14px}
.pill{background:#2D3E36;color:#fff;border-radius:10px;font-size:10px;padding:1px 9px;margin-left:6px;font-family:'Pop'}
'''

NVIMG = f'<img src="data:image/png;base64,{b64(REPO/"produccion"/"assets"/"logo_nv.png")}" style="width:30px;height:30px">'
PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Criterio: Decreto 66/2022 (Cantabria), BOC n.º 135</span>{NVIMG}</footer>'
CRED = 'Actividades: idea propia.'
CRIT = 'Seleccionar entre diferentes estrategias para resolver un problema, justificando la elección.'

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
    normas = ['Ninguna estrategia es «la buena»: se compara cuál ayuda más en cada problema.','Antes de dar una pista, pregunta: «¿Qué camino has elegido y por qué?».','Los intentos no se borran: se rodean.','Se puede dibujar, usar material o calcular.']
    p1 = (f'<div class="card borde"><b>De qué va.</b> {deva}</div><div class="tres"><div class="osc"><h3>Duración</h3>{dur}</div><div class="osc"><h3>Agrupamiento</h3>{agr}</div><div class="osc"><h3>Impresión</h3>{imp}</div></div>'
          f'<div class="dos"><div class="card"><h3>Material</h3><ul>{"".join(f"<li>{x}</li>" for x in material)}</ul></div><div class="card"><h3>Preparación previa</h3><ol>{"".join(f"<li>{x}</li>" for x in previa)}</ol></div></div>'
          f'<div class="card borde"><h3>Cómo tratamos las estrategias</h3><ul class="v">{"".join(f"<li>{x}</li>" for x in normas)}</ul></div><p><i>{CRED}</i></p>')
    p2 = ''.join(f'<div class="card"><div class="paso"><span class="num">{i}</span><div><h3>{n}<span class="pill">{m}</span><span class="pill">Sesión {s}</span></h3><b>Tú:</b> {tu}<br><b>El alumnado:</b> {al}<br><i><b>Ojo:</b> {ojo}</i></div></div></div>'
                 for i, (n, m, s, tu, al, ojo) in enumerate(pasos, 1))
    p3 = ('<h3>Qué observar en cada pieza</h3>' + tabla([('Pieza','24%'),('Nivel 3 (lo consigue) se ve así','40%'),('Necesita ayuda si…','36%')], observar)
          + f'<div class="dos"><div class="card"><h3>Soluciones y ejemplo</h3>{ejemplo}</div><div class="card"><h3>Si algo no sale</h3><ul>{"".join(f"<li>{x}</li>" for x in nosale)}</ul></div></div>'
          + '<p><b>Anota el nivel de cada pieza en la rúbrica de la guía general. Acertar no basta: se observa qué camino elige y cómo explica por qué.</b></p>')
    return (pag('Guía del maestro · 1 de 3: Preparación', f'Guía del maestro: {titulo}', p1)
            + pag('Guía del maestro · 2 de 3: Paso a paso', titulo, p2)
            + pag('Guía del maestro · 3 de 3: Qué observar y cómo ayudar', titulo, p3))
def t(n, h): return f'Reto {n} · Resolución de problemas · Hoja {h}'

# ---------- CONTENIDO 2.1 ----------
V, A, M, Z = '#2D3E36', '#F0CD5A', '#8FCFAE', '#8DBBD6'
def svg(w,h,d,alto): return f'<svg viewBox="0 0 {w} {h}" style="display:block;height:{alto}px;max-width:100%;margin:8px auto 0">{d}</svg>'
def circulos(n,r=40): return svg(n*100,100,''.join(f'<circle cx="{50+i*100}" cy="50" r="{r}" fill="#fff" stroke="{V}" stroke-width="3"/><circle cx="{50+i*100}" cy="50" r="{r-7}" fill="none" stroke="{A}" stroke-width="3"/>' for i in range(n)),96)
NINOS = svg(480,44,''.join(f'<circle cx="{30+i*60}" cy="13" r="10" fill="{[Z,M,A,"#C4A470"][i%4]}" stroke="{V}" stroke-width="2"/><path d="M{14+i*60} 42q16 -30 32 0z" fill="{[Z,M,A,"#C4A470"][i%4]}" stroke="{V}" stroke-width="2"/>' for i in range(8)),42)
def linea(t): return f'<p style="margin-top:9px">{t}</p>'
def caja(t, alto=None): return f'<div class="caja" style="margin-top:8px{";flex:none;height:%dpx"%alto if alto else ""}">{t}</div>'
ELIJO = '<div class="tres" style="margin-top:8px">' + ''.join(f'<div class="caja" style="flex:none">☐ {x}</div>' for x in ['Dibujo','Operación','Regletas o tiras','Tabla','Esquema','Otra: ______']) + '</div>'
def t(n,h): return f'Reto {n} · Resolución de problemas · Hoja {h}'

T1='Pizzas para repartir'
r1 = pag(t(1,'1 de 4: Elijo mi camino'),T1, NF + intro(
    'Hay <b>5 pizzas</b> iguales para <b>8 amigos</b>. Todos comen lo mismo y no sobra nada. ¿Cuánta pizza le toca a cada uno?',
    'Eliges una estrategia, resuelves y explicas por qué la has elegido.',
    ['Que elijas tú el camino','Que todos reciban lo mismo','Que digas por qué lo has elegido','Que compruebes el reparto'],
    ['Lápiz y colores','Folios o tiras de papel','Un compañero'])
    + paso(1,'Antes de resolver, elijo','Marca una.', circulos(5)+NINOS+ELIJO+linea('La elijo porque _______________________________________________')+RENG))
r1 += pag(t(1,'2 de 4: Lo reparto'),T1, NF + paso(2,'Resuélvelo a tu manera','Reparte las cinco pizzas. Se tiene que ver qué trozos son de cada amigo.', circulos(5)+caja('Mi camino (dibujo, números o material)'))
    + '<div class="card borde">A cada uno le toca ______ de pizza. Lo compruebo: 8 partes como esa suman ______ pizzas.</div>'
    + '<div class="card"><h3>Lo explico</h3>«Elegí ______________ porque ______________________________».<div class="renglones" style="flex:none;height:100px"></div></div>')
r1 += pag(t(1,'3 de 4: Reviso con un compañero'),T1, NF + revision(['¿Se ve qué estrategia ha elegido?','¿Los 8 reciben lo mismo y no sobra pizza?','¿Explica por qué eligió ese camino?','¿Se entiende sin que te lo cuente?'],'Enséñale tu reparto. Tu compañero escucha y marca.'))
r1 += pag(t(1,'4 de 4: Otro reparto'),T1, NF + paso(4,'Ahora elige otra vez','Puedes repetir estrategia o cambiar. Explica tu decisión.', crece=False)
    + '<div class="card crece"><b>A.</b> 3 pizzas para 4 amigos.'+caja('Mi estrategia y mis pasos')+linea('Elegí ______________ porque ______________________ .')+'</div>'
    + '<div class="card crece"><b>B.</b> 6 bocadillos para 4 amigos.'+caja('Mi estrategia y mis pasos')+linea('Elegí ______________ porque ______________________ .')+'</div>'
    + antes(['He elegido antes de resolver','He repartido a partes iguales','He comprobado el resultado','He explicado mi elección','He probado otro reparto','He escuchado a mi compañero']))
r1 += maestro(T1,'Un reparto que no sale exacto en pizzas enteras. Admite dibujo, material, fracciones o división, y por eso obliga a elegir un camino y a explicarlo.',
    '2 sesiones de 45 min','Individual y parejas','4 hojas por alumno',['4 hojas del reto por alumno','Círculos o folios para doblar','Regletas o tiras de papel'],
    ['Resuélvelo tú de tres formas distintas.','Ten el material a la vista, sin imponerlo.','Imprime y grapa las 4 hojas.'],
    [('Presenta y elige (hoja 1)','15 min',1,'Lee el problema y pregunta qué dos condiciones hay.','Marcan una estrategia y dicen por qué.','No enseñes antes «cómo se hace».'),
     ('Resolver (hoja 2)','30 min',1,'Pregunta: «¿Cómo sabes que todos tienen lo mismo?».','Reparten y explican.','Se puede cambiar de camino sin borrar.'),
     ('Revisar (hoja 3)','15 min',2,'Modela cómo marcar la tabla.','Se explican por parejas.','Se revisa la explicación, no a la persona.'),
     ('Otro reparto (hoja 4)','30 min',2,'Muestra dos caminos distintos en la pizarra.','Eligen de nuevo y justifican.','Vale cambiar de estrategia con los números.')],
    [['1 Seleccionar','Elige antes de resolver.','Espera a que se le diga qué hacer.'],['2 Estrategias','Conoce más de un camino.','Usa siempre el mismo sin pensarlo.'],['4 Justificar','Dice por qué le sirve ese camino.','Dice «porque sí» o «porque es fácil».']],
    'Pizzas: <b>5/8</b> (por ejemplo, 1/2 + 1/8).<br>A: <b>3/4</b>. B: <b>1 y 1/2</b> bocadillos.',
    ['Si no sabe empezar: repartir primero medias pizzas.','Si parte en trozos desiguales: doblar folios en ocho.','Si acaba pronto: buscar otra forma de dar 5/8.'])

T2='Dos caminos, un mismo resultado'
TICKET = svg(360,100,''.join(f'<rect x="{10+i*62}" y="12" width="50" height="72" rx="6" fill="{Z}" stroke="{V}" stroke-width="3"/><path d="M{20+i*62} 30h30M{20+i*62} 44h30" stroke="{V}" stroke-width="3"/><text x="{35+i*62}" y="72" font-family="Pop" font-size="13" font-weight="700" text-anchor="middle" fill="{V}">2,50 €</text>' for i in range(3))+f'<rect x="220" y="24" width="120" height="18" rx="6" fill="{A}" stroke="{V}" stroke-width="3"/><text x="280" y="70" font-family="Pop" font-size="13" font-weight="700" text-anchor="middle" fill="{V}">1,20 €</text>',100)
PROB = 'Compras <b>3 cuadernos de 2,50 €</b> y <b>un boli de 1,20 €</b>. Pagas con <b>10 €</b>. ¿Cuánto te devuelven?'
r2 = pag(t(2,'1 de 4: Primer camino'),T2, NF + intro(PROB,'Lo resuelves de una forma, después de otra distinta y decides cuál prefieres.',
    ['Que los dos caminos sean distintos','Que los dos lleguen al mismo resultado','Que expliques cuál prefieres y por qué','Que compruebes la vuelta'],
    ['Lápiz','Monedas de juguete','Un compañero'])
    + paso(1,'Resuélvelo de una forma','Elige: dibujo, monedas, operación, tabla…', TICKET+caja('Camino 1')+linea('He usado ______________ . Me devuelven ______ €.')))
r2 += pag(t(2,'2 de 4: Segundo camino'),T2, NF + paso(2,'Ahora de otra forma distinta','No vale repetir las mismas operaciones en otro orden sin pensar: busca otra manera de verlo.', caja('Camino 2')+linea('He usado ______________ . Me devuelven ______ €.'))
    + '<div class="card borde"><h3>Decido</h3>Prefiero el camino ___ porque ______________________________________________<div class="renglones" style="flex:none;height:100px"></div></div>')
r2 += pag(t(2,'3 de 4: Reviso con un compañero'),T2, NF + revision(['¿Los dos caminos son distintos?','¿Los dos dan el mismo resultado?','¿Las monedas o los números cuadran?','¿La razón de su preferencia se entiende?'],'Enséñale tus dos caminos. Tu compañero marca.'))
r2 += pag(t(2,'4 de 4: Elijo para otra compra'),T2, NF + paso(4,'Una compra nueva','Compras <b>4 zumos de 0,80 €</b> y <b>un bocadillo de 2,30 €</b>. Pagas con 10 €. ¿Qué camino eliges ahora? Decide antes de calcular.', linea('Elijo ______________ porque ______________________ .')+caja('Mis pasos')+linea('Me devuelven ______ €.'), True)
    + '<div class="card"><h3>★ Invento una compra</h3>Escribe una en la que te ayude más el dibujo que la operación, o al revés.<div class="renglones" style="flex:none;height:100px"></div></div>'
    + antes(['He usado dos caminos','Coinciden los resultados','He dicho cuál prefiero','He explicado por qué','He elegido antes de calcular','He inventado mi compra']))
r2 += maestro(T2,'Una compra de dos pasos que se puede resolver de varias formas. Lo importante no es llegar antes, sino comparar los caminos y justificar cuál conviene.',
    '2 sesiones de 45 min','Individual y parejas','4 hojas por alumno',['4 hojas del reto por alumno','Monedas y billetes de juguete'],
    ['Resuélvelo tú de dos formas.','Prepara las monedas por parejas.','Imprime y grapa las 4 hojas.'],
    [('Primer camino (hoja 1)','20 min',1,'Lee el problema y deja elegir.','Resuelven a su manera.','No corrijas todavía.'),
     ('Segundo camino (hoja 2)','25 min',1,'Pregunta: «¿Cómo lo haría alguien sin escribir operaciones?».','Buscan otra forma y comparan.','Contar hacia delante desde 8,70 es un camino válido.'),
     ('Revisar (hoja 3)','15 min',2,'Muestra dos caminos inventados.','Revisan por parejas.','Valora que sean distintos.'),
     ('Compra nueva (hoja 4)','30 min',2,'Pide decidir antes de calcular.','Eligen, resuelven e inventan.','La razón puede cambiar con los números.')],
    [['1 Seleccionar','Decide con qué empezar.','Espera un modelo para copiar.'],['2 Estrategias','Los dos caminos son distintos.','Repite las mismas cuentas.'],['4 Justificar','Compara y da una razón ligada al problema.','Elige sin explicar.']],
    'Cuadernos: 7,50 €. Total: 8,70 €. Vuelta: <b>1,30 €</b> (o 10 − 2,50 − 2,50 − 2,50 − 1,20).<br>Compra nueva: 3,20 + 2,30 = 5,50 €; vuelta <b>4,50 €</b>.',
    ['Si no maneja decimales: usar monedas o céntimos.','Si no ve otro camino: probar a contar hacia delante.','Si acaba pronto: estimar antes de calcular.'])

col=['#8DBBD6','#C4A470','#F0CD5A','#8FCFAE']
piezas=[('Seleccionar','Elige el alumno, no el maestro.'),('Diferentes estrategias','Conoce varios caminos.'),('Un problema','De verdad, no de rutina.'),('Justificar la elección','Explica el porqué.')]
g1=(f'<div class="card borde"><b>Criterio 2.1 (tercer ciclo), literal.</b> «{CRIT}»</div>'
    '<div class="card"><h3>Qué es este criterio</h3>No pide solo el resultado. Pide que el alumnado conozca varios caminos, elija uno con sentido y explique por qué.</div>'
    '<h3>Las piezas que se observan</h3><div class="dos">'+''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i+1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i,(a,b) in enumerate(piezas))+'</div>'
    '<div class="card"><h3>Caminos que puedes ofrecer</h3>Dibujo · tabla · operación · ensayo y error · esquema · regletas · estimar · probar con uno más fácil.</div>'
    '<div class="tres"><div class="osc"><h3>1. Cuenta el reto</h3>Lee el problema sin decir cómo resolverlo.</div><div class="osc"><h3>2. Deja elegir</h3>Que decidan antes de calcular.</div><div class="osc"><h3>3. Observa</h3>Mira las piezas y usa la rúbrica.</div></div>'
    f'<div class="dos"><div class="card" style="background:#C4A470"><h3>1 · {T1}</h3>Piezas 1 · 2 · 3 · 4</div><div class="card" style="background:#8FCFAE"><h3>2 · {T2}</h3>Piezas 1 · 2 · 4</div></div><p><i>{CRED}</i></p>')
rub=[('Seleccionar','1 · 2','Espera a que le digan qué hacer.','Elige cuando se le dan opciones.','Elige por sí mismo antes de resolver.','Cambia de camino cuando ve que no le sirve.'),
     ('Estrategias','1 · 2','Usa un solo camino.','Usa otro con ayuda.','Usa caminos distintos.','Compara cuál conviene según el problema.'),
     ('Problema','1','No identifica qué se pregunta.','Lo entiende con ayuda.','Usa los datos y condiciones.','Inventa un problema parecido.'),
     ('Justificar','1 · 2','No explica.','Dice «porque es fácil».','Da una razón ligada al problema.','Explica también por qué no eligió otro.')]
th='<tr><th style="width:19%;background:#2D3E36;color:#fff">Pieza</th>'+''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n,c in [('1 · Empiezo','#C4A470'),('2 · Avanzo','#F0CD5A'),('3 · Lo consigo','#8FCFAE'),('4 · Brillo','#8DBBD6')])+'</tr>'
tr=''.join(f'<tr style="height:120px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>'+''.join(f'<td>{x}</td>' for x in r[2:])+'</tr>' for i,r in enumerate(rub,1))
g2=(f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por pieza en cada reto y quédate con el que más se repite.</p>'
    '<div class="tres"><div class="card">Actividad: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia=pag('Matemáticas · 5.º y 6.º de primaria · Guía general','Elegir el camino',g1)+pag('Rúbrica','Rúbrica del criterio 2.1',g2)

docs = {'mates-2-1-reto1-pizzas-para-repartir': r1, 'mates-2-1-reto2-dos-caminos': r2, 'mates-2-1-guia-general': guia}
with sync_playwright() as p:
    nav = p.chromium.launch(); pg = nav.new_page(viewport={'width':794,'height':1123})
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
