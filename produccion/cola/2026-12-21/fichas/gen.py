# -*- coding: utf-8 -*-
# Fichas del criterio 8.2 (Matemáticas, tercer ciclo): trabajo en equipo. Carrusel del 21-dic. Sin rosa ni coral. Uso: python3 gen.py  (desde cualquier carpeta del repo)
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
ICO = '''<svg class="ico" viewBox="0 0 90 70"><rect x="22" y="22" width="46" height="28" rx="8" fill="#F1EAD6"/><circle cx="45" cy="10" r="8" fill="#C4A470"/><circle cx="45" cy="62" r="8" fill="#8FCFAE"/><circle cx="12" cy="36" r="8" fill="#8DBBD6"/><circle cx="78" cy="36" r="8" fill="#F0CD5A"/><path d="M32 36h26M45 28v16" stroke="#2D3E36" stroke-width="3.5" stroke-linecap="round"/></svg>'''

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
CRED = 'Me inspiro en Johnson, Johnson y Holubec, «El aprendizaje cooperativo en el aula». Normas, ejemplo y actividades: idea propia.'
CRIT = 'Colaborar en el reparto de tareas, asumiendo y respetando las responsabilidades individuales asignadas y empleando estrategias de trabajo en equipo sencillas dirigidas a la consecución de objetivos compartidos.'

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

NORMAS = ['Nadie hace el papel de otro; se ayuda preguntando.', 'No se avanza hasta que los cuatro lo entienden.',
          'Al final se pregunta a cualquiera.', 'En el siguiente reto, los papeles cambian.']
PAPELES = [('Lector', 'lee el reto.'), ('Calculador', 'hace las cuentas en voz alta.'), ('Comprobador', 'revisa que se cumple todo.'), ('Portavoz', 'explica cómo lo han pensado.')]
COLP = ['#F0CD5A', '#8FCFAE', '#8DBBD6', '#C4A470']
SEM = '<span style="display:inline-flex;gap:5px;vertical-align:middle">' + ''.join(f'<i style="width:13px;height:13px;border-radius:50%;background:{c};border:1.5px solid #1B261F;display:inline-block"></i>' for c in ('#6FBF8E', '#F0CD5A', '#D9453B')) + '</span>'
def semaforo(n, ins):
    filas = [[x, '', '', ''] for x in NORMAS]
    return paso(n, f'Semáforo del equipo {SEM}', ins, mt(tabla([('Norma', '52%'), ('Verde', '16%'), ('Amarillo', '16%'), ('Rojo', '16%')], filas, 50)), False)
def reparto(texto=''):
    filas = [[f'<b>{a}</b>: {b}', ''] for a, b in PAPELES]
    return mt(tabla([('Papel', '55%'), ('¿Quién?', '45%')], filas, 36)) + (linea(texto) if texto else '')

def maestro(titulo, deva, dur, agr, imp, material, previa, pasos, observar, ejemplo, nosale):
    p1 = (f'<div class="card borde"><b>De qué va.</b> {deva}</div><div class="tres"><div class="osc"><h3>Duración</h3>{dur}</div><div class="osc"><h3>Agrupamiento</h3>{agr}</div><div class="osc"><h3>Impresión</h3>{imp}</div></div>'
          f'<div class="dos"><div class="card"><h3>Material</h3><ul>{"".join(f"<li>{x}</li>" for x in material)}</ul></div><div class="card"><h3>Preparación previa</h3><ol>{"".join(f"<li>{x}</li>" for x in previa)}</ol></div></div>'
          f'<div class="card borde"><h3>Las cuatro normas del equipo</h3><ul class="v">{"".join(f"<li>{x}</li>" for x in NORMAS)}</ul></div><p><i>{CRED}</i></p>')
    p2 = ''.join(f'<div class="card"><div class="paso"><span class="num">{i}</span><div><h3>{n}<span class="pill">{m}</span><span class="pill">Sesión {s}</span></h3><b>Tú:</b> {tu}<br><b>El alumnado:</b> {al}<br><i><b>Ojo:</b> {ojo}</i></div></div></div>'
                 for i, (n, m, s, tu, al, ojo) in enumerate(pasos, 1))
    p3 = ('<h3>Qué observar en cada pieza</h3>' + tabla([('Pieza', '24%'), ('Nivel 3 (lo consigue) se ve así', '40%'), ('Necesita ayuda si…', '36%')], observar)
          + f'<div class="dos"><div class="card"><h3>Soluciones y ejemplo</h3>{ejemplo}</div><div class="card"><h3>Si algo no sale</h3><ul>{"".join(f"<li>{x}</li>" for x in nosale)}</ul></div></div>'
          + '<p><b>Anota el nivel de cada pieza en la rúbrica de la guía general. Ojo: que el resultado esté bien no significa que hayan trabajado en equipo. Al final, pregunta a cualquiera de los cuatro.</b></p>')
    return (pag('Guía del maestro · 1 de 3: Preparación', f'Guía del maestro: {titulo}', p1)
            + pag('Guía del maestro · 2 de 3: Paso a paso', titulo, p2)
            + pag('Guía del maestro · 3 de 3: Qué observar y cómo ayudar', titulo, p3))
