# -*- coding: utf-8 -*-
# Fichas del criterio 7.2 (Matemáticas, tercer ciclo). Uso: python3 gen.py  (desde cualquier carpeta del repo)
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

# ---------- DIBUJOS ----------
V, A, M, Z, C = '#2D3E36', '#F0CD5A', '#8FCFAE', '#8DBBD6', '#F1EAD6'
def svg(w, h, dentro, alto): return f'<svg viewBox="0 0 {w} {h}" style="display:block;height:{alto}px;max-width:100%;margin:6px auto 0">{dentro}</svg>'
def tx(x, y, t, tam=13, peso=600, col='#1B261F'): return f'<text x="{x}" y="{y}" font-family="Pop" font-size="{tam}" font-weight="{peso}" fill="{col}" text-anchor="middle">{t}</text>'
def reloj(x, hora, minuto, rotulo):
    import math
    def pt(ang, r): return (x+r*math.sin(math.radians(ang)), 44-r*math.cos(math.radians(ang)))
    h = pt((hora%12)*30+minuto*0.5, 21); m = pt(minuto*6, 31)
    marcas = ''.join(f'<circle cx="{pt(i*30,33)[0]:.1f}" cy="{pt(i*30,33)[1]:.1f}" r="1.8" fill="{V}"/>' for i in range(12))
    return (f'<circle cx="{x}" cy="44" r="40" fill="#fff" stroke="{V}" stroke-width="4"/>{marcas}'
            f'<path d="M{x} 44L{h[0]:.1f} {h[1]:.1f}" stroke="{V}" stroke-width="5" stroke-linecap="round"/><path d="M{x} 44L{m[0]:.1f} {m[1]:.1f}" stroke="{V}" stroke-width="3" stroke-linecap="round"/>') + tx(x, 102, rotulo, 12)
def pizza(x, partes, pintadas, color, rotulo):
    import math
    s = f'<circle cx="{x}" cy="46" r="40" fill="#fff" stroke="{V}" stroke-width="3"/>'
    for i in range(pintadas):
        a, b = 2*math.pi*i/partes, 2*math.pi*(i+1)/partes
        s += f'<path d="M{x} 46L{x+40*math.sin(a):.1f} {46-40*math.cos(a):.1f}A40 40 0 0 1 {x+40*math.sin(b):.1f} {46-40*math.cos(b):.1f}Z" fill="{color}" stroke="{V}" stroke-width="2"/>'
    for i in range(partes):
        a = 2*math.pi*i/partes
        s += f'<path d="M{x} 46L{x+40*math.sin(a):.1f} {46-40*math.cos(a):.1f}" stroke="{V}" stroke-width="2"/>'
    return s + tx(x, 104, rotulo, 12)
def rueda(x, y, r=13): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{V}" stroke-width="3.5"/><circle cx="{x}" cy="{y}" r="2.5" fill="{V}"/>'
def bici(x):
    return (rueda(x,52)+rueda(x+46,52)+f'<path d="M{x} 52L{x+15} 28H{x+36}L{x+46} 52M{x+15} 28L{x+24} 52L{x+36} 28M{x+10} 24h12M{x+36} 28l-3 -10h9" fill="none" stroke="{V}" stroke-width="3" stroke-linecap="round"/>')
def trici(x):
    return (rueda(x+2,56,9)+rueda(x+20,56,9)+rueda(x+52,50,15)+f'<path d="M{x+11} 56V36H{x+36}L{x+52} 50M{x+6} 34h16M{x+52} 50L{x+42} 18h10" fill="none" stroke="{V}" stroke-width="3.5" stroke-linecap="round"/>')
