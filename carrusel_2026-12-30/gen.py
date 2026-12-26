# -*- coding: utf-8 -*-
"""Carrusel 30-dic «Primero adivina» (Conocimiento del medio 5.º y 6.º, criterio 2.1).
Texto APROBADO por Nico (26-dic, propuesta C) en produccion/cola/2026-12-30/carrusel.md: va tal cual, sin cambiar palabras.
Criterio 2.1: texto de la tabla del Decreto 66/2022 (Drive de Nico); pendiente de cotejar con el BOC n.º 135.
Estilo, iconos y captura de carrusel_plantilla/ (diseño a 540×675 px CSS, captura a escala 2 = 1080×1350).
Uso: python3 gen.py [respaldo] → slides.html;  node ../carrusel_plantilla/capturar.js .  → carrusel/01–10.jpg
Lleva la línea de fichas y web en la diapositiva 10."""
import os, sys, html, math
CAR = os.path.dirname(os.path.abspath(__file__))
PL = os.path.join(CAR, '..', 'carrusel_plantilla')
RESPALDO = 'respaldo' in sys.argv
def R(p): return os.path.relpath(os.path.join(PL, p), CAR)
def IC(n, w, extra=''):
    pos = '' if ('left:' in extra or 'right:' in extra) else 'position:relative;'
    return f'<img class=ico src="{R("iconos/" + n + ".png")}" style="{pos}width:{w}px;height:{w}px;{extra}">'
SOMBRA = 'filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))'
def IMG(n, estilo): return f'<img src="{R("assets/" + n)}" style="position:absolute;{estilo}">'
def PJ(n, estilo): return IMG(n + '.png', f'{estilo};z-index:4;{SOMBRA}')
def e(t): return html.escape(t, quote=False)
def etiqueta(t, top=20): return f'<div class=etq style="top:{top}px"><i></i><span>{e(t)}</span><i></i></div>'
def titulo(a, b='', top=22, tam=40):
    return f'<div class=tit style="top:{top}px;font-size:{tam}px">{e(a)}{"<br><em>" + e(b) + "</em>" if b else ""}</div>'
def paso_tag(n, top=24): return f'<div class=ptag style="top:{top}px">JUEGO {n}</div>'
S = []
def card(txt, top, cls='tarj', extra='', bg=None):
    st = f'top:{top}px;height:auto;' + (f'background-color:{bg};' if bg else '') + extra
    return f'<div class="papel {cls}" style="{st}"><p class=grande>{e(txt)}</p></div>'

# 1 · PORTADA
S.append(f"""{etiqueta('LA PIZARRA DE NICO')}
<div class=portada-col style="top:40px;height:430px">
 <div class="papel portada"><div class=ln>PRIMERO</div><div class="ln oro">ADIVINA</div></div>
 <div class=pildora-p><b>MEDIO 5.º Y 6.º</b><br>CRITERIO 2.1</div>
</div>
{PJ('maestro_senala', 'right:150px;bottom:0;height:136px')}{PJ('nina_piensa', 'right:50px;bottom:2px;height:110px')}
<div class=desliza style="left:150px;bottom:40px">DESLIZA <b>→</b></div>""")

# 2 · GANCHO
S.append(f"""{card('¿Flota o se hunde? Antes de mirar, apuesta.', 40, 'tarj', 'padding-right:150px;', '#F1EAD6')}
{IC('globo', 140, 'right:30px;top:250px;transform:rotate(-6deg)')}
{PJ('nino_piensa', 'left:70px;bottom:0;height:260px')}""")

# 3 · EL CRITERIO (texto literal + seis piezas)
PIEZAS = ['Formular preguntas', 'Realizar predicciones', 'Razonadas', 'Sobre el medio', 'Mostrando curiosidad', 'Manteniéndola']
pz = ''.join(f'<span><em>{i + 1}</em>{e(t)}</span>' for i, t in enumerate(PIEZAS))
S.append(f"""<div class=ptag style="top:16px">CRITERIO 2.1</div>
{card('Formular preguntas y realizar predicciones razonadas sobre el medio natural, social o cultural mostrando y manteniendo la curiosidad.', 60, 'tarj', '', '#F1EAD6')}
<div class=piezas>{pz}</div>
{PJ('maestro_explica', 'right:30px;bottom:0;height:150px')}""")

