# -*- coding: utf-8 -*-
"""Carrusel 25-dic «Un perro y un armario» (cuentos en familia; sin criterio).
Texto APROBADO por Nico (21-dic) en produccion/cola/2026-12-25/carrusel.md: va tal cual, sin cambiar palabras.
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
def paso_tag(n, top=24): return f'<div class=ptag style="top:{top}px">JUEGO {n}</div>'
S = []

# 1 · PORTADA: título gigante
S.append(f'''{etiqueta('LA PIZARRA DE NICO')}
<div class=portada-col style="top:40px;height:430px">
 <div class="papel portada"><div class=ln>UN PERRO</div><div class=ln>Y UN</div><div class="ln oro">ARMARIO</div></div>
 <div class=pildora-p><b>CUENTOS</b> · <b>FAMILIAS</b></div>
</div>
<div class=preg2 style="top:452px">¿Os sale un cuento?<br><span>3 juegos para la sobremesa</span></div>
{PJ('maestro_libro', 'right:150px;bottom:0;height:136px')}{PJ('nina_feliz', 'right:60px;bottom:2px;height:110px')}
<div class=desliza style="left:150px;bottom:40px">DESLIZA <b>→</b></div>''')

# 2 · DE QUÉ VA
S.append(f'''{titulo('De qué va', '', 22, 42)}
<div class="papel tarj" style="top:96px;padding-right:150px;height:auto"><p class=grande>Gianni Rodari, escritor y maestro italiano, propuso juegos para inventar cuentos.</p></div>
{IC('libros', 150, 'right:30px;top:280px;transform:rotate(-6deg)')}
<div class="papel tarj" style="top:430px;height:auto;padding:16px 20px;background-color:#8FCFAE"><p class=media>No hace falta imaginación de artista: basta con seguir una regla sencilla y turnarse.</p></div>
{PJ('maestro_explica', 'right:30px;bottom:0;height:200px')}''')

# 3 · JUEGO 1: DOS PALABRAS
S.append(f'''{paso_tag(1)}{titulo('Dos palabras', '', 56, 46)}
<div class="papel bocata grande2" style="left:26px;right:26px;top:124px;font-size:27px;padding:14px 20px">Una persona escribe una palabra sin enseñarla. Otra hace lo mismo. Se enseñan a la vez.</div>
<div class="papel tarj" style="top:330px;height:auto;padding:16px 20px;background-color:#F0CD5A"><p class=media>Cuanto menos tengan que ver, mejor. «Perro y gato» es fácil. «Perro y armario» obliga a inventar.</p></div>
{IC('dado', 130, 'left:40px;top:500px;transform:rotate(-10deg)')}{IC('peones', 130, 'right:40px;top:500px;transform:rotate(8deg)')}''')

# 4 · JUEGO 1: CÓMO ARRANCAR
C4 = ['el perro <b>con</b> el armario', 'el armario <b>del</b> perro', 'el perro <b>en</b> el armario']
c4 = ''.join(f'<div class=fila2 style="background:{c}"><em>{i + 1}</em><b>{t}</b></div>' for i, (t, c) in enumerate(zip(C4, ['#8FCFAE', '#8DBBD6', '#F0CD5A'])))
S.append(f'''{paso_tag(1)}{titulo('Cómo arrancar', '', 56, 46)}
<div class=papel style="position:absolute;left:24px;right:24px;top:128px;padding:10px 18px;background:transparent;box-shadow:none;border:0"><p class=media style="font-size:24px;color:#F1EAD6;text-shadow:0 3px 0 rgba(0,0,0,.25)">Unid las dos palabras de varias formas:</p></div>
<div class=filas2 style="top:210px;right:24px;left:24px">{c4}</div>
<div class="papel tarj" style="top:478px;height:auto;padding:12px 20px;background-color:#F1EAD6"><p class=media>Elegid la que más risa dé. <b>Ese es el título.</b></p></div>''')

# 5 · JUEGO 1: EJEMPLO
S.append(f'''{paso_tag(1)}{titulo('Ejemplo', '', 56, 46)}
<div class=tit2 style="top:124px">«El armario del perro».</div>
<div class="papel bocata" style="left:26px;width:430px;top:186px;font-size:22px;padding:10px 16px 24px"><span class=quien>Abuela:</span>«Un perro tenía un armario lleno de bufandas».</div>
<div class="papel bocata" style="right:26px;width:400px;top:294px;font-size:22px;padding:10px 16px 24px;background-color:#8DBBD6"><span class=quien>Niña:</span>«Pero un día desapareció la roja».</div>
<div class="papel bocata" style="left:26px;width:430px;top:404px;font-size:22px;padding:10px 16px 24px;background-color:#F0CD5A"><span class=quien>Padre:</span>«Y el gato iba muy abrigado…».</div>
<div class=remate2 style="top:530px">Una frase cada uno, hasta llegar a un final.</div>''')

# 6 · JUEGO 2: ¿QUÉ PASARÍA SI…?
S.append(f'''{paso_tag(2)}{titulo('¿Qué pasaría si…?', '', 56, 42)}
<div class="papel bocata grande2" style="left:26px;right:26px;top:132px;background-color:#8FCFAE">Alguien hace una pregunta imposible: <b>¿Qué pasaría si nevaran lentejas?</b></div>
<div class=media2 style="top:290px">Los demás contestan por turnos:</div>
<div class=chips2 style="top:340px">
 <div class=chip2 style="background:#F0CD5A">¿Cómo irías al cole?</div>
 <div class=chip2 style="background:#8DBBD6">¿Quién las recogería?</div>
 <div class=chip2 style="background:#E5836F">¿Qué se cenaría esa noche?</div></div>
{PJ('nino_piensa', 'right:40px;bottom:6px;height:250px')}''')

# 7 · JUEGO 3: ENSALADA DE CUENTOS
S.append(f'''{paso_tag(3)}{titulo('Ensalada de cuentos', '', 56, 40)}
<div class="papel tarj" style="top:132px;height:auto;padding:16px 20px"><p class=media>Mezclad dos cuentos conocidos.</p></div>
<div class="papel bocata grande2" style="left:26px;width:400px;top:246px;background-color:#F0CD5A">Caperucita llama a la puerta y abren los tres cerditos.</div>
<div class="papel tarj" style="top:420px;height:auto;padding:16px 20px;background-color:#8DBBD6"><p class=media>Preguntad: ¿la dejan pasar? ¿Qué pasa cuando llega el lobo?</p></div>
{PJ('nina_tableta', 'right:30px;bottom:0;height:170px')}''')

# 8 · PARA QUE FUNCIONE
R8 = ['Nadie corrige.', 'Los disparates valen.', 'El adulto también juega.', 'Quien no escriba, dibuja o lo dice en voz alta.', 'Si alguien se atasca: «¿Y entonces qué pasó?».']
c8 = ''.join(f'<div class=fila2 style="background:{c}"><b>{e(t)}</b></div>' for t, c in zip(R8, ['#8FCFAE', '#8DBBD6', '#F0CD5A', '#F1EAD6', '#E5836F']))
S.append(f'''{titulo('Para que funcione', '', 22, 42)}
<div class=filas2 style="top:110px;left:24px;right:24px;gap:12px">{c8}</div>''')

# 9 · FICHAS
if RESPALDO:
    abajo = '''<div class="papel ma" style="position:absolute;left:30px;right:30px;top:468px;min-height:0;padding:12px 18px;background-color:#F0CD5A"><h4 style="font-size:18px">Las actividades las iré subiendo a la web (enlace en mi perfil).</h4></div>
<div class=enlace style="top:566px;left:50%;transform:translateX(-50%)">lapizarradenico.netlify.app</div>'''
else:
    abajo = '''<div class=enlace style="top:430px;left:50%;transform:translateX(-50%);font-size:34px">lapizarradenico.netlify.app</div>'''
S.append(f'''{titulo('Para seguir jugando', '', 20, 40)}
<div class="papel tarj" style="top:110px;height:auto;padding:18px 20px;background-color:#8FCFAE"><p class=grande>Fichas gratis en:</p></div>
{IC('bocadillos', 210, 'left:150px;top:270px;transform:rotate(-6deg)')}
{abajo}''')

# 10 · CIERRE
S.append(f'''{etiqueta('LA PIZARRA DE NICO')}
<div class=preg style="top:56px;font-size:46px"><div>¿Qué dos palabras</div><div class=oro>os han tocado?</div></div>
<div class=cuenta style="top:268px">Cuéntamelo 👇</div>
{IC('bocadillos', 130, 'left:28px;top:330px;transform:rotate(-8deg)')}{IC('corazon', 90, 'left:160px;top:372px;transform:rotate(10deg)')}
<div class=guarda style="left:30px;top:478px">Guárdalo para la sobremesa de hoy</div>
<div class=pie style="bottom:40px;left:30px;right:100px;font-size:12px;line-height:1.45">Me inspiro en Gianni Rodari, «Gramática de la fantasía». Aplicación a primaria: idea propia.</div>''')

# línea de tiza que cruza las 10 diapositivas
pts = [f'{k},{650 + 9 * math.sin(k / 170) + 4 * math.sin(k / 53):.1f}' for k in range(0, 5401, 30)]
LINEA = f'<polyline points="{" ".join(pts)}" fill="none" stroke="#C4A470" stroke-width="3.2" stroke-dasharray="2 9" stroke-linecap="round" opacity=".8"/>'

EXTRA = '''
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
  document.querySelectorAll('.papel,.fila2,.orden,.idea,.chip2').forEach(el => { if (el.scrollHeight > el.clientHeight + 2) console.log('DESBORDE en', el.closest('.s').id, el.className, el.scrollHeight, el.clientHeight); });
  document.querySelectorAll('.s').forEach(s => { const r = s.getBoundingClientRect(); s.querySelectorAll('.papel,.chip,.chip2,.enlace,.tit,.tit2,.preg,.preg2,.remate2,.guarda,.cuenta,.gratis,.filas2').forEach(el => { const q = el.getBoundingClientRect();
    if (q.left < r.left - 1 || q.right > r.right + 1 || q.bottom > r.bottom + 1) console.log('FUERA en', s.id, el.className, Math.round(q.left - r.left), Math.round(q.right - r.left), Math.round(q.bottom - r.top)); }); });
  window.ajustado = true;
});</script>'''
open(os.path.join(CAR, 'slides.html'), 'w', encoding='utf-8').write(out)
print('slides.html', len(S), 'diapositivas', '(respaldo)' if RESPALDO else '')