BICIS = svg(300, 90, bici(24)+trici(118)+bici(220)+tx(47,84,'2 ruedas',11)+tx(148,84,'3 ruedas',11)+tx(243,84,'2 ruedas',11), 92)
HUERTO = svg(300, 150, f'<rect x="60" y="30" width="180" height="90" fill="{M}" stroke="{V}" stroke-width="4" stroke-dasharray="9 5"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="{V}"/><circle cx="{x}" cy="{y}" r="3" fill="{A}"/>' for x in range(85,226,35) for y in (58,92))
    + tx(150,20,'largo = ?',13) + tx(24,80,'ancho = ?',11) + tx(150,142,'En total: 24 m de valla',13,700), 138)
PARED = svg(300, 140, f'<rect x="40" y="8" width="220" height="26" fill="{Z}" stroke="{V}" stroke-width="3"/>'
    + ''.join(f'<path d="M{x} 8v26" stroke="{V}" stroke-width="2"/>' for x in (55,70,230,245))
    + tx(150,27,'PARED (no necesita valla)',12,700)
    + f'<path d="M80 34V104H220V34" fill="{M}" stroke="{V}" stroke-width="4" stroke-dasharray="9 5"/>' + tx(62,74,'a',15,700) + tx(238,74,'a',15,700) + tx(150,124,'b',15,700), 130)

def caso(nombre, enunciado, dibujo, filas):
    return (f'<div class="card borde"><h3>El caso de {nombre}</h3><p>{enunciado}</p>{dibujo}'
            + mt(tabla([('Paso','12%'),(f'Lo que hizo {nombre}','88%')], [[i, f] for i, f in enumerate(filas, 1)], 30)) + '</div>')
def linea(t): return f'<p style="margin-top:9px">{t}</p>'
def hueco(t, alto): return f'<div class="caja" style="flex:none;height:{alto}px;margin-top:8px">{t}</div>'

# ---------- RETO 1 ----------
T1 = 'Detectives del error'
r1 = pag(t(1,'1 de 4: El caso del tren'), T1, NF
    + '<div class="card borde"><b>El reto.</b> Tres personajes inventados han resuelto un problema y algo ha salido mal. Encuentra el paso que falla, explica la pista y arréglalo. <b>Fíjate en:</b> ✓ dónde está el error ✓ por qué pasa ✓ cómo se comprueba. <b>Necesitas:</b> lápiz, colores y un compañero.</div>'
    + caso('Hugo','Un tren sale a las <b>17:45</b> y el viaje dura <b>1 h 50 min</b>. ¿A qué hora llega?',
           svg(300,108,reloj(80,17,45,'Sale: 17:45')+tx(165,50,'+ 1 h 50 min',13,700)+f'<circle cx="250" cy="44" r="40" fill="#fff" stroke="{V}" stroke-width="4"/>'+tx(250,56,'?',34,700)+tx(250,102,'Llega: ¿?',12),104),
           ['Escribo la hora como un número: 17,45.','Escribo la duración: 1,50.','Sumo: 17,45 + 1,50 = 18,95.','El tren llega a las 18:95.'])
    + '<div class="card crece">' + linea('El paso que falla es el ____ . La pista: en una hora hay ______ minutos, no ______ .') + '<div class="caja" style="margin-top:8px">Lo resuelvo bien (puedes usar una línea del tiempo)<small>17:45 ────────────────────────▶</small></div>' + linea('El tren llega a las ______ .') + '</div>')
r1 += pag(t(1,'2 de 4: La pizza y la camiseta'), T1, NF
    + caso('Noa','Se come <b>1/2</b> de una pizza y luego <b>1/3</b> de la misma pizza. ¿Qué parte se ha comido?',
           svg(300,110,pizza(50,2,1,A,'1/2')+tx(100,52,'+',22)+pizza(150,3,1,M,'1/3')+tx(200,52,'=',22)+pizza(250,6,0,A,'píntalo'),100),
           ['Sumo los de arriba: 1 + 1 = 2.','Sumo los de abajo: 2 + 3 = 5.','Se ha comido 2/5.'])
    + linea('Pinta en la tercera pizza lo que se ha comido. ¿Es más o menos que media pizza? ¿Puede ser 2/5? _______________________')
    + linea('Resultado correcto: _______ . La pista: antes de sumar, los trozos tienen que ser ______________________ .')
    + caso('Leo','Una camiseta cuesta <b>20 €</b>. Sube un 10 % y después baja un 10 %. ¿Cuánto cuesta?','',
           ['El 10 % de 20 € son 2 €.','Sube: 20 + 2 = 22 €.','Baja: quito los mismos 2 €.','22 − 2 = 20 €. Vuelve a costar igual.'])
    + '<div class="card crece">' + linea('El paso que falla es el ____ porque el segundo 10 % es de ______ €.') + '<div class="caja" style="margin-top:8px">Lo arreglo</div>' + linea('La camiseta cuesta ______ €.') + '</div>')
