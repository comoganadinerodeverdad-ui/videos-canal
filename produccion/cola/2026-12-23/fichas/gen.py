# -*- coding: utf-8 -*-
# Fichas del carrusel del 23-dic «Ponle nombre y se calma» (emociones, familias y aula; sin criterio).
# Guía general (2 hojas) + Reto 1 «Mi rueda de emociones» (1 hoja) + Reto 2 «Tres frases para cuando me enfado» (1 hoja), como pide
# produccion/cola/2026-12-23/carrusel.md. Sin rosa ni coral. Uso: python3 gen.py  (desde cualquier carpeta del repo)
import base64, pathlib, subprocess, math
from playwright.sync_api import sync_playwright
AQUI = pathlib.Path(__file__).resolve().parent
REPO = next(p for p in AQUI.parents if (p / "reel_feedback" / "fonts").exists())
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


ICO = '''<svg class="ico" viewBox="0 0 90 80"><path d="M45 74C18 54 6 40 6 24C6 12 15 4 26 4c8 0 15 5 19 12c4-7 11-12 19-12c11 0 20 8 20 20c0 16-12 30-39 50z" fill="#C4A470" stroke="#F1EAD6" stroke-width="3"/></svg>'''
NVIMG = f'<img src="data:image/png;base64,{b64(REPO/"produccion"/"assets"/"logo_nv.png")}" style="width:30px;height:30px">'
PIE = f'<footer><span><b>La pizarra de Nico</b> · @la.pizarra.de.nico · Emociones · Para casa y para clase</span>{NVIMG}</footer>'
CRED = 'Me inspiro en Daniel J. Siegel y Tina Payne Bryson, «El cerebro del niño». Actividades: idea propia.'
def pag(tag, titulo, cuerpo): return f'<section class="pag"><header><span class="tag">{tag}</span><h1>{titulo}</h1>{ICO}{PIZ}</header><main>{cuerpo}</main>{PIE}</section>'
NF = '<div class="nf"><div>Nombre:</div><div>Fecha:</div></div>'
def reng(h): return f'<div class="renglones" style="flex:none;height:{h}px"></div>'
def num(n, c='#C4A470'): return f'<span class="num" style="background:{c}">{n}</span>'
PAL = ['Enfadado', 'frustrado', 'celoso', 'nervioso', 'decepcionado', 'cansado', 'emocionado', 'avergonzado']
COLR = ['#C4A470', '#F0CD5A', '#8FCFAE', '#8DBBD6']
CSS += '''
.chipsr span{display:inline-block;border:1.8px solid #1B261F;border-radius:14px;padding:3px 12px;margin:3px 4px 0 0;font-family:'Lora';font-weight:700;font-size:14px}
.frase{font-family:'Lora';font-weight:700;font-size:15px}
.no li{list-style:none}.no li:before{content:"✕ ";font-weight:700;color:#1B261F}
.marco{border:2px solid #C4A470;border-radius:12px;background:#fff;padding:10px 14px}
.lin{display:flex;align-items:flex-end;gap:10px;margin-top:9px;font-family:'Lora';font-weight:700;font-size:17px}.lin i{flex:1;border-bottom:1.5px solid #8a8a8a;height:22px}
.cuando{display:grid;grid-template-columns:1fr 1fr;gap:9px 14px}
.cuando div{background:#fff;border-radius:10px;padding:7px 12px 2px}.cuando b{font-family:'Lora';font-size:15px}
.tab2 td{height:34px;font-family:'Lora';font-weight:700;font-size:15px}.tab2 td.c{width:20%;text-align:center;font-size:20px}
'''

# ---------- GUÍA GENERAL ----------
PASOS = [('Conecta', 'Agáchate a su altura. Voz baja. Mano en el hombro o un abrazo, si lo quiere. Sin sermón.'),
         ('Ponle nombre', '«Estás enfadado porque has perdido y querías ganar.» Di lo que le pasa, con palabras sencillas. Sin juzgar.'),
         ('Espera y luego habla', 'Cuando respire más despacio, pregunta: «¿Qué te ayuda?» «¿Qué hacemos ahora con las fichas?»')]
