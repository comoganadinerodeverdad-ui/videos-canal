# -*- coding: utf-8 -*-
# Librería de fichas (cabecera, pie, cajas, rúbrica, guía del maestro y render). Basada en ejemplos/gen_mates_7_2.py.
import base64, pathlib, subprocess
from playwright.sync_api import sync_playwright
AQUI = pathlib.Path(__file__).resolve().parent
ROOT = AQUI.parent  # raíz del repo (fichas_plantilla/..)
LOGO = ROOT/'carrusel_plantilla'/'assets'/'logo_nv.png'
def b64(p): return base64.b64encode(p.read_bytes()).decode()
F = ROOT/'carrusel_plantilla'/'fonts'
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

NVIMG = f'<img src="data:image/png;base64,{b64(LOGO)}" style="width:30px;height:30px">'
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
def t(n, h, tipo='Resolución de problemas'): return f'Reto {n} · {tipo} · Hoja {h}'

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

def render(docs, salida):
    """docs: {nombre: html_cuerpo}. Escribe <salida>/<nombre>.pdf (A4) y avisa de desbordes."""
    from playwright.sync_api import sync_playwright
    pathlib.Path(salida).mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch(**({'executable_path': '/opt/pw-browsers/chromium'} if pathlib.Path('/opt/pw-browsers/chromium').exists() else {}))
        pg = nav.new_page(viewport={'width': 794, 'height': 1123})
        for nombre, cuerpo in docs.items():
            pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{cuerpo}'); pg.evaluate('document.fonts.ready'); pg.emulate_media(media='print')
            pg.evaluate('''()=>{const raya=(p,css)=>{const d=document.createElement('div');d.style.cssText='position:absolute;'+css;p.appendChild(d)};
              document.querySelectorAll('.renglones,.cuadricula').forEach(e=>{e.style.position='relative';e.style.overflow='hidden';const h=e.clientHeight,w=e.clientWidth;
              if(e.classList.contains('renglones')){for(let y=31;y<h;y+=32)raya(e,`left:0;right:0;top:${y}px;border-top:1.5px solid #b9b9b9`)}
              else{for(let y=0;y<h;y+=22)raya(e,`left:0;right:0;top:${y}px;border-top:1px solid #c9c9c9`);for(let x=0;x<w;x+=22)raya(e,`top:0;bottom:0;left:${x}px;border-left:1px solid #c9c9c9`)}})}''')
            mal = pg.evaluate('''()=>[...document.querySelectorAll('.pag')].map((s,i)=>{const m=s.querySelector('main');let max=0;
              m.querySelectorAll('*').forEach(e=>{if(!e.closest('svg'))max=Math.max(max,e.getBoundingClientRect().bottom)});
              const o=[...m.querySelectorAll('.card,.rejilla,.caja')].some(e=>e.scrollHeight>e.clientHeight+3);
              return [i+1,Math.round(max-m.getBoundingClientRect().bottom),o]}).filter(x=>x[1]>0||x[2])''')
            print(nombre, 'desbordes:', mal)
            pg.pdf(path=str(pathlib.Path(salida)/f'{nombre}.pdf'), format='A4', print_background=True)
        nav.close()