# 4 · TRES PASOS
S.append(f"""{card('Tres pasos para cada experimento:', 40, 'tarj', '', '#F1EAD6')}
<div class="filas2" style="top:150px;left:26px;right:26px;gap:16px">
 <div class=fila2 style="background:#8FCFAE"><em>1</em><b>Predigo con un «porque».</b></div>
 <div class=fila2 style="background:#8DBBD6"><em>2</em><b>Observo.</b></div>
 <div class=fila2 style="background:#F0CD5A"><em>3</em><b>Explico qué cambió.</b></div>
</div>
{PJ('nina_feliz', 'right:40px;bottom:0;height:190px')}""")

# 5 · ACTIVIDAD 1
S.append(f"""<div class=ptag style="top:16px">ACTIVIDAD 1 · ¿FLOTA O SE HUNDE?</div>
{card('Seis objetos, tabla de predicción por parejas; se prueba y se compara.', 70, 'tarj', '', '#8FCFAE')}
{IC('matraz', 150, 'right:40px;top:300px;transform:rotate(6deg)')}
{PJ('nino_feliz', 'left:60px;bottom:0;height:250px')}""")

# 6 · ACTIVIDAD 2
S.append(f"""<div class=ptag style="top:16px">ACTIVIDAD 2 · EL HIELO</div>
{card('¿Se derrite antes en agua dulce o en agua salada? Predicen, miden el tiempo y explican.', 70, 'tarj', '', '#8DBBD6')}
{IC('termometro', 150, 'right:40px;top:330px;transform:rotate(-6deg)')}
{PJ('nina_tableta', 'left:60px;bottom:0;height:240px')}""")

# 7 · ACTIVIDAD 3
S.append(f"""<div class=ptag style="top:16px">ACTIVIDAD 3 · LA RAMPA</div>
{card('¿Qué material resbala más? Predicen el orden y prueban.', 70, 'tarj', '', '#F0CD5A')}
{IC('escalera', 150, 'right:40px;top:320px;transform:rotate(-8deg)')}
{PJ('nino_tableta', 'left:60px;bottom:0;height:240px')}""")

# 8 · QUIÉN HACE QUÉ
S.append(f"""<div class=ptag style="top:16px">QUIÉN HACE QUÉ</div>
<div class="papel bocata grande2" style="left:26px;right:26px;top:70px;height:auto;font-size:25px;background-color:#8DBBD6">La pareja escribe «Creo que… porque…»; un alumno prueba y el otro anota; el maestro pregunta «¿qué ha cambiado tu idea?».</div>
{PJ('maestro_saludo', 'right:40px;bottom:0;height:250px')}""")

# 9 · QUÉ SE OBSERVA
S.append(f"""<div class=ptag style="top:16px">QUÉ SE OBSERVA</div>
{card('Que la razón sea posible, aunque la predicción falle. Equivocarse no resta.', 70, 'tarj', '', '#F1EAD6')}
{IC('bombilla', 150, 'right:30px;top:330px;transform:rotate(-6deg)')}
{PJ('nina_feliz', 'left:50px;bottom:0;height:230px')}""")

# 10 · CIERRE
S.append(f"""{etiqueta('LA PIZARRA DE NICO')}
<div class=preg style="top:56px;font-size:46px"><div>¿Qué dejarías</div><div class=oro>caer tú?</div></div>
<div class=cuenta style="top:250px">Cuéntamelo 👇</div>
<div class=gratis style="top:300px;font-size:30px">Fichas gratis: lapizarradenico.netlify.app</div>
<div class=guarda style="left:30px;top:430px;font-size:18px">Guárdalo para el aula</div>
<div class=pie style="bottom:40px;left:30px;right:100px;font-size:12px;line-height:1.45">Me inspiro en Richard White y Richard Gunstone, «Probing Understanding». Aplicación a primaria: idea propia.</div>""")