g1 = ('<div class="card borde"><h3>Por qué pasa</h3>En plena rabieta, la parte que razona está apagada. <b>Primero se calma lo que siente. Después se razona.</b></div>'
      '<h3>Los tres pasos</h3>' + ''.join(f'<div class="card"><div class="paso">{num(i + 1, COLR[i + 1])}<div><h3>Paso {i + 1}: {a}</h3>{b}</div></div></div>' for i, (a, b) in enumerate(PASOS))
      + '<div class="dos"><div class="card"><h3>Frases que ayudan</h3><ul class="v frase">'
      + ''.join(f'<li>{x}</li>' for x in ['«Estás frustrado porque ibas ganando.»', '«Es normal.»', '«Estoy aquí.»', '«Cuando quieras, recogemos juntos.»', '«¿Qué te ayuda?»'])
      + '</ul></div><div class="card"><h3>Qué evitar</h3><ul class="no">'
      + ''.join(f'<li>{x}</li>' for x in ['«¡No es para tanto!»', '«¡Deja de llorar, es solo un juego!»', 'El sermón en plena rabieta.', 'Razonar antes de que se calme.', 'Juzgar lo que siente.', 'Usar las respiraciones como castigo.'])
      + '</ul></div></div>'
      '<div class="card" style="background:#F0CD5A"><h3>La rueda de nombres</h3><div class="chipsr">'
      + ''.join(f'<span style="background:{COLR[i % 4] if i % 4 != 1 else "#fff"}">{p}</span>' for i, p in enumerate(PAL))
      + '</div><p style="margin-top:7px"><b>Cuantas más palabras conoce, más fácil le es calmarse.</b></p></div>'
      '<div class="dos"><div class="card" style="background:#E9DCC4"><h3>✕ Antes</h3><span class="frase">«¡Deja de llorar, es solo un juego!»</span></div>'
      '<div class="card" style="background:#8FCFAE"><h3>✓ Después</h3><span class="frase">«Estás frustrado porque ibas ganando. Es normal. Estoy aquí. Cuando quieras, recogemos juntos.»</span></div></div>'
      f'<p><i>{CRED}</i></p>')
IDEAS = [('La rueda de nombres', 'Pegada en la nevera o en la pared de clase.', 'El adulto pega la rueda; cuando pasa algo, el niño señala una palabra y el adulto la repite.'),
         ('La frase de la semana', '«Me siento… porque…».', 'Una vez al día cada uno dice «Me siento… porque…»; los demás solo escuchan.'),
         ('Tres respiraciones', 'Cuatro segundos para coger aire y cuatro para soltarlo.', 'El adulto las hace a la vez que el niño, nunca como castigo.')]
rub = [('Pone nombre a lo que siente', '1', 'Dice «estoy mal» o señala sin palabra.', 'Usa una o dos palabras (enfadado, cansado).', 'Elige la palabra de la rueda que encaja.', 'Usa palabras finas (decepcionado, avergonzado).'),
       ('Lo liga a una situación', '1', 'No sabe decir cuándo le pasó.', 'Lo dice si se le pregunta.', 'Escribe cuándo lo ha sentido.', 'Cuenta además cómo se le pasó.'),
       ('Distingue lo que siente de lo que hace', '2', 'Mezcla «grito» con «enfadado».', 'Lo separa con ayuda.', 'Separa lo que siente de lo que hace.', 'Explica la diferencia con un ejemplo propio.'),
       ('Dice lo que necesita', '2', 'No sabe qué le ayuda.', 'Elige si se le dan opciones.', 'Completa «necesito…» con algo concreto.', 'Lo pide en el momento, sin que se le pregunte.')]