r1 += pag(t(1,'3 de 4: Reviso con un compañero'), T1, NF + revision(['¿Señala el paso que falla en los tres casos?','¿Explica por qué falla, no solo que está mal?','¿Los resultados nuevos están comprobados?','¿El dibujo de la pizza coincide con la fracción?'],'Explícale tus tres investigaciones. Tu compañero escucha y marca.'))
r1 += pag(t(1,'4 de 4: Ahora sin trampas'), T1, NF
    + paso(4,'Usa las tres pistas','Antes de calcular, apuesta. Después resuelve.', crece=False)
    + '<div class="card crece"><b>A.</b> Sales a las 9:40 y el viaje dura 2 h 35 min. ¿A qué hora llegas?<div class="caja" style="margin-top:6px">Mis pasos</div></div>'
    + '<div class="card crece"><b>B.</b> De una tarta te comes 1/4 y tu amiga 3/8. ¿Qué parte queda? Dibújalo.<div class="caja" style="margin-top:6px">Mi dibujo y mis pasos</div></div>'
    + '<div class="card crece"><b>C.</b> Un juego de 30 € baja un 20 % y después sube un 20 %. Apuesto: más / menos / igual.<div class="caja" style="margin-top:6px">Mis pasos</div></div>'
    + '<div class="card"><h3>★ Invento una trampa</h3>Escribe una solución con un error escondido para que otra pareja lo encuentre.<div class="renglones" style="flex:none;height:66px"></div></div>'
    + antes(['He señalado cada error','He explicado por qué','He apostado antes de calcular','He dibujado las fracciones','He comprobado los resultados','He inventado mi trampa']))
r1 += maestro(T1, 'Tres soluciones inventadas con errores muy habituales: sumar horas como decimales, sumar fracciones de arriba y de abajo, y creer que subir y bajar el mismo porcentaje deja el precio igual.',
    '2 sesiones de 45 min','Individual y parejas','4 hojas por alumno', ['4 hojas del reto por alumno','Reloj de agujas','Círculos de fracciones o folios para doblar'],
    ['Resuelve tú los seis problemas.','Ten a mano el reloj y los círculos.','Imprime y grapa las 4 hojas.'],
    [('El caso del tren','20 min',1,'Lee el caso y pregunta: «¿Puede existir la hora 18:95?».','Buscan el paso y lo resuelven.','Deja que descubran los 60 minutos.'),
     ('La pizza','15 min',1,'Pide dibujar antes de calcular.','Pintan y comparan con 2/5.','2/5 es menos que la mitad que ya se había comido.'),
     ('La camiseta','15 min',1,'Pregunta: «¿El 10 % de qué?».','Corrigen los pasos.','Probar con 100 € lo aclara.'),
     ('Revisar (hoja 3)','10 min',2,'Modela cómo marcar la tabla.','Se explican por parejas.','Se revisa la explicación, no a la persona.'),
     ('Transferencia (hoja 4)','35 min',2,'Recoge las tres pistas en la pizarra.','Resuelven e inventan una trampa.','Las trampas sirven para la próxima clase.')],
    [['1 Actitud','Vuelve a intentarlo cuando no le sale.','Deja casos en blanco o borra todo.'],['5 Valorar el error','Señala el paso y explica por qué falla.','Dice «está mal» sin más.'],['6 Aprender','Usa las pistas en los problemas A, B y C.','Repite el mismo fallo.']],
    'Tren: <b>19:35</b>. Pizza: 3/6 + 2/6 = <b>5/6</b>. Camiseta: 22 − 2,20 = <b>19,80 €</b>.<br>A: <b>12:15</b>. B: queda <b>3/8</b>. C: 24 + 4,80 = <b>28,80 €</b>.',
    ['Horas: avanzar primero hasta las 18:00.','Fracciones: doblar folios en sextos.','Porcentajes: repetir con 100 €.'])