# línea de tiza que cruza las 10 diapositivas
pts = [f'{k},{650 + 9 * math.sin(k / 170) + 4 * math.sin(k / 53):.1f}' for k in range(0, 5401, 30)]
LINEA = f'<polyline points="{" ".join(pts)}" fill="none" stroke="#C4A470" stroke-width="3.2" stroke-dasharray="2 9" stroke-linecap="round" opacity=".8"/>'

EXTRA = '''
.ptag{white-space:nowrap}
.piezas{position:absolute;left:26px;right:26px;top:470px;display:flex;flex-wrap:wrap;gap:8px}
.piezas span{display:flex;align-items:center;gap:6px;background:#F1EAD6;border:2px solid #1B261F;border-radius:999px;padding:4px 12px 5px 4px;font-family:Poppins,sans-serif;font-weight:700;font-size:15px;color:#1B261F}
.piezas em{width:26px;height:26px;border-radius:50%;background:#1B261F;color:#F0CD5A;font-style:normal;display:flex;align-items:center;justify-content:center;font-family:Lora,serif;font-size:15px}

.ptag{position:absolute;left:50%;transform:translateX(-50%);background:#C4A470;color:#1B261F;border:2.5px solid #1B261F;border-radius:999px;font-weight:800;font-size:15px;letter-spacing:2px;padding:3px 16px;box-shadow:0 3px 0 #1B261F}
.bocata{padding:16px 22px;font-family:Lora,serif;font-weight:700;font-size:30px;line-height:1.2}
.bocata:after{content:"";position:absolute;left:46px;bottom:-17px;width:30px;height:30px;background:inherit;background-blend-mode:multiply;border-right:2px solid rgba(27,38,31,.55);border-bottom:2px solid rgba(27,38,31,.55);transform:rotate(45deg);border-radius:0 0 6px 0}
.bocata .quien{display:block;font-family:Poppins;font-weight:700;font-size:16px;color:#5a5040;margin-bottom:2px}
.grande2{font-size:30px;line-height:1.24}
.remate2{position:absolute;left:26px;right:26px;font-family:Lora,serif;font-weight:700;font-size:30px;color:#E5836F;text-shadow:0 3px 0 rgba(0,0,0,.3);text-align:center}
.tit2{position:absolute;left:26px;right:26px;font-family:Lora,serif;font-weight:700;font-size:38px;color:#F0CD5A;text-align:center;text-shadow:0 3px 0 rgba(0,0,0,.25)}
.tarj{left:26px;right:26px;padding:18px 22px}
.tarj .grande{font-family:Lora,serif;font-weight:700;font-size:28px;line-height:1.25}
.tarj .media{font-family:Lora,serif;font-weight:700;font-size:24px;line-height:1.3}
.media2{position:absolute;left:26px;right:26px;font-family:Lora,serif;font-weight:700;font-size:26px;color:#F1EAD6;text-shadow:0 3px 0 rgba(0,0,0,.25)}
.chips2{position:absolute;left:26px;right:26px;display:flex;flex-direction:column;gap:14px}
.chip2{align-self:flex-start;border:3px solid #1B261F;border-radius:999px;padding:8px 20px 10px;font-family:Lora,serif;font-weight:700;font-size:26px;color:#1B261F;box-shadow:0 4px 0 #1B261F}
.filas2{position:absolute;display:flex;flex-direction:column;gap:10px}
.fila2{display:flex;align-items:center;gap:14px;border-radius:14px;padding:16px 18px;background-image:url(PAPELX)!important;background-blend-mode:multiply;box-shadow:0 3px 0 rgba(0,0,0,.15),0 6px 12px rgba(0,0,0,.22)}
.fila2 em{flex:none;width:40px;height:40px;border-radius:50%;background:#1B261F;color:#F0CD5A;font-style:normal;font-family:Lora,serif;font-weight:700;font-size:20px;display:flex;align-items:center;justify-content:center}
.fila2 b{font-family:Lora,serif;font-size:26px;line-height:1.22;font-weight:700}
.preg2{position:absolute;left:24px;right:24px;text-align:center;font-family:Lora,serif;font-weight:700;font-size:38px;line-height:1.15;color:#F1EAD6;text-shadow:0 3px 0 rgba(0,0,0,.25)}
.preg2 span{color:#F0CD5A;font-size:30px}
.gratis{position:absolute;left:0;right:0;text-align:center;font-family:Lora,serif;font-weight:700;font-size:30px;color:#F0CD5A;text-shadow:0 3px 0 rgba(0,0,0,.25)}
.cuenta{position:absolute;left:0;right:0;text-align:center;font-family:Lora,serif;font-weight:700;font-size:34px;color:#F1EAD6}
.guarda{position:absolute;background:#F0CD5A;border:2.5px solid #1B261F;border-radius:14px;padding:8px 16px;font-family:Lora,serif;font-weight:700;font-size:20px;transform:rotate(-2deg);box-shadow:0 4px 0 #1B261F}
'''
css = open(os.path.join(PL, 'estilo.css'), encoding='utf-8').read() + EXTRA
css = css.replace('FUENTES/', R('fonts') + '/').replace('PIZARRA', R('assets/pizarra.jpg')).replace('PAPELX', R('assets/papel.png')).replace('PAPEL', R('assets/papel.png')).replace('LOGO', R('assets/logo_nv.png'))
out = f'<!doctype html><meta charset=utf-8><style>{css}</style><body>'
for i, b in enumerate(S):
    piz = ''
    if i == 0: piz = IMG('mascot.png', 'left:36px;bottom:16px;width:104px;z-index:6;transform:rotate(-5deg)')
    if i == 9: piz = IMG('mascot.png', 'left:360px;top:462px;width:110px;z-index:6')
    out += f'<div class=s id=s{i + 1}><svg class=linea viewBox="{i * 540} 0 540 675">{LINEA}</svg>{b}{piz}<div class=nv></div></div>'