th = '<tr><th style="width:20%;background:#2D3E36;color:#fff">Qué se observa</th>' + ''.join(f'<th style="width:20%;background:{c}">{n}</th>' for n, c in [('1 · Empiezo', '#C4A470'), ('2 · Avanzo', '#F0CD5A'), ('3 · Lo consigo', '#8FCFAE'), ('4 · Brillo', '#8DBBD6')]) + '</tr>'
tr = ''.join(f'<tr style="height:92px"><td style="background:#2D3E36;color:#fff"><b>{r[0]}</b><br><small>Reto {r[1]}</small></td>' + ''.join(f'<td>{x}</td>' for x in r[2:]) + '</tr>' for r in rub)
g2 = ('<h3>Tres ideas para estas fiestas: quién hace qué</h3>'
      + ''.join(f'<div class="card"><div class="paso">{num(i + 1, COLR[i + 1])}<div><h3>{a}</h3><b>{b}</b><br>{c}</div></div></div>' for i, (a, b, c) in enumerate(IDEAS))
      + '<div class="dos"><div class="card" style="background:#8FCFAE"><h3>Reto 1 · Mi rueda de emociones</h3>Colorea y escribe cuándo ha sentido cada una.<br><b>Se observa:</b> cuántas palabras usa y si las liga a una situación.</div>'
        '<div class="card" style="background:#8DBBD6"><h3>Reto 2 · Tres frases para cuando me enfado</h3>Completa «Me siento… porque… necesito…».<br><b>Se observa:</b> si distingue lo que siente de lo que hace.</div></div>'
      f'<h3>Qué mirar (sin nota: es para conocerle mejor)</h3><table>{th}{tr}</table>'
      '<p><b>Cómo usarla:</b> hazlo en un momento tranquilo, nunca en plena rabieta. Si una palabra no la conoce, cuéntale una vez que la sentiste tú.</p>')
guia = pag('Emociones · Familias y aula · Guía general', 'Ponle nombre y se calma', g1) + pag('Guía general · 2 de 2: las ideas y qué mirar', 'Tres ideas y qué mirar', g2)

# ---------- PIEZAS COMUNES DE LOS RETOS ----------
def intro(reto, consiste, fijamos, nec):
    return (f'<div class="card borde"><b>El reto.</b> {reto}</div><div class="dos"><div class="card"><h3>En qué consiste</h3>{consiste}</div>'
            f'<div class="card"><h3>En qué nos vamos a fijar</h3><ul class="v">{"".join(f"<li>{x}</li>" for x in fijamos)}</ul></div></div>'
            f'<div class="chips"><b>Necesitas:</b>{"".join(f"<span>{x}</span>" for x in nec)}</div>')
def paso(n, t, ins, dentro='', crece=True):
    return f'<div class="card {"crece" if crece else ""}"><div class="paso">{num(n)}<div><h3>{t}</h3><p>{ins}</p></div></div>{dentro}</div>'
def tabla(cab, filas, alto=34):
    return '<table><tr>' + ''.join(f'<th style="width:{w}">{c}</th>' for c, w in cab) + '</tr>' + ''.join(
        f'<tr style="height:{alto}px">' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in filas) + '</table>'
def revision(items): return tabla([('Mira y marca', '40%'), ('Sí', '10%'), ('A mejorar', '14%'), ('Lo que dice el adulto o el compañero', '36%')], [[x, '', '', ''] for x in items], 50)
def antes(l): return '<div class="antes"><h3>Antes de terminar</h3>' + ''.join(f'<span>{x}</span>' for x in l) + '</div>'
def mt(h): return f'<div style="margin-top:9px">{h}</div>'
RENG = '<div class="renglones"></div>'
NORMAS = ['Se hace en un momento tranquilo, nunca en plena rabieta.', 'Lo que siente no se corrige: se escucha.',
          'El adulto repite la palabra que el niño señala.', 'Nadie se ríe de lo que cuenta otro.']