# ---------- RETO 2 ----------
T2 = 'Mi escalera de intentos'
r2 = pag(t(2,'1 de 4: Primer peldaño'), T2, NF + intro(
    'En un taller hay bicicletas y triciclos. Hay <b>15 vehículos</b> y <b>38 ruedas</b>. ¿Cuántos hay de cada tipo?',
    'Pruebas, apuntas lo que pasa y cambias. Cada intento es un peldaño, aunque no salga.',
    ['Que pruebes más de una estrategia','Que no borres los intentos','Que digas dónde te atascas','Que compruebes la solución'],
    ['Lápiz','Fichas o botones','Un compañero'])
    + paso(1,'Mi primer intento','Elige unos números, dibuja y cuenta las ruedas.', BICIS + '<div class="caja" style="margin-top:6px">Mi intento</div>' + linea('Me salen ______ ruedas. ¿Sobran o faltan? ______ . ¿Qué voy a cambiar? ______________________')))
r2 += pag(t(2,'2 de 4: La tabla y el atajo'), T2, NF + paso(2,'Ordena tus intentos en una tabla','La suma de vehículos siempre tiene que ser 15.',
    mt(tabla([('Bicicletas','18%'),('Triciclos','18%'),('Ruedas','18%'),('¿Qué pasa?','46%')], [['15','0','30','Faltan 8 ruedas.']]+[['']*4 for _ in range(4)], 38)), False)
    + paso(2,'Busca el patrón','Si cambias una bicicleta por un triciclo, las ruedas aumentan en ______ . Entonces, desde 30 hasta 38 necesito cambiar ______ bicicletas.', '<div class="caja" style="margin-top:8px">Lo explico con un dibujo</div>')
    + '<div class="card borde"><b>¿Atascado?</b> Antes de pedir ayuda, completa: «He probado con ______ y me he atascado cuando ______».</div>')
r2 += pag(t(2,'3 de 4: Reviso con un compañero'), T2, NF + revision(['¿Hay varios intentos distintos?','¿La suma de vehículos es siempre 15?','¿Ha encontrado cuánto cambia cada vez?','¿Se entiende cómo lo ha pensado?'],'Enséñale tu escalera. Tu compañero marca.'))
r2 += pag(t(2,'4 de 4: Subo de nivel'), T2, NF
    + '<div class="card borde"><b>Mi solución del taller:</b> ______ bicicletas y ______ triciclos. Lo compruebo: ______ × 2 + ______ × 3 = ______ ruedas.</div>'
    + '<div class="card crece"><h3>Nivel 2 · La hucha</h3>Hay 20 monedas, unas de 1 € y otras de 2 €. En total son 29 €. ¿Cuántas hay de cada una? Usa tu atajo.<div class="caja" style="margin-top:8px">Mis pasos</div></div>'
    + '<div class="card crece"><h3>Nivel 3 · El teatro</h3>Se venden 40 entradas. Las de adulto cuestan 8 € y las infantiles 5 €. Se recaudan 254 €. ¿Cuántas hay de cada tipo? ¿Te compensa hacer la tabla entera?<div class="caja" style="margin-top:8px">Mis pasos</div></div>'
    + antes(['He hecho varios intentos','No he borrado ninguno','He encontrado el patrón','He comprobado el resultado','He subido de nivel','He contado mi estrategia']))
