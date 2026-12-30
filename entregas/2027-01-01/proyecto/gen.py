# -*- coding: utf-8 -*-
"""Carrusel 1-ene-2027 «Ensaya la rutina» (aula, vuelta de vacaciones; sin criterio).
Texto APROBADO por Nico (29-dic, propuesta A con sus ajustes) en produccion/cola/2027-01-01/carrusel.md:
se mira la CONDUCTA, nunca la rapidez; menos texto. Portada con título grande (≥130 px en el JPG).
Obra: Harry K. Wong y Rosemary Wong, «The First Days of School» (1991).
Diapositiva 10: frase de respaldo mientras las fichas no estén en la web.
Uso: python3 gen.py  →  luego  node ../carrusel_plantilla/capturar.js .  """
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
 <div class="papel portada"><div class=ln>ENSAYA</div><div class="ln oro">LA RUTINA</div></div>
 <div class=pildora-p style="font-size:24px;white-space:nowrap;letter-spacing:0"><b>AULA</b> · <b>VUELTA DE VACACIONES</b></div>
</div>
{PJ('maestro_saludo', 'right:150px;bottom:0;height:136px')}{PJ('nino_feliz', 'right:50px;bottom:2px;height:110px')}
<div class=desliza style="left:150px;bottom:40px">DESLIZA <b>→</b></div>""")

# 2 · GANCHO
S.append(f"""{card('Tras las vacaciones, la clase «se ha olvidado» de recoger y de levantar la mano. No es mala intención: la rutina se enfría.', 40, 'tarj', 'padding-right:150px;', '#F1EAD6')}
{IC('reloj', 130, 'right:30px;top:300px;transform:rotate(-6deg)')}
{PJ('nino_piensa', 'left:70px;bottom:0;height:260px')}""")

# 3 · IDEA
S.append(f"""<div class=ptag style="top:16px">LA IDEA</div>
{card('Una rutina se enseña en tres pasos: explicarla, ensayarla, reforzarla. Casi todos nos quedamos en el primero.', 60, 'tarj', 'padding-right:40px;', '#8FCFAE')}
{IC('escalera', 150, 'right:24px;top:330px;transform:rotate(-8deg)')}
{PJ('maestro_senala', 'left:40px;bottom:0;height:300px')}""")

# 4 · ELIGE TRES RUTINAS
S.append(f"""<div class=ptag style="top:16px">ELIGE TRES RUTINAS</div>
{card('Recoger, dejar la clase ordenada y pedir la palabra levantando la mano.', 60, 'tarj', '', '#F0CD5A')}
{IC('bocadillos', 150, 'left:70px;top:330px;transform:rotate(-6deg)')}{IC('cuaderno_check', 150, 'right:70px;top:340px;transform:rotate(6deg)')}
{PJ('nina_feliz', 'right:40px;bottom:0;height:200px')}""")

# 5 · EXPLICAR
S.append(f"""<div class=ptag style="top:16px">EXPLICAR</div>
{card('Una norma corta con ejemplo: «Al terminar, guardamos el material y no dejamos nada en el suelo». Un alumno lo demuestra delante de la clase.', 60, 'tarj', '', '#8DBBD6')}
{IC('lapiz', 130, 'right:40px;top:350px;transform:rotate(-6deg)')}
{PJ('nino_tableta', 'left:60px;bottom:0;height:240px')}""")

# 6 · ENSAYAR
S.append(f"""<div class=ptag style="top:16px">ENSAYAR</div>
{card('«Recogemos como si fuera de verdad». El maestro da la señal, la clase ensaya y una pareja observa. Lo mismo con levantar la mano y esperar el turno.', 60, 'tarj', '', '#F1EAD6')}
{IC('rueda', 140, 'right:40px;top:370px;transform:rotate(8deg)')}
{PJ('nina_piensa', 'left:60px;bottom:0;height:240px')}""")

# 7 · REFORZAR
S.append(f"""<div class=ptag style="top:16px">REFORZAR</div>
{card('Describe lo que ves, sin premios: «Nadie ha dejado papeles en el suelo».', 70, 'tarj', '', '#8FCFAE')}
{IC('estrella', 140, 'right:40px;top:340px;transform:rotate(-6deg)')}
{PJ('nino_feliz', 'left:60px;bottom:0;height:240px')}""")

# 8 · QUIÉN HACE QUÉ
S.append(f"""<div class=ptag style="top:16px">QUIÉN HACE QUÉ</div>
<div class="papel bocata grande2" style="left:26px;right:26px;top:70px;height:auto;font-size:25px;background-color:#F0CD5A">El maestro explica y da la señal. El alumnado demuestra y ensaya. En casa, lo mismo con la mochila y la mesa.</div>
{PJ('maestro_explica', 'right:40px;bottom:0;height:250px')}""")

# 9 · QUÉ SE OBSERVA
S.append(f"""<div class=ptag style="top:16px">QUÉ SE OBSERVA</div>
{card('Si recogen sin que se lo digas, si dejan la clase ordenada y si piden la palabra levantando la mano.', 70, 'tarj', '', '#F1EAD6')}
{IC('documento_lupa', 150, 'right:30px;top:340px;transform:rotate(-6deg)')}
{PJ('nina_feliz', 'left:50px;bottom:0;height:230px')}""")

# 10 · CIERRE
S.append(f"""{etiqueta('LA PIZARRA DE NICO')}
<div class=preg style="top:56px;font-size:46px"><div>¿Qué rutina se te</div><div class=oro>enfría más?</div></div>
<div class=cuenta style="top:250px">Guárdalo para la vuelta</div>
<div class=gratis style="top:300px;font-size:26px">Las actividades las iré subiendo a la web (enlace en mi perfil).</div>
<div class=pie style="bottom:40px;left:30px;right:100px;font-size:12px;line-height:1.45">Me inspiro en Harry K. Wong y Rosemary Wong, «The First Days of School». Aplicación a primaria: idea propia.</div>""")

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