def guia_adulto(reto, titulo, deva, dur, agr, imp, material, previa, pasos, observar, ejemplo, nosale):
    p1 = (f'<div class="card borde"><b>De qué va.</b> {deva}</div><div class="tres"><div class="osc"><h3>Duración</h3>{dur}</div><div class="osc"><h3>Agrupamiento</h3>{agr}</div><div class="osc"><h3>Impresión</h3>{imp}</div></div>'
          f'<div class="dos"><div class="card"><h3>Material</h3><ul>{"".join(f"<li>{x}</li>" for x in material)}</ul></div><div class="card"><h3>Preparación previa</h3><ol>{"".join(f"<li>{x}</li>" for x in previa)}</ol></div></div>'
          f'<div class="card borde"><h3>Cuatro normas</h3><ul class="v">{"".join(f"<li>{x}</li>" for x in NORMAS)}</ul></div>'
          '<div class="card" style="background:#F0CD5A"><h3>Si llega en plena rabieta</h3>Primero los tres pasos: conecta, ponle nombre, espera y luego habla. La ficha, otro día.</div>'
          f'<p><i>{CRED}</i></p>')
    p2 = ''.join(f'<div class="card"><div class="paso">{num(i)}<div><h3>{n}<span class="pill">{m}</span><span class="pill">Rato {r}</span></h3><b>Tú:</b> {tu}<br><b>El niño o la niña:</b> {al}<br><i><b>Ojo:</b> {ojo}</i></div></div></div>'
                 for i, (n, m, r, tu, al, ojo) in enumerate(pasos, 1))
    p3 = ('<h3>Qué observar</h3>' + tabla([('Qué miras', '24%'), ('Lo consigue (nivel 3) se ve así', '40%'), ('Necesita ayuda si…', '36%')], observar, 70)
          + f'<div class="dos"><div class="card"><h3>Un buen ejemplo</h3>{ejemplo}</div><div class="card"><h3>Si algo no sale</h3><ul>{"".join(f"<li>{x}</li>" for x in nosale)}</ul></div></div>'
          + '<p><b>Anota el nivel en la tabla de la guía general. No es un examen: sirve para conocerle mejor y elegir la siguiente palabra que le vas a enseñar.</b></p>')
    return (pag(f'Reto {reto} · Guía del adulto · 1 de 3: Preparación', f'Guía del adulto: {titulo}', p1)
            + pag(f'Reto {reto} · Guía del adulto · 2 de 3: Paso a paso', titulo, p2)
            + pag(f'Reto {reto} · Guía del adulto · 3 de 3: Qué observar y cómo ayudar', titulo, p3))
def t(n, h): return f'Reto {n} · Emociones · Hoja {h}'

# ---------- RETO 1: MI RUEDA DE EMOCIONES ----------
def rueda_svg(r=150, recorta=False):
    cx = cy = r + 14; out = ''
    if recorta: out += f'<circle cx="{cx}" cy="{cy}" r="{r + 10}" fill="none" stroke="#1B261F" stroke-width="2" stroke-dasharray="7 6"/><text x="{cx + r * .72}" y="{cy - r * .72 - 8}" font-size="22">✂</text>'
    for i, p in enumerate(PAL):
        a0, a1 = math.radians(-90 - 22.5 + i * 45), math.radians(-90 + 22.5 + i * 45)
        x0, y0, x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0), cx + r * math.cos(a1), cy + r * math.sin(a1)
        out += f'<path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}Z" fill="#fff" stroke="#1B261F" stroke-width="2.5"/>'
        am = math.radians(-90 + i * 45); tx_, ty_ = cx + r * .62 * math.cos(am), cy + r * .62 * math.sin(am)
        rot = -90 + i * 45
        if 90 < rot % 360 < 270: rot += 180
        fs = round(r / 128 * (12 if len(p) > 9 else 14), 1)
        out += f'<text x="{tx_:.1f}" y="{ty_:.1f}" font-family="Lora" font-weight="700" font-size="{fs}" text-anchor="middle" dominant-baseline="middle" transform="rotate({rot:.0f} {tx_:.1f} {ty_:.1f})">{p}</text>'
    rc = r * .26; f2 = round(r / 128 * 11, 1)
    out += f'<circle cx="{cx}" cy="{cy}" r="{rc:.0f}" fill="#C4A470" stroke="#1B261F" stroke-width="2.5"/><text x="{cx}" y="{cy - f2 * .5:.0f}" font-family="Lora" font-weight="700" font-size="{f2}" text-anchor="middle">¿Cómo</text><text x="{cx}" y="{cy + f2 * .9:.0f}" font-family="Lora" font-weight="700" font-size="{f2}" text-anchor="middle">me siento?</text>'
    return f'<svg viewBox="0 0 {2 * r + 28} {2 * r + 28}" style="display:block;height:{2 * r + 28}px;margin:0 auto">{out}</svg>'