def t(n, h): return f'Reto {n} · Trabajo en equipo · Hoja {h}'
def linea(t): return f'<p style="margin-top:9px">{t}</p>'

# ---------- DIBUJOS ----------
V, A, M, Z, C = '#2D3E36', '#F0CD5A', '#8FCFAE', '#8DBBD6', '#F1EAD6'
def svg(w, h, dentro, alto): return f'<svg viewBox="0 0 {w} {h}" style="display:block;height:{alto}px;max-width:100%;margin:6px auto 0">{dentro}</svg>'
def tx(x, y, t, tam=13, peso=600, col='#1B261F'): return f'<text x="{x}" y="{y}" font-family="Pop" font-size="{tam}" font-weight="{peso}" fill="{col}" text-anchor="middle">{t}</text>'
def zumo(x, y): return f'<rect x="{x}" y="{y + 8}" width="22" height="34" rx="3" fill="{A}" stroke="{V}" stroke-width="2.5"/><path d="M{x} {y + 8}l11 -8l11 8" fill="{A}" stroke="{V}" stroke-width="2.5"/><path d="M{x + 15} {y - 4}l4 -10" stroke="{V}" stroke-width="2.5"/><rect x="{x}" y="{y + 26}" width="22" height="8" fill="{M}"/>'
def bizcocho(x, y): return f'<rect x="{x}" y="{y + 12}" width="96" height="30" rx="5" fill="#E8C98A" stroke="{V}" stroke-width="2.5"/><path d="M{x} {y + 16}q48 -22 96 0" fill="#B98B4E" stroke="{V}" stroke-width="2.5"/>' + ''.join(f'<path d="M{x + 12 * k} {y + 8}v34" stroke="{V}" stroke-width="1.6"/>' for k in range(1, 8))
def mandarina(x, y, r=9): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{A}" stroke="{V}" stroke-width="2.3"/><path d="M{x} {y - r}l5 -5" stroke="{V}" stroke-width="2.3"/>'
def etiqueta(x, y, t): return f'<rect x="{x - 46}" y="{y - 15}" width="92" height="24" rx="12" fill="#fff" stroke="{V}" stroke-width="2"/>' + tx(x, y + 2, t, 12, 700)
MERIENDA = svg(330, 104, ''.join(zumo(14 + 25 * k, 20) for k in range(3)) + ''.join(zumo(14 + 25 * k, 26) for k in range(0)) + etiqueta(52, 92, '6 zumos: 3 €')
    + bizcocho(118, 22) + etiqueta(166, 92, '8 trozos: 4 €')
    + ''.join(mandarina(250 + 17 * (k % 4), 30 + 17 * (k // 4)) for k in range(12)) + etiqueta(276, 92, '12 por 2 €'), 108)
EQUIPO = svg(320, 130, f'<rect x="110" y="44" width="100" height="42" rx="12" fill="#E7C38E" stroke="{V}" stroke-width="3"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}" stroke="{V}" stroke-width="2.5"/>' + tx(lx, ly, n, 11, 700)
              for x, y, c, n, lx, ly in [(160, 28, A, 'Lector', 160, 10), (96, 65, M, 'Calculador', 48, 69), (224, 65, Z, 'Comprobador', 276, 69), (160, 100, '#C4A470', 'Portavoz', 160, 129)]), 124)
def tarjetas(letra_ini, pistas, titulo):
    return (f'<div class="card borde"><h3>{titulo}</h3><div class="dos" style="margin-top:6px">'
            + ''.join(f'<div class="caja" style="flex:none;min-height:96px;border:2.2px dashed #1B261F;background:{COLP[i]}"><b style="font-size:16px">✂ Pista {chr(ord(letra_ini) + i)}</b><p style="font-size:15px;font-weight:600;margin-top:4px">{p}</p><small>Dila en voz alta. No la enseñes.</small></div>' for i, p in enumerate(pistas))
            + '</div></div>')
def resolver(n, pistas):
    filas = [[f'Pista {l}', '', ''] for l in pistas]
    return paso(n, 'Ponemos en común las pistas', 'Cada uno dice su pista en voz alta. Después de cada pista, apuntad qué números quedan.',
                mt(tabla([('Pista', '16%'), ('¿Quién la tiene?', '26%'), ('Números que pueden ser', '58%')], filas, 46)), False)

# ---------- RETO 1: LA MERIENDA DE FIN DE AÑO ----------
T1 = 'La merienda de fin de año'
r1 = pag(t(1, '1 de 4: El encargo'), T1, NF + intro(
    'Sois <b>24</b> y tenéis <b>30 euros</b>. Cada persona necesita un zumo, un trozo de bizcocho y una mandarina. ¿Qué compráis?',
    'Cada uno tiene un papel y una tarea sin la que el equipo no acaba. Al final, el maestro puede preguntar a cualquiera.',
    ['Que cada uno sepa cuál es su tarea', 'Que la cumpla', 'Que deje hacer la suya a los demás', 'Que ayude sin quitar el lápiz'],
    ['Lápiz', 'Una sola hoja de precios', 'Tu equipo de cuatro'])
    + paso(1, 'Mirad los precios', 'Pack de 6 zumos: 3 €. Bizcocho de 8 trozos: 4 €. Bolsa de 12 mandarinas: 2 €.', MERIENDA, False)
    + paso(1, 'Repartimos los papeles', 'Escribid quién hace cada papel. Nadie hace el papel de otro; se ayuda preguntando.', reparto('Nuestra meta, con nuestras palabras: ________________________________________'), True))
r1 += pag(t(1, '2 de 4: Cada uno, su tarea'), T1, NF
    + '<div class="dos" style="flex:1">'
    + paso('L', 'Lector', 'Tiene la hoja. Lee el reto y los precios en voz alta. Los demás no la tocan.', linea('Somos ______ personas. Los zumos vienen de ____ en ____ , el bizcocho de ____ trozos y las mandarinas de ____ en ____ .') + RENG)
    + paso('C', 'Calculador', 'Hace las cuentas diciendo lo que piensa.', mt(tabla([('Producto', '40%'), ('¿Cuántos?', '28%'), ('Euros', '32%')], [['Packs de zumos', '', ''], ['Bizcochos', '', ''], ['Bolsas de mandarinas', '', ''], ['<b>Total</b>', '', '']], 38)))
    + paso('R', 'Comprobador', 'Revisa que llega para todos y que no se pasan.', linea('____ × 6 = ____ zumos. ¿Llega para 24? Sí / No') + linea('____ × 8 = ____ trozos. ¿Llega? Sí / No') + linea('____ × 12 = ____ mandarinas. ¿Llega? Sí / No') + linea('¿El total es menos de 30 €? Sí / No'))
    + paso('P', 'Portavoz', 'Se asegura de que los cuatro lo entienden y lo explica a la clase.', linea('Lo que vamos a decir a la clase:') + RENG)
    + '</div>')
r1 += pag(t(1, '3 de 4: Revisamos el equipo'), T1, NF
    + semaforo(3, 'Mirad cada norma y marcad el color: verde (lo hemos hecho), amarillo (a veces) o rojo (no lo hemos hecho).')
    + paso(3, '¿Lo entendemos los cuatro?', 'Cada uno explica, con sus palabras, una parte del reto que no ha hecho él.', mt(tabla([('Papel', '25%'), ('Explica la parte de…', '30%'), ('¿Lo entiende? Sí / No', '45%')], [[a, '', ''] for a, _ in PAPELES], 40)), False)
    + paso(3, 'Lo que vamos a cambiar', 'Elegid una norma en amarillo o rojo y escribid qué vais a hacer distinto en el siguiente reto.', RENG))
r1 += pag(t(1, '4 de 4: Cambiamos los papeles'), T1, NF
    + paso(4, 'La merienda de la otra clase', 'Ahora sois <b>30</b> y tenéis <b>40 euros</b>. Los precios son los mismos. <b>Cambiad los papeles:</b> nadie repite el que tenía.', reparto(), False)
    + '<div class="card crece"><b>Cuentas y comprobación</b> (cada uno hace solo su parte)<div class="caja" style="margin-top:8px">Calculador: lo que necesitamos y cuánto cuesta</div><div class="caja" style="margin-top:8px">Comprobador: ¿llega para 30? ¿No nos pasamos de 40 €?</div></div>'
    + '<div class="card"><h3>★ Nos sobra dinero</h3>¿Cuánto os sobra? ¿Qué podríais comprar con eso para la clase? Decididlo entre los cuatro.<div class="renglones" style="flex:none;height:66px"></div></div>'
    + antes(['Cada uno ha hecho su papel', 'Hemos cambiado los papeles', 'Hemos dicho las cuentas en voz alta', 'Hemos comprobado que llega', 'No nos pasamos del dinero', 'Los cuatro sabemos explicarlo']))
r1 += maestro(T1, 'Un presupuesto real en equipo de cuatro: cada alumno tiene un papel (lector, calculador, comprobador y portavoz) y sin uno de ellos el equipo no acaba. Se evalúa cómo reparten, cumplen y respetan las tareas, no solo el resultado.',
    '2 sesiones de 45 min', 'Equipos de 4', 'Hoja 1: una por equipo (solo la tiene el lector). Hojas 2–4: una por alumno.',
    ['4 hojas del reto', 'Tarjetas con el nombre de cada papel', 'Un reloj o temporizador'],
    ['Resuelve tú las dos meriendas.', 'Forma equipos de cuatro y prepara las tarjetas de papel.', 'Decide quién empieza con cada papel.'],
    [('Presenta el reto', '10 min', 1, 'Explica los cuatro papeles y las cuatro normas.', 'Reparten los papeles y escriben la meta.', 'El lector es el único que tiene la hoja de precios.'),
     ('Cada uno, su tarea (hoja 2)', '25 min', 1, 'Pasea y escucha: ¿se dicen las cuentas en voz alta?', 'Cada uno rellena solo su parte.', 'Si alguien hace el papel de otro, recuerda la norma 1.'),
     ('Explica la clase', '10 min', 1, 'Pide a un portavoz que cuente cómo lo han pensado.', 'El portavoz explica; los demás completan.', 'Pregunta después a otro miembro: «¿Por qué cuatro packs?».'),
     ('Semáforo (hoja 3)', '15 min', 2, 'Lee las normas una a una.', 'Marcan cada norma y se explican partes ajenas.', 'Un rojo sincero vale más que todo verde.'),
     ('Cambiamos los papeles (hoja 4)', '30 min', 2, 'Haz que cada uno cambie de papel.', 'Resuelven la merienda de 30.', 'Al final, pregunta a cualquiera de los cuatro.')],
    [['1 Repartir', 'Reparten los cuatro papeles sin esperar al maestro.', 'Uno decide todo o tardan mucho en repartir.'], ['2 Tener cada uno la suya', 'Cada uno sabe decir cuál es su tarea.', 'No sabe qué le toca.'],
     ['3 Cumplirla', 'Hace su parte completa y en voz alta.', 'Deja su parte a medias.'], ['4 Respetar la de los demás', 'Pregunta en lugar de quitar el lápiz.', 'Hace la tarea de otro.']],
    '24 personas y 30 €: <b>4 packs de zumos (12 €), 3 bizcochos (12 €) y 2 bolsas de mandarinas (4 €) = 28 €</b>. Sobran 2 €.<br>30 personas y 40 €: <b>5 packs (15 €), 4 bizcochos (16 €) y 3 bolsas (6 €) = 37 €</b>. Sobran 3 €.',
    ['Si el calculador se atasca: el comprobador pregunta, no lo hace por él.', 'Si uno lo hace todo: retira el lápiz y recuerda los papeles.', 'Si acaban pronto: que el portavoz prepare dos preguntas para otro equipo.'])

# ---------- RETO 2: CADA UNO TIENE UNA PISTA ----------
T2 = 'Cada uno tiene una pista'
P1 = ['Es un número mayor que 40 y menor que 60.', 'Es un número par.', 'Si lo repartes en grupos de 7, no sobra nada.', 'La cifra de las unidades es mayor que la de las decenas.']
P2 = ['Es un número mayor que 30 y menor que 80.', 'Es un múltiplo de 6.', 'Sus dos cifras suman 9.', 'La cifra de las unidades es mayor que la de las decenas.']
r2 = pag(t(2, '1 de 4: Las tarjetas de pistas'), T2,
    '<div class="card borde"><b>Para el maestro.</b> Imprime esta hoja <b>una vez por equipo</b> y recorta las tarjetas. Cada alumno recibe una pista de cada enigma. Las pistas se dicen, pero no se enseñan.</div>'
    + tarjetas('A', P1, 'Enigma 1 · ¿Cuántas castañas hay en la bolsa?')
    + tarjetas('A', P2, 'Enigma 2 · ¿Qué número tiene la taquilla?'))
r2 += pag(t(2, '2 de 4: El enigma de las castañas'), T2, NF + intro(
    'En la bolsa hay castañas. Nadie sabe cuántas, pero cada uno tiene <b>una pista</b>. Solo con las cuatro se encuentra el número.',
    'Escucháis la pista de cada uno, apuntáis los números que pueden ser y los vais tachando. Nadie puede resolverlo solo.',
    ['Que digas tu pista sin enseñarla', 'Que escuches la de los demás', 'Que uséis las cuatro pistas', 'Que sepas explicar qué números quita cada pista'],
    ['Tu tarjeta de pista', 'Lápiz', 'Tu equipo de cuatro'])
    + resolver(1, 'ABCD')
    + paso(1, 'Nuestra respuesta', 'Escribid el número y comprobadlo con cada pista.', linea('En la bolsa hay ______ castañas. Lo comprobamos: pista A ☐ · pista B ☐ · pista C ☐ · pista D ☐') + linea('¿Se podría resolver sin una de las pistas? ¿Por qué?') + RENG))
r2 += pag(t(2, '3 de 4: El enigma de la taquilla'), T2, NF
    + paso(2, 'Cambiamos el orden', 'Ahora empieza a hablar quien habló el último. Cada uno usa su pista del enigma 2.', EQUIPO, False)
    + resolver(2, 'ABCD')
    + paso(2, 'Nuestra respuesta', 'Escribid el número y comprobadlo con cada pista.', linea('La taquilla tiene el número ______ . Lo comprobamos: A ☐ · B ☐ · C ☐ · D ☐') + linea('La pista que más números ha quitado ha sido la ____ , porque ________________________') + RENG))
r2 += pag(t(2, '4 de 4: Semáforo y enigma propio'), T2, NF
    + semaforo(3, 'Mirad cada norma y marcad el color: verde (lo hemos hecho), amarillo (a veces) o rojo (no lo hemos hecho).')
    + '<div class="card crece"><h3>★ Inventamos un enigma</h3>Pensad un número y escribid cuatro pistas: una para cada uno. Con tres pistas no se tiene que poder resolver.<div class="rejilla">'
    + ''.join(f'<div class="caja">Pista {l}<small>Para: ____________</small></div>' for l in 'ABCD') + '</div></div>'
    + antes(['He dicho mi pista sin enseñarla', 'He escuchado todas las pistas', 'Hemos usado las cuatro', 'Hemos comprobado el número', 'Hemos hecho el semáforo', 'Hemos inventado un enigma']))
r2 += maestro(T2, 'Dos enigmas numéricos con cuatro pistas repartidas. Cada pista quita números, pero solo con las cuatro hay una respuesta: el equipo necesita a todos. Las pistas se dicen, pero no se enseñan.',
    '1 o 2 sesiones de 45 min', 'Equipos de 4', 'Hoja 1: una por equipo (recortada). Hojas 2–4: una por alumno.',
    ['Hoja 1 recortada (8 tarjetas por equipo)', 'Hojas 2–4 por alumno', 'Tabla del 100 por si alguien la necesita'],
    ['Resuelve los dos enigmas.', 'Recorta y reparte las tarjetas: una pista de cada enigma por alumno.', 'Recuerda la norma: se dicen, no se enseñan.'],
    [('Presenta el enigma', '5 min', 1, 'Lee el enigma de las castañas y entrega las tarjetas.', 'Leen su pista en silencio.', 'Nadie enseña su tarjeta.'),
     ('Pistas en común (hoja 2)', '20 min', 1, 'Escucha qué números proponen y cómo los tachan.', 'Dicen las pistas, apuntan y tachan.', 'Si alguien lee la tarjeta de otro, se vuelve a empezar.'),
     ('Enigma 2 (hoja 3)', '15 min', 1, 'Cambia el orden de palabra.', 'Resuelven la taquilla.', 'Pregunta qué pista ha quitado más números.'),
     ('Semáforo (hoja 4)', '10 min', 2, 'Lee las normas.', 'Marcan cada norma con un color.', 'Habla de los rojos sin buscar culpables.'),
     ('Enigma propio (hoja 4)', '25 min', 2, 'Comprueba que con tres pistas no se resuelve.', 'Inventan cuatro pistas y se las pasan a otro equipo.', 'Es el mejor momento para preguntar a cualquiera.')],
    [['4 Respetar la de los demás', 'Escucha la pista de cada uno sin interrumpir.', 'Coge la tarjeta de otro o la lee por él.'], ['5 Organizarse', 'Siguen un orden de palabra y apuntan.', 'Hablan todos a la vez.'],
     ['6 Buscar la misma meta', 'Usan las cuatro pistas para una respuesta común.', 'Uno responde por su cuenta.'], ['2 Tener cada uno la suya', 'Sabe qué números quita su pista.', 'Dice la pista sin entenderla.']],
    'Enigma 1: <b>56 castañas</b> (entre 40 y 60, par, múltiplo de 7: 42 y 56; unidades mayores que decenas: 56).<br>Enigma 2: <b>36</b> (múltiplos de 6 entre 30 y 80 cuyas cifras suman 9: 36, 54 y 72; unidades mayores: 36).<br>Sin cualquiera de las pistas queda más de una respuesta.',
    ['Si no saben empezar: que escriban todos los números posibles con la pista A.', 'Si uno resuelve solo: que explique qué pista ha usado cada uno.', 'Si acaban pronto: enigma propio con números de tres cifras.'])

# ---------- GUÍA GENERAL ----------
col = ['#C4A470', '#8FCFAE', '#8DBBD6', '#F0CD5A', '#F1EAD6', '#C4A470']
piezas = [('Repartir las tareas entre todos.', 'Se reparten los papeles al empezar.'), ('Tener cada uno la suya.', 'Cada uno sabe decir qué le toca.'),
          ('Cumplirla.', 'Hace su parte completa.'), ('Respetar la de los demás.', 'Ayuda preguntando, sin quitar el lápiz.'),
          ('Organizarse de forma sencilla.', 'Turnos, orden de palabra y papeles.'), ('Buscar la misma meta.', 'El resultado es de todos.')]
g1 = (f'<div class="card borde"><b>Criterio 8.2 (tercer ciclo), literal.</b> «{CRIT}»</div>'
      '<div class="card"><h3>Qué es este criterio</h3>Juntarles no basta: cada uno necesita una tarea sin la que el equipo no acaba. Ojo: que el resultado esté bien no significa que hayan trabajado en equipo.</div>'
      '<h3>Las seis piezas que se observan</h3><div class="dos">' + ''.join(f'<div class="card"><div class="paso"><span class="num" style="background:{col[i]}">{i + 1}</span><div><b>{a}</b><br>{b}</div></div></div>' for i, (a, b) in enumerate(piezas)) + '</div>'
      '<div class="dos"><div class="card"><h3>Los cuatro papeles</h3><ul class="v">' + ''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in PAPELES) + '</ul></div>'
      '<div class="card"><h3>Las cuatro normas</h3><ul class="v">' + ''.join(f'<li>{x}</li>' for x in NORMAS) + '</ul></div></div>'
      f'<div class="dos"><div class="card" style="background:#F0CD5A"><h3>1 · {T1}</h3>Piezas 1 · 2 · 3 · 4</div><div class="card" style="background:#8FCFAE"><h3>2 · {T2}</h3>Piezas 2 · 4 · 5 · 6</div></div><p><i>{CRED}</i></p>')
rub = [('Repartir las tareas', '1', 'Espera a que el maestro reparta.', 'Reparten con ayuda.', 'Reparten los papeles entre todos.', 'Además proponen cómo rotarlos.'),
       ('Tener cada uno la suya', '1 · 2', 'No sabe qué le toca.', 'Lo sabe si se le recuerda.', 'Sabe decir cuál es su tarea.', 'Explica también para qué sirve en el equipo.'),
       ('Cumplirla', '1', 'Deja su parte a medias.', 'La termina con ayuda.', 'Hace su parte completa.', 'La hace y ayuda a comprobar.'),
       ('Respetar la de los demás', '1 · 2', 'Hace la tarea de otro.', 'A veces quita el lápiz.', 'Ayuda preguntando, sin quitar el lápiz.', 'Anima a otros a hacer su parte.'),
       ('Organizarse', '2', 'Hablan todos a la vez.', 'Se organizan si se les guía.', 'Siguen turnos y apuntan.', 'Proponen una forma mejor de organizarse.'),
       ('Buscar la misma meta', '2', 'Cada uno va por su lado.', 'Juntan las partes al final.', 'Llegan a una respuesta común y la explican.', 'Cualquiera de los cuatro sabe explicarla.')]
th = '<tr><th style="width:19%;background:#2D3E36;color:#fff">Pieza</th>' + ''.join(f'<th style="width:20.25%;background:{c}">{n}</th>' for n, c in [('1 · Empiezo', '#C4A470'), ('2 · Avanzo', '#F0CD5A'), ('3 · Lo consigo', '#8FCFAE'), ('4 · Brillo', '#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:128px"><td style="background:#2D3E36;color:#fff"><b>{i}. {r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for i, r in enumerate(rub, 1))
g2 = (f'<table>{th}{tr}</table><p><b>Cómo usarla:</b> marca un nivel por pieza en cada reto y quédate con el que más se repite. Al final, pregunta a cualquiera de los cuatro.</p>'
      '<div class="tres"><div class="card">Actividad: ______</div><div class="card">Fecha: ______</div><div class="card">Nivel que más se repite: ____</div></div>')
guia = pag('Matemáticas · 5.º y 6.º de primaria · Guía general', '¿Trabaja solo uno?', g1) + pag('Rúbrica', 'Rúbrica del criterio 8.2', g2)

docs = {'mates-8-2-guia-general': guia, 'mates-8-2-reto1-la-merienda-de-fin-de-ano': r1, 'mates-8-2-reto2-cada-uno-tiene-una-pista': r2}
with sync_playwright() as p:
    nav = p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if pathlib.Path('/opt/pw-browsers/chromium').exists() else p.chromium.launch()
    pg = nav.new_page(viewport={'width': 794, 'height': 1123})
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