r2 += maestro(T2, 'Tres problemas con la misma estructura y números cada vez mayores. Probar funciona en el primero; en el tercero conviene encontrar un atajo.',
    '2 sesiones de 45 min','Individual y parejas','4 hojas por alumno', ['4 hojas del reto por alumno','Botones o fichas para ruedas','Monedas de juguete'],
    ['Resuelve los tres niveles de dos formas.','Prepara el material por parejas.','Imprime y grapa las 4 hojas.'],
    [('Presenta el reto','10 min',1,'Lee el problema y pregunta qué dos condiciones hay.','Cuentan con sus palabras.','Son 15 vehículos y 38 ruedas a la vez.'),
     ('Primer intento (hoja 1)','15 min',1,'Deja tiempo de atasco.','Prueban a su manera.','Que no salga es lo esperado.'),
     ('Tabla y patrón (hoja 2)','30 min',1,'Pregunta «¿qué cambia de una fila a otra?».','Ordenan y descubren que cada cambio suma una rueda.','La ayuda va después de la frase del atasco.'),
     ('Revisar (hoja 3)','10 min',2,'Muestra dos intentos inventados.','Revisan por parejas.','Valora que sean distintos.'),
     ('Niveles (hoja 4)','35 min',2,'Recoge atajos en la pizarra.','Aplican el atajo a la hucha y el teatro.','No hace falta que todos lleguen al nivel 3.')],
    [['2 Retos','Empieza aunque no sepa el camino.','Espera a que se lo expliquen.'],['3 Perseverancia','Cambia de estrategia cuando no sale.','Repite lo mismo o abandona.'],['4 Responsabilidad','Apunta sus intentos y comprueba.','No revisa lo que hace.']],
    'Taller: <b>7 bicicletas y 8 triciclos</b> (14 + 24 = 38).<br>Hucha: <b>11 de 1 € y 9 de 2 €</b>.<br>Teatro: <b>18 adultas y 22 infantiles</b> (144 + 110 = 254).',
    ['Si no sabe empezar: que ponga 15 bicicletas y cuente.','Si prueba al azar: pregunta qué pasa al cambiar solo una.','Si acaba pronto: que invente un problema igual.'])

# ---------- RETO 3 ----------
T3 = 'El reto en pareja: el huerto'
r3 = pag(t(3,'1 de 4: El encargo'), T3, NF + intro(
    'El cole quiere un huerto rectangular y solo hay <b>24 m de valla</b>. Con lados de metros enteros, ¿qué forma deja más sitio para plantar?',
    'En pareja repartís tareas, probáis, decidís con datos y después llega un giro.',
    ['Que cada uno cumpla su tarea','Que probéis varios huertos','Que miréis los fallos sin borrarlos','Que expliquéis la decisión'],
    ['Lápiz y regla','Calculadora','Tu pareja'])
    + paso(1,'Repartimos y apostamos','Una persona dibuja: ______________ . La otra comprueba la valla: ______________ .', HUERTO
    + linea('Antes de calcular: ¿todos los huertos de 24 m tienen la misma superficie? Sí / No. ¿Por qué?') + RENG))
r3 += pag(t(3,'2 de 4: Probamos huertos'), T3, NF + paso(2,'Apuntad todos los intentos','Largo + ancho + largo + ancho tiene que dar 24. Si no da, no borréis: marcad qué ha pasado.',
    mt(tabla([('Largo','14%'),('Ancho','14%'),('Valla (m)','18%'),('Superficie (m²)','22%'),('¿Qué aprendemos?','32%')], [['']*5 for _ in range(6)], 40)), False)
    + paso(2,'Dibujad el mejor','Cada cuadrito es un metro. ¿Qué forma tiene?','<div class="cuadricula" style="flex:1;margin-top:8px;min-height:170px"></div>'))