T1 = 'Mi rueda de emociones'
h1 = pag(t(1, '1 de 4: Colorea la rueda'), T1, NF + intro(
        'En casa o en clase vamos a tener una <b>rueda de nombres</b> para las emociones. ¡La vas a hacer tú!',
        'Colorea cada emoción de la rueda y escribe cuándo la has sentido. Después la pegas en la nevera o en la pared de clase.',
        ['Que conoces el nombre de cada emoción.', 'Que recuerdas cuándo la sentiste.', 'Que lo cuentas con tus palabras.'],
        ['lápices de colores', 'lápiz', 'tijeras', 'un adulto que escuche'])
    + paso(1, 'Colorea la rueda', 'Elige un color para cada emoción. Lee la palabra en voz alta mientras la coloreas.', rueda_svg(150), False))
h2 = pag(t(1, '2 de 4: ¿Cuándo lo sentiste?'), T1, NF
    + paso(2, '¿Cuándo lo sentiste?', 'Escribe una vez que sentiste cada emoción: dónde estabas y qué pasó. Si no te acuerdas de alguna, déjala para otro día.', '', False)
    + '<div class="cuando" style="flex:1">' + ''.join(f'<div style="display:flex;flex-direction:column"><b>{p.capitalize()}:</b> lo sentí cuando…<div class="renglones" style="flex:1"></div></div>' for p in PAL) + '</div>')
h3 = pag(t(1, '3 de 4: Lo compartimos'), T1, NF
    + paso(3, 'Señala y cuenta', 'Enseña tu rueda a un adulto. Señala una emoción y cuéntale cuándo la sentiste. El adulto repite la palabra. Después, revisad juntos la ficha.',
           mt(revision(['¿He coloreado las ocho emociones?', '¿He escrito cuándo sentí cada una?', '¿He contado qué pasó, no solo «estaba mal»?', '¿He leído las palabras en voz alta?'])), False)
    + paso(4, 'Una emoción que no estaba en la rueda', '¿Conoces otra palabra para lo que sientes? Escríbela y cuenta cuándo la sentiste.', RENG.replace('renglones"', 'renglones" style="flex:none;height:120px"'), False)
    + '<div class="card crece"><h3>Lo que voy a añadir o cambiar</h3>' + RENG + '</div>')
h4 = pag(t(1, '4 de 4: Mi rueda para la nevera'), T1, NF
    + paso(5, 'Mi rueda para la nevera', 'Colorea esta rueda igual que la primera, recórtala por la línea de puntos y pégala en la nevera o en la pared de clase.', rueda_svg(196, True), False)
    + '<div class="card"><div class="lin" style="margin-top:0">Hoy me siento<i></i></div><div class="lin">porque<i></i></div></div>'
    + antes(['He coloreado toda la rueda.', 'La he recortado por la línea.', 'La he pegado donde se ve.', 'Sé señalar cómo me siento.', 'He leído todas las palabras.', 'Se la he enseñado a alguien.']))
