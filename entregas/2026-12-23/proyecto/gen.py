# -*- coding: utf-8 -*-
"""Carrusel 23-dic «Ponle nombre y se calma» (emociones, familias; sin criterio).
Texto APROBADO por Nico (19-dic) en produccion/cola/2026-12-23/carrusel.md: va tal cual, sin cambiar palabras.
Estilo, iconos y captura de carrusel_plantilla/ (diseño a 540×675 px CSS, captura a escala 2 = 1080×1350).
Uso: python3 gen.py [respaldo] → slides.html;  node ../carrusel_plantilla/capturar.js .  → carrusel/01–10.jpg
Con «respaldo», la diapositiva 9 lleva la frase de respaldo (si las fichas no están en la web a tiempo)."""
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
def paso_tag(n, top=24): return f'<div class=ptag style="top:{top}px">PASO {n}</div>'
S = []

# 1 · PORTADA: título gigante
S.append(f'''{etiqueta('LA PIZARRA DE NICO')}
<div class=portada-col style="top:40px;height:430px">
 <div class="papel portada"><div class=ln>PONLE</div><div class=ln>NOMBRE</div><div class="ln oro">Y SE CALMA</div></div>
 <div class=pildora-p><b>EMOCIONES</b><br>FAMILIAS</div>
</div>
{PJ('maestro_agachado', 'right:150px;bottom:0;height:186px')}{PJ('nino_triste', 'right:84px;bottom:2px;height:150px')}
<div class=desliza style="left:150px;bottom:40px">DESLIZA <b>→</b></div>''')

# 2 · LA ESCENA
S.append(f'''<div class=escena>
 <div class=eln>Pierde en el parchís.</div><div class=eln>Tira las fichas.</div><div class="eln oro">Llora a gritos.</div></div>
{IC('peones', 170, 'left:18px;top:236px;transform:rotate(-6deg)')}{IC('dado', 104, 'left:178px;top:282px;transform:rotate(14deg)')}
{PJ('nino_triste', 'right:40px;top:206px;height:228px')}
<div class="papel bocata" style="left:28px;top:430px;width:352px"><span class=quien>Tú le dices:</span><b>«¡No es para tanto!»</b></div>
<div class=remate style="top:566px">Y llora más.</div>''')

# 3 · POR QUÉ PASA
S.append(f'''{titulo('Por qué pasa', '', 22, 42)}
<div class="papel tarj" style="top:94px;padding-right:150px;height:176px"><p class=grande>En plena rabieta, la parte que razona está <span style="color:#B03A2E">apagada</span>.</p></div>
{IC('bombilla', 150, 'right:30px;top:104px;filter:grayscale(1) brightness(.72);transform:rotate(-10deg)')}
<div class=orden style="top:298px"><em>1</em>{IC('corazon', 96, 'position:relative')}<p>Primero se calma lo que siente.</p></div>
<div class=flecha2 style="top:422px">↓</div>
<div class=orden style="top:456px;background-color:#F0CD5A"><em>2</em>{IC('bombilla', 96, 'position:relative')}<p>Después se razona.</p></div>''')

# 4 · PASO 1: CONECTA
C4 = [('Agáchate a su altura. Voz baja.', '#8FCFAE'), ('Mano en el hombro o un abrazo, si lo quiere.', '#8DBBD6'), ('Sin sermón.', '#F0CD5A')]
c4 = ''.join(f'<div class=fila2 style="background:{c}"><em>{"✓" if i < 2 else "✕"}</em><b>{e(t)}</b></div>' for i, (t, c) in enumerate(C4))
S.append(f'''{paso_tag(1)}{titulo('Conecta', '', 56, 48)}
<div class=filas2 style="top:132px;right:24px">{c4}</div>
{PJ('maestro_agachado', 'left:44px;bottom:6px;height:270px')}{PJ('nino_triste', 'left:250px;bottom:8px;height:208px')}
{IC('corazon', 70, 'left:236px;top:400px;transform:rotate(12deg);z-index:5')}''')