r3 += pag(t(3,'3 de 4: Revisamos con otra pareja'), T3, NF + revision(['¿Todos los huertos válidos gastan 24 m?','¿Se distingue la valla (m) de la superficie (m²)?','¿Cada persona ha hecho su tarea?','¿Se entiende por qué eligen ese huerto?'],'Intercambiad las hojas con otra pareja. La otra pareja marca.'))
r3 += pag(t(3,'4 de 4: ¡El giro!'), T3, NF + paso(4,'Ahora hay una pared','El huerto va pegado a una pared, así que la valla solo cubre tres lados. Seguís teniendo 24 m. <b>Cambiad de tarea.</b> ¿Gana la misma forma? Apostamos: Sí / No.',
    PARED + mt(tabla([('a (m)','20%'),('b = 24 − a − a','30%'),('Superficie a × b (m²)','50%')], [['4','16','64'],['5','',''],['6','',''],['7','',''],['8','','']], 30)), False)
    + paso('★','Nuestra decisión','Elegimos a = ______ y b = ______ . La superficie es ______ m². Antes pensábamos ______________ y ahora sabemos ______________ .', RENG)
    + antes(['Hemos repartido tareas','Hemos cambiado de tarea','Hemos probado varios huertos','Hemos marcado los fallos','Hemos resuelto el giro','Hemos explicado la decisión']))
r3 += maestro(T3, 'Problema abierto de perímetro y superficie con un giro: al apoyar el huerto en una pared, la forma que ganaba deja de ganar. Obliga a revisar lo que se daba por seguro.',
    '2 sesiones de 45 min','Parejas','4 hojas por alumno', ['4 hojas del reto por alumno','Papel cuadriculado','Cuerda de 24 m o 24 palillos'],
    ['Haz tú las dos tablas.','Forma parejas.','Imprime y grapa las 4 hojas.'],
    [('El encargo (hoja 1)','15 min',1,'Repasa perímetro y superficie con la cuerda o los palillos.','Reparten tareas y apuestan.','No adelantes la respuesta.'),
     ('Probar (hoja 2)','30 min',1,'Pregunta «¿os quedan huertos por probar?».','Rellenan la tabla y dibujan.','El fallo típico es confundir perímetro y superficie.'),
     ('Revisar (hoja 3)','15 min',2,'Empareja las parejas.','Revisan la hoja de otros.','Se señala con respeto y con datos.'),
     ('El giro (hoja 4)','25 min',2,'Haz la apuesta en voz alta antes de calcular.','Cambian de tarea y completan la tabla.','Que la apuesta falle es la mejor parte.'),
     ('Puesta en común','10 min',2,'Pregunta: «¿Qué ha cambiado con la pared?».','Explican con sus tablas.','Recoge también las apuestas que no salieron.')],
    [['3 Perseverancia','Sigue probando hasta agotar opciones.','Se queda con el primero.'],['4 Responsabilidad','Cumple su tarea y ayuda a comprobar.','Deja todo a su pareja.'],['5 Valorar el error','Revisa su apuesta a la vista de los datos.','Borra la apuesta o no la mira.']],
    'Sin pared: 1×11, 2×10, 3×9, 4×8, 5×7, 6×6. Gana <b>6×6 = 36 m²</b>.<br>Con pared: 64, 70, <b>72</b>, 70, 64. Gana <b>a = 6, b = 12: 72 m²</b>.',
    ['Si mezclan perímetro y superficie: contar cuadritos y rodear con cuerda.','Con pared, si suman cuatro lados: señalar cuál no lleva valla.','Si una persona lo hace todo: cambiar ya las tareas.'])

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
guia = pag('Matemáticas · 5.º y 6.º de primaria · Guía general', 'El error también enseña', g1) + pag('Rúbrica', 'Rúbrica del criterio 7.2', g2)

docs = {'mates-7-2-reto1-detectives-del-error': r1, 'mates-7-2-reto2-mi-escalera-de-intentos': r2, 'mates-7-2-reto3-el-huerto-en-pareja': r3, 'mates-7-2-guia-general': guia}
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