g1r = guia_adulto(1, T1,
    'El niño colorea una rueda con ocho nombres de emociones, escribe cuándo ha sentido cada una y hace una segunda rueda para la nevera o la pared de clase. Cuantas más palabras conoce, más fácil le es calmarse.',
    'Dos ratos de 20 minutos (dos tardes en casa o dos sesiones en clase).', 'Individual, con un adulto que escucha. En clase, en parejas para compartir.', 'Hojas 1 a 4 por niño, en A4. La hoja 4, mejor en cartulina.',
    ['Lápices de colores y lápiz.', 'Tijeras y cinta o imán.', 'Esta guía y la guía general.'],
    ['Lee la rueda en voz alta y piensa un ejemplo tuyo para dos emociones.', 'Elige un momento tranquilo, lejos de una rabieta.', 'Decide dónde se pegará la rueda (nevera o pared de clase).'],
    [('Colorea la rueda', '10 min', 1, 'Lee cada palabra en voz alta y pon tú un ejemplo corto de una.', 'Colorea y repite las palabras.', 'Si una palabra es nueva, explícala con una situación, no con una definición.'),
     ('¿Cuándo lo sentiste?', '15 min', 1, 'Pregunta «¿dónde estabas?, ¿qué pasó?». Si no escribe aún, escribe tú lo que te dicta.', 'Escribe una vez que sintió cada emoción.', 'No corrijas lo que siente: si dice que se enfadó por algo pequeño, vale.'),
     ('Señala y cuenta', '10 min', 2, 'Escucha, repite la palabra que señala y revisad juntos la tabla.', 'Señala una emoción, la cuenta y marca la revisión.', 'Repetir la palabra es la clave: así la hace suya.'),
     ('Mi rueda para la nevera', '10 min', 2, 'Ayuda a recortar y a pegarla donde se vea.', 'Colorea, recorta y la pega.', 'A partir de hoy, cuando pase algo, pídele que señale la palabra en la rueda.')],
    [['Nombra la emoción', 'Elige la palabra de la rueda que encaja con lo que siente.', 'Dice «estoy mal» o no encuentra la palabra.'],
     ['La liga a una situación', 'Escribe o cuenta cuándo la sintió y qué pasó.', 'No recuerda ninguna vez o se queda en «siempre».'],
     ['La cuenta con sus palabras', 'Explica lo que pasó con una frase completa.', 'Contesta solo «sí» o «no».'],
     ['Usa la rueda después', 'Señala la rueda cuando le pasa algo.', 'No la mira; recuérdasela en un momento tranquilo.']],
    '«<b>Decepcionado:</b> lo sentí cuando no pudimos ir al parque porque llovía y yo tenía muchas ganas.»',
    ['Si no quiere contar algo, no insistas: escribe solo la palabra.', 'Si mezcla emociones, vale: a veces se siente más de una.', 'Si se agobia, haz tres respiraciones juntos y seguid otro día.'])
r1 = h1 + h2 + h3 + h4 + g1r

# ---------- RETO 2: TRES FRASES PARA CUANDO ME ENFADO ----------
T2 = 'Tres frases para cuando me enfado'
def marco(n, alto=False):
    return (f'<div class="marco" style="display:flex;gap:14px;align-items:center{";flex:1" if alto else ""}">{num(n, COLR[n])}<div style="flex:1">'
            '<div class="lin" style="margin-top:0">Me siento<i></i></div><div class="lin">porque<i></i></div><div class="lin"><i></i></div><div class="lin">Necesito<i></i></div><div class="lin"><i></i></div></div></div>')
SORT = ['enfadado', 'tiro las fichas', 'nervioso', 'grito', 'decepcionado', 'doy un portazo', 'celoso', 'lloro']
def sort_tabla(items):
    return '<div class="dos" style="margin-top:7px">' + ''.join('<table class="tab2"><tr><th>Palabra</th><th style="text-align:center">Lo siento</th><th style="text-align:center">Lo hago</th></tr>'
        + ''.join(f'<tr><td>{x}</td><td class="c">☐</td><td class="c">☐</td></tr>' for x in g) + '</table>' for g in (items[:4], items[4:])) + '</div>'