# 5 · PASO 2: PONLE NOMBRE
S.append(f'''{paso_tag(2)}{titulo('Ponle nombre', '', 56, 46)}
<div class="papel bocata grande2" style="left:26px;right:26px;top:132px">«Estás <span style="color:#B03A2E">enfadado</span> porque has perdido y querías ganar.»</div>
<div class="papel tarj" style="top:286px;right:200px;height:auto;padding:18px 20px;background-color:#8FCFAE"><p class=media style="font-size:25px">Di lo que le pasa, con palabras sencillas. <b>Sin juzgar.</b></p></div>
{PJ('maestro_explica', 'right:24px;bottom:0;height:300px')}
{IC('rueda', 150, 'left:60px;top:452px;transform:rotate(-8deg)')}''')

# 6 · PASO 3: ESPERA Y LUEGO HABLA
S.append(f'''{paso_tag(3)}{titulo('Espera y luego habla', '', 56, 40)}
<div class="papel tarj" style="top:124px;height:auto;padding:14px 160px 14px 20px"><p class=media>Cuando respire más despacio, pregunta:</p></div>
{IC('globo', 128, 'right:34px;top:96px;transform:rotate(8deg)')}
<div class="papel bocata grande2" style="left:30px;width:330px;top:236px;background-color:#F0CD5A">«¿Qué te ayuda?»</div>
<div class="papel bocata grande2" style="left:30px;width:330px;top:354px;background-color:#8DBBD6;font-size:25px">«¿Qué hacemos ahora con las fichas?»</div>
{PJ('nino_piensa', 'right:40px;bottom:6px;height:290px')}
{IC('peones', 120, 'left:40px;top:520px')}''')

# 7 · ANTES Y DESPUÉS
S.append(f'''{titulo('Antes y después', '', 20, 42)}
<div class="papel ad" style="top:88px;background-color:#E9DCC4"><div class=adh style="background:#B9A98A">✕ Antes</div>
<p style="text-decoration:line-through;text-decoration-color:#B03A2E;text-decoration-thickness:2.5px;padding-right:130px">«¡Deja de llorar, es solo un juego!»</p></div>
{PJ('nino_triste', 'right:40px;top:96px;height:132px')}
<div class="papel ad" style="top:262px;background-color:#8FCFAE"><div class=adh style="background:#2D3E36;color:#F0CD5A">✓ Después</div>
<p style="font-size:22px;padding-right:118px">«Estás frustrado porque ibas ganando. Es normal. Estoy aquí. Cuando quieras, recogemos juntos.»</p></div>
{PJ('nino_feliz', 'right:34px;top:400px;height:176px')}''')

# 8 · LA RUEDA DE NOMBRES
PAL = ['Enfadado', 'frustrado', 'celoso', 'nervioso', 'decepcionado', 'cansado', 'emocionado', 'avergonzado']
CP = ['#E5836F', '#F0CD5A', '#8FCFAE', '#8DBBD6', '#C4A470', '#B9C7A8', '#F2B66B', '#9BB4D9']
cx, cy, rx, ry = 270, 300, 178, 176
pp = ''
for i, (p, c) in enumerate(zip(PAL, CP)):
    ang = -90 + i * 45
    x, y = cx + rx * math.cos(math.radians(ang)), cy + ry * math.sin(math.radians(ang))
    pp += f'<div class=chip style="left:{x:.0f}px;top:{y:.0f}px;background:{c}">{e(p)}</div>'
S.append(f'''{titulo('La rueda de nombres', '', 20, 40)}
<div class=aro style="left:{cx - rx}px;top:{cy - ry}px;width:{2 * rx}px;height:{2 * ry}px"></div>
{IC('rueda', 196, f'left:{cx - 98}px;top:{cy - 100}px')}{pp}
<div class="papel tarj" style="top:512px;height:auto;padding:14px 20px;background-color:#F0CD5A"><p class=media style="text-align:center">Cuantas más palabras conoce, más fácil le es calmarse.</p></div>''')

# 9 · TRES IDEAS PARA ESTAS FIESTAS
ID = [('La rueda de nombres', 'pegada en la nevera o en la pared de clase.', 'rueda', '#F1EAD6'),
      ('La frase de la semana:', '«Me siento… porque…».', 'bocadillos', '#8FCFAE'),
      ('Tres respiraciones:', 'cuatro segundos para coger aire y cuatro para soltarlo.', 'globo', '#8DBBD6')]