out += '''<script>document.fonts.ready.then(() => {
  document.querySelectorAll('.portada').forEach(c => {
    c.style.fontSize = '96px';
    const caja = c.clientWidth - 32, ancho = caja * .97, max = Math.max(...[...c.querySelectorAll('.ln')].map(l => l.scrollWidth));
    const fs = Math.max(66, Math.min(96, Math.floor(96 * ancho / max)));
    c.style.fontSize = fs + 'px'; console.log('PORTADA: ' + fs * 2 + ' px en el JPG');
    if (max * fs / 96 > caja) console.log('PORTADA: el título no cabe');
  });
  document.querySelectorAll('.papel,.fila2,.orden,.idea,.chip2').forEach(el => { if (el.scrollHeight > el.clientHeight + 2) console.log('DESBORDE en', el.closest('.s').id, el.className, el.scrollHeight, el.clientHeight); });
  document.querySelectorAll('.s').forEach(s => { const r = s.getBoundingClientRect(); s.querySelectorAll('.papel,.chip,.chip2,.enlace,.tit,.tit2,.preg,.preg2,.remate2,.guarda,.cuenta,.gratis,.filas2').forEach(el => { const q = el.getBoundingClientRect();
    if (q.left < r.left - 1 || q.right > r.right + 1 || q.bottom > r.bottom + 1) console.log('FUERA en', s.id, el.className, Math.round(q.left - r.left), Math.round(q.right - r.left), Math.round(q.bottom - r.top)); }); });
  window.ajustado = true;
});</script>'''
open(os.path.join(CAR, 'slides.html'), 'w', encoding='utf-8').write(out)
print('slides.html', len(S), 'diapositivas', '(respaldo)' if RESPALDO else '')