k1 = pag(t(2, '1 de 4: Lo siento o lo hago'), T2, NF + intro(
        'Cuando nos enfadamos, a veces no sabemos explicar lo que nos pasa. Vas a preparar <b>tres frases</b> para decirlo.',
        'Completa la frase <b>«Me siento… porque… necesito…»</b> para tres veces que te enfadaste.',
        ['Que distingues lo que sientes de lo que haces.', 'Que dices por qué te sientes así.', 'Que pides lo que necesitas.'],
        ['lápiz', 'tu rueda de emociones', 'un adulto que escuche'])
    + paso(1, '¿Lo siento o lo hago?', 'Marca con una ✓. <b>Lo que siento</b> va por dentro; <b>lo que hago</b> se ve por fuera.', sort_tabla(SORT), False)
    + '<div class="card crece"><h3>Escribe otra cosa que sientes y otra que haces cuando te enfadas</h3>' + RENG + '</div>')
k2 = pag(t(2, '2 de 4: Mis dos primeras frases'), T2, NF
    + '<div class="card" style="background:#F0CD5A"><h3>Un ejemplo</h3><span class="frase">Me siento <u>frustrado</u> porque <u>perdí en el parchís cuando iba ganando</u>. Necesito <u>un abrazo y un rato tranquilo</u>.</span></div>'
    + paso(2, 'Piensa en dos veces que te enfadaste', 'Completa una frase para cada una. Busca en la rueda la palabra que mejor encaja.', '', False)
    + marco(1, True) + marco(2, True))
k3 = pag(t(2, '3 de 4: La tercera y la revisamos'), T2, NF
    + paso(3, 'La tercera vez', 'Piensa en otra vez, en casa, en clase o en el recreo.', '', False) + marco(3)
    + paso(4, 'Lo revisamos juntos', 'Lee tus tres frases en voz alta a un adulto o a un compañero. Revisad juntos la tabla.',
           mt(revision(['¿He dicho lo que siento, no lo que hago?', '¿He dicho por qué me siento así?', '¿He dicho lo que necesito?', '¿Lo puedo decir en voz alta?'])), False)
    + '<div class="card crece"><h3>Lo que voy a cambiar</h3>' + RENG + '</div>')
AYUDA = ['un abrazo', 'tres respiraciones', 'un rato tranquilo', 'beber agua', 'contarlo', 'dibujar', 'apretar un cojín', 'salir a andar']
k4 = pag(t(2, '4 de 4: Mi frase para la próxima vez'), T2, NF
    + paso(5, 'Mi frase para la próxima vez', 'Elige la frase que más te sirve y cópiala en la tarjeta. Recórtala y guárdala donde la veas.',
           '<div style="margin-top:10px;border:2.5px dashed #1B261F;border-radius:14px;padding:12px 18px;background:#fff"><b style="font-size:15px">✂ Mi frase</b>'
           '<div class="lin">Me siento<i></i></div><div class="lin">porque<i></i></div><div class="lin"><i></i></div><div class="lin">Necesito<i></i></div></div>', False)
    + paso(6, 'Lo que me ayuda a calmarme', 'Rodea lo que te ayuda. Añade otra cosa si quieres.',
           '<div class="chipsr" style="margin-top:8px">' + ''.join(f'<span style="background:{COLR[i % 4]};font-size:16px;padding:6px 14px">{x}</span>' for i, x in enumerate(AYUDA)) + '</div><div class="lin">Otra cosa:<i></i></div>', False)
    + '<div class="card crece"><h3>Dibuja cómo te sientes cuando ya te has calmado</h3></div>'
    + antes(['He escrito tres frases.', 'Cada frase dice lo que siento.', 'Cada frase dice lo que necesito.', 'He elegido mi frase.', 'La he recortado.', 'Sé decirla en voz alta.']))