ii = ''.join(f'''<div class="papel idea" style="background-color:{c}"><em>{k + 1}.</em><p><b>{e(a)}</b> {e(b)}</p>{IC(ic, 92, 'position:absolute;right:6px;top:50%;margin-top:-46px')}</div>''' for k, (a, b, ic, c) in enumerate(ID))
if RESPALDO:
    abajo = '''<div class="papel ma" style="position:absolute;left:30px;right:30px;top:468px;min-height:0;padding:12px 18px;background-color:#F0CD5A"><h4 style="font-size:18px">Las actividades las iré subiendo a la web (enlace en mi perfil).</h4></div>
<div class=enlace style="top:566px;left:50%;transform:translateX(-50%)">lapizarradenico.netlify.app</div>'''
else:
    abajo = '''<div class=gratis style="top:474px">Fichas gratis:</div>
<div class=enlace style="top:520px;left:50%;transform:translateX(-50%);font-size:30px">lapizarradenico.netlify.app</div>'''
S.append(f'''{titulo('Tres ideas para', 'estas fiestas', 16, 36)}<div class=ideas>{ii}</div>{abajo}''')

# 10 · CIERRE
S.append(f'''{etiqueta('LA PIZARRA DE NICO')}
<div class=preg style="top:56px;font-size:46px"><div>¿Qué frase</div><div class=oro>le funciona</div><div>a tu hijo o a tu clase?</div></div>
<div class=cuenta style="top:268px">Cuéntamelo 👇</div>
{IC('bocadillos', 130, 'left:28px;top:330px;transform:rotate(-8deg)')}{IC('corazon', 90, 'left:160px;top:372px;transform:rotate(10deg)')}
<div class=guarda style="left:30px;top:478px">Guárdalo para el próximo parchís</div>
<div class=pie style="bottom:40px;left:30px;right:100px;font-size:12px;line-height:1.45">Me inspiro en Daniel J. Siegel y Tina Payne Bryson, «El cerebro del niño». Actividades: idea propia.</div>''')

# línea de tiza que cruza las 10 diapositivas
pts = [f'{k},{650 + 9 * math.sin(k / 170) + 4 * math.sin(k / 53):.1f}' for k in range(0, 5401, 30)]
LINEA = f'<polyline points="{" ".join(pts)}" fill="none" stroke="#C4A470" stroke-width="3.2" stroke-dasharray="2 9" stroke-linecap="round" opacity=".8"/>'