g2r = guia_adulto(2, T2,
    'El niño aprende a separar lo que siente de lo que hace y prepara tres frases «Me siento… porque… necesito…» para usarlas la próxima vez que se enfade.',
    'Dos ratos de 20 minutos.', 'Individual, con un adulto que escucha. En clase, en parejas para revisar.', 'Hojas 1 a 4 por niño, en A4.',
    ['Lápiz y tijeras.', 'La rueda de emociones del reto 1.', 'Esta guía y la guía general.'],
    ['Prepara un ejemplo tuyo de «Me siento… porque… necesito…».', 'Elige un momento tranquilo.', 'Ten a mano la rueda de nombres.'],
    [('¿Lo siento o lo hago?', '10 min', 1, 'Pon un ejemplo: «enfadado» va por dentro, «grito» se ve por fuera.', 'Marca cada palabra y añade una suya.', 'Si duda, pregúntale: «¿eso se ve o va por dentro?».'),
     ('Mis dos primeras frases', '10 min', 1, 'Leed juntos el ejemplo y ayúdale a recordar dos veces.', 'Completa dos frases.', 'En «necesito» vale algo pequeño: un abrazo, agua, un rato solo.'),
     ('La tercera y la revisamos', '10 min', 2, 'Escucha las tres frases en voz alta y revisad la tabla.', 'Escribe la tercera y revisa.', 'Si escribe lo que hizo en lugar de lo que sintió, vuelve a la hoja 1.'),
     ('Mi frase para la próxima vez', '10 min', 2, 'Ayuda a elegir y a recortar la tarjeta.', 'Elige su frase, rodea lo que le ayuda y dibuja.', 'La próxima vez que se enfade, después de calmarse, recuérdale su frase.')],
    [['Distingue sentir y hacer', 'Separa «enfadado» de «grito» sin ayuda.', 'Pone lo que hizo cuando se le pregunta qué sintió.'],
     ['Dice por qué', 'Explica qué pasó con una frase completa.', 'Se queda en «porque sí» o culpa a otro sin contar qué pasó.'],
     ['Dice lo que necesita', 'Completa «necesito…» con algo concreto.', 'No sabe qué pedir; dale dos o tres opciones.'],
     ['Lo usa en el momento', 'Usa su frase después de calmarse.', 'Aún no la usa: recuérdasela con calma.']],
    '«Me siento <b>celoso</b> porque mi hermano ha jugado con mi juguete nuevo. Necesito que me pregunte antes.»',
    ['Si le cuesta escribir, que lo diga y escribe tú.', 'Si no quiere recordar algo que le enfadó, usad un ejemplo inventado.', 'Si se enfada mientras lo hace, para: primero los tres pasos.'])
r2 = k1 + k2 + k3 + k4 + g2r

docs = {'emociones-ponle-nombre-guia-general': guia, 'emociones-reto1-mi-rueda-de-emociones': r1, 'emociones-reto2-tres-frases-para-cuando-me-enfado': r2}
with sync_playwright() as p:
    nav = p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if pathlib.Path('/opt/pw-browsers/chromium').exists() else p.chromium.launch()
    pg = nav.new_page(viewport={'width': 794, 'height': 1123})
    for nombre, cuerpo in docs.items():
        h = f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{cuerpo}'
        pg.set_content(h); pg.evaluate('document.fonts.ready'); pg.emulate_media(media='print')
        pg.evaluate('''()=>{const raya=(p,css)=>{const d=document.createElement('div');d.style.cssText='position:absolute;'+css;p.appendChild(d)};
          document.querySelectorAll('.renglones').forEach(e=>{e.style.position='relative';e.style.overflow='hidden';const h=e.clientHeight;
          for(let y=27;y<h;y+=28)raya(e,`left:0;right:0;top:${y}px;border-top:1.5px solid #b9b9b9`)})}''')
        mal = pg.evaluate('''()=>[...document.querySelectorAll('.pag')].map((s,i)=>{const m=s.querySelector('main');let max=0;
          m.querySelectorAll('*').forEach(e=>{if(!e.closest('svg'))max=Math.max(max,e.getBoundingClientRect().bottom)});
          const o=[...m.querySelectorAll('.card,.marco')].some(e=>e.scrollHeight>e.clientHeight+3);
          return [i+1,Math.round(max-m.getBoundingClientRect().bottom),o]}).filter(x=>x[1]>0||x[2])''')
        print(nombre, 'desbordes:', mal)
        pg.pdf(path=str(AQUI/f'{nombre}.pdf'), format='A4', print_background=True)