EXTRA = '''
.ptag{position:absolute;left:50%;transform:translateX(-50%);background:#C4A470;color:#1B261F;border:2.5px solid #1B261F;border-radius:999px;font-weight:800;font-size:15px;letter-spacing:2px;padding:3px 16px;box-shadow:0 3px 0 #1B261F}
.escena{position:absolute;left:24px;right:24px;top:30px;text-align:left;font-family:Lora,serif;font-weight:700;font-size:40px;line-height:1.14;color:#F1EAD6;text-shadow:0 3px 0 rgba(0,0,0,.25)}
.escena .oro{color:#F0CD5A}
.bocata{padding:16px 22px;font-family:Lora,serif;font-weight:700;font-size:30px;line-height:1.2}
.bocata:after{content:"";position:absolute;left:46px;bottom:-17px;width:30px;height:30px;background:inherit;background-blend-mode:multiply;border-right:2px solid rgba(27,38,31,.55);border-bottom:2px solid rgba(27,38,31,.55);transform:rotate(45deg);border-radius:0 0 6px 0}
.bocata .quien{display:block;font-family:Poppins;font-weight:700;font-size:16px;color:#5a5040;margin-bottom:2px}
.grande2{font-size:30px;line-height:1.24}
.remate{position:absolute;left:24px;right:120px;font-family:Lora,serif;font-weight:700;font-size:44px;color:#E5836F;text-shadow:0 3px 0 rgba(0,0,0,.3)}
.tarj{left:26px;right:26px;padding:18px 22px}
.tarj .grande{font-family:Lora,serif;font-weight:700;font-size:28px;line-height:1.25}
.tarj .media{font-family:Lora,serif;font-weight:700;font-size:22px;line-height:1.3}
.orden{position:absolute;left:26px;right:26px;height:118px;border-radius:18px;background:#8FCFAE url(PAPELX);background-blend-mode:multiply;display:flex;align-items:center;gap:6px;padding:0 18px;box-shadow:0 4px 0 rgba(0,0,0,.16),0 12px 22px rgba(0,0,0,.28)}
.orden em{flex:none;width:44px;height:44px;border-radius:50%;background:#1B261F;color:#F0CD5A;font-style:normal;font-family:Lora,serif;font-weight:700;font-size:24px;display:flex;align-items:center;justify-content:center}
.orden p{font-family:Lora,serif;font-weight:700;font-size:25px;line-height:1.2}
.flecha2{position:absolute;left:0;right:0;text-align:center;color:#C4A470;font-size:30px;font-weight:800}
.filas2{position:absolute;left:24px;display:flex;flex-direction:column;gap:10px}
.fila2{display:flex;align-items:center;gap:14px;border-radius:14px;padding:16px 18px;background-image:url(PAPELX)!important;background-blend-mode:multiply;box-shadow:0 3px 0 rgba(0,0,0,.15),0 6px 12px rgba(0,0,0,.22)}
.fila2 em{flex:none;width:34px;height:34px;border-radius:50%;background:#1B261F;color:#F0CD5A;font-style:normal;font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center}
.fila2 b{font-family:Lora,serif;font-size:26px;line-height:1.22;font-weight:700}
.ad{left:24px;right:24px;padding:0 0 16px;overflow:hidden}
.adh{font-family:Lora,serif;font-weight:700;font-size:22px;padding:8px 18px;color:#1B261F}
.ad p{font-family:Lora,serif;font-weight:700;font-size:24px;line-height:1.28;padding:12px 18px 0}
.aro{position:absolute;border:3px dashed #C4A470;border-radius:50%;opacity:.7}
.chip{position:absolute;transform:translate(-50%,-50%);border:2.5px solid #1B261F;border-radius:999px;padding:5px 14px 6px;font-family:Lora,serif;font-weight:700;font-size:20px;white-space:nowrap;box-shadow:0 4px 0 #1B261F;z-index:3}
.ideas{position:absolute;left:24px;right:24px;top:100px;display:flex;flex-direction:column;gap:12px}
.idea{position:relative;min-height:110px;display:flex;align-items:center;gap:10px;padding:12px 108px 12px 16px}
.idea em{flex:none;font-style:normal;font-family:Lora,serif;font-weight:700;font-size:40px;color:#A9853F;width:36px}
.idea p{font-family:Lora,serif;font-size:19px;line-height:1.28}.idea b{font-weight:700}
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
    if i == 9: piz = IMG('mascot.png', 'left:330px;top:318px;width:150px;z-index:6')
    out += f'<div class=s id=s{i + 1}><svg class=linea viewBox="{i * 540} 0 540 675">{LINEA}</svg>{b}{piz}<div class=nv></div></div>'
out += '''<script>document.fonts.ready.then(() => {
  document.querySelectorAll('.portada').forEach(c => {
    c.style.fontSize = '96px';
    const caja = c.clientWidth - 32, ancho = caja * .97, max = Math.max(...[...c.querySelectorAll('.ln')].map(l => l.scrollWidth));
    const fs = Math.max(66, Math.min(96, Math.floor(96 * ancho / max)));
    c.style.fontSize = fs + 'px'; console.log('PORTADA: ' + fs * 2 + ' px en el JPG');
    if (max * fs / 96 > caja) console.log('PORTADA: el título no cabe');
  });
  document.querySelectorAll('.papel,.fila2,.orden,.idea').forEach(el => { if (el.scrollHeight > el.clientHeight + 2) console.log('DESBORDE en', el.closest('.s').id, el.className, el.scrollHeight, el.clientHeight); });
  document.querySelectorAll('.s').forEach(s => { const r = s.getBoundingClientRect(); s.querySelectorAll('.papel,.chip,.enlace,.tit,.preg,.escena,.remate,.guarda,.cuenta,.gratis').forEach(el => { const q = el.getBoundingClientRect();
    if (q.left < r.left - 1 || q.right > r.right + 1 || q.bottom > r.bottom + 1) console.log('FUERA en', s.id, el.className, Math.round(q.left - r.left), Math.round(q.right - r.left), Math.round(q.bottom - r.top)); }); });
  window.ajustado = true;
});</script>'''
open(os.path.join(CAR, 'slides.html'), 'w', encoding='utf-8').write(out)
print('slides.html', len(S), 'diapositivas', '(respaldo)' if RESPALDO else '')
