# -*- coding: utf-8 -*-
"""Carrusel de «La pizarra de Nico» (10 diapositivas 4:5) a partir de un contenido.json.
Uso: python3 gen.py <carpeta_del_carrusel>   → escribe <carpeta>/slides.html
Después: node capturar.js <carpeta>   → <carpeta>/carrusel/01.jpg … 10.jpg (1080×1350)
Diseño a 540×675 px CSS, capturado a escala 2. Estructura del carrusel aprobado de Lengua:
portada → texto literal → seis piezas → dos palabras clave → lo dice el decreto → cómo trabajarlo →
actividad → qué miras → dos actividades más → pregunta de cierre."""
import json, os, sys, html, re
CAR = os.path.abspath(sys.argv[1]); C = json.load(open(os.path.join(CAR, 'contenido.json'), encoding='utf-8'))
AQUI = os.path.dirname(os.path.abspath(__file__))
def R(p): return os.path.relpath(os.path.join(AQUI, p), CAR)
def IC(n, w, extra=''):
    pos = '' if ('left:' in extra or 'right:' in extra) else 'position:relative;'
    return f'<img class=ico src="{R("iconos/" + n + ".png")}" style="{pos}width:{w}px;height:{w}px;{extra}">'
def IMG(n, estilo): return f'<img src="{R("assets/" + n)}" style="position:absolute;{estilo}">'
def e(t): return html.escape(t, quote=False)
COL = dict(crema='#F1EAD6', coral='#E5836F', amarillo='#F0CD5A', menta='#8FCFAE', azul='#8DBBD6', dorado='#C4A470')
ORDEN = ['crema', 'coral', 'amarillo', 'menta', 'azul', 'crema']

def marcar(texto, claves, colores=('#C8553D', '#A9853F')):
    """Subraya las palabras clave del texto literal sin cambiar ni una letra."""
    out = e(texto)
    for i, k in enumerate(claves):
        out = out.replace(e(k), f'<span class=k style="color:{colores[i % 2]}">{e(k)}</span>', 1)
    return out

def etiqueta(t, top=20): return f'<div class=etq style="top:{top}px"><i></i><span>{e(t)}</span><i></i></div>'
def kern(x): return x.replace('Oj', 'O<span style="margin-left:-.09em">j</span>')  # Lora deja mucho aire antes de la j
def titulo(a, b, top=22, tam=40): return f'<div class=tit style="top:{top}px;font-size:{tam}px">{kern(e(a))}<br><em>{kern(e(b))}</em></div>'
S = []

# 1 · PORTADA CON TÍTULO GRANDE (regla de Nico, 12-dic): el gancho es lo más grande, oscuro sobre tarjeta crema,
# 6–8 palabras en 2–4 líneas, centrado (la cuadrícula del perfil recorta los lados a 3:4) y legible a 200 px de ancho.
# Si el gancho es largo, pon en portada.pregunta una versión corta. La letra la ajusta el script AJUSTE (60–86 px CSS = 120–172 px reales).
p = C['portada']
lin = ''.join(f'<div class="ln{" oro" if i in p.get("oro", []) else ""}">{e(l)}</div>' for i, l in enumerate(p['pregunta']))
S.append(f'''{etiqueta('LA PIZARRA DE NICO')}
<div class=portada-col>
 <div class="papel portada">{lin}</div>
 <div class=pildora-p><b>{e(C['area']).upper()} {e(C['curso']).upper()}</b><br>{e(C.get('tipo', 'CRITERIO')).upper()} {e(C['criterio'])}</div>
</div>
{IMG('maestro_senala.png', 'right:88px;bottom:0;height:236px;z-index:4;filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))')}
<div class=desliza style="left:150px;bottom:40px">DESLIZA <b>→</b></div>''')

# 2 · TEXTO LITERAL
L = C['literal']
SUB = C.get('subtitulo', f"Criterio de evaluación {C['criterio']}")
if L.get('gancho'):
    # segundo gancho grande arriba (la diapositiva tiene que enganchar sola) y el texto literal debajo
    g = ''.join(f'<div class="{"oro" if i in L.get("gancho_oro", []) else ""}">{e(l)}</div>' for i, l in enumerate(L['gancho']))
    T = L.get('top', 170)
    cab = f'''<div class=gancho2 style="font-size:{L.get('gancho_tam', 40)}px">{g}</div>
<div class=lbl style="top:{T - 36}px;left:34px">{e(SUB).upper()} · TEXTO LITERAL</div>'''
else:
    T = 144
    cab = f'''<div class=tit style="top:18px;font-size:36px;text-align:left;left:34px">{e(C['area'])} {e(C['curso'])}</div>
<div class=sub style="top:66px">{e(SUB)}</div>
<div class=lbl style="top:108px;left:34px">TEXTO LITERAL</div>'''
TI = L.get('top_iconos', 470)
S.append(f'''{cab}
<div class="papel cita" style="top:{T}px;height:{L.get('alto', 330)}px;font-size:{L.get('tam', 17)}px">“{marcar(L['texto'], L['claves'])}”
<div class=fuente>{e(L['fuente'])}</div></div>
{IC(L.get('iconos', ['hojas', 'lapiz'])[0], 190, f'left:8px;top:{TI}px;transform:rotate(-8deg)')}{IC(L.get('iconos', ['hojas', 'lapiz'])[1], 210, f'left:150px;top:{TI - 12}px')}
<div class=nota style="left:356px;top:{TI + 20}px">{''.join(f'<div>{e(x)}</div>' for x in L['proceso'])}</div>''')

# 3 · SEIS PIEZAS
pz = ''
for i, q in enumerate(C['piezas']):
    c = COL[ORDEN[i]]
    pz += f'''<div class=pz style="background:{c}"><b>{i + 1}</b><div class=pzt><h4>{e(q['t'])}</h4><p>{e(q.get('d', ''))}</p></div>{IC(q['icono'], 118, 'position:absolute;right:-6px;bottom:-12px')}</div>'''
S.append(f'''{titulo('Desmóntalo', C.get('piezas_titulo', 'en seis piezas'), 10, 44)}<div class=pzs>{pz}</div>''')

# 4 · DOS PALABRAS
K = C['clave']
kk = ''
for i, q in enumerate(K['palabras']):
    c = ['#E5836F', '#8DBBD6'][i]
    kk += f'''<div class="papel kc" style="left:{30 + i * 246}px"><div class=kh style="background:{c}">{e(q['t'])}</div>
{IC(q['icono'], 196, 'display:block;margin:6px auto 0')}<div class=kd>{e(q['d'])}</div></div>'''
S.append(f'''<div class=lbl style="top:16px;left:50%;transform:translateX(-50%)">La pizarra de Nico</div>
{titulo('La clave está en', K.get('titulo2', 'dos palabras'), 48, 40)}{kk}''')

# 5 · LO DICE EL DECRETO
D = C['decreto']
fl = ''
for i, q in enumerate(D['pasos']):
    fl += f'''<div class=paso style="left:{28 + i * 172}px">{IC(q['icono'], 130, 'display:block;margin:0 auto')}<span>{e(q['t'])}</span></div>'''
    if i < 2: fl += f'<div class=flecha style="left:{150 + i * 172}px">➜</div>'
S.append(f'''{titulo(*D.get('titulo', ['El propio', 'decreto lo dice']), 14, 40)}
<div class="papel cita2" style="top:130px">“{e(D['cita'])}”</div>
{fl}
<div class=aviso><em>!</em><span>{e(D['aviso'])}</span></div>
<div class=pie>{e(D['fuente'])}</div>''')

# 6 · CÓMO TRABAJARLO
P = C['clase']; pos = [(18, 150), (190, 150), (362, 150), (60, 402), (300, 402)]
cc = ''
for i, (q, (x, y)) in enumerate(zip(P['pasos'], pos)):
    c = ['#E5836F', '#F0CD5A', '#8FCFAE', '#8DBBD6', '#E5836F'][i]
    cc += f'''<div class="papel pc" style="left:{x}px;top:{y}px"><div class=ph style="background:{c}">{e(q['t'])}</div>
{IC(q['icono'], 112, 'display:block;margin:-2px auto -8px')}<div class=pd>{e(q.get('d', ''))}</div></div><div class=num style="left:{x - 8}px;top:{y - 14}px">{i + 1}</div>'''
for (x, y) in [(170, 236), (342, 236), (264, 488)]: cc += f'<div class=flecha style="left:{x}px;top:{y}px">➜</div>'
S.append(f'''{titulo('Cómo trabajarlo', 'en clase', 14, 40)}{cc}''')

# 7 · ACTIVIDAD
A = C['actividad']
ch = ''.join(f'<li><em>✓</em>{e(x)}</li>' for x in A['observa'])
S.append(f'''{titulo('Una actividad que', 'evalúa justo lo que pide', 52, 33)}
<div class="papel act">{e(A['titulo'])}</div>{IC(A['icono'], 176, 'left:338px;top:140px;transform:rotate(6deg)')}
<ul class="papel chk">{ch}</ul>
<div class=obs>{e(A['observas'])}</div>''')

# 8 · QUÉ MIRAS
Mi = C['miras']
fr = ''.join(f'''<div class=fila style="background:{COL[ORDEN[i]]}"><b>{i + 1} · {e(q['t'])}</b><span>{e(q['d'])}</span></div>''' for i, q in enumerate(Mi['filas']))
S.append(f'''{titulo('Qué miras', 'en cada pieza', 14, 36)}<div class=sub2>Ejemplo: {e(Mi['ejemplo'])}</div>
<div class=filas>{fr}</div><div class=pie2>Seis piezas, seis cosas que observar</div>''')

# 9 · DOS ACTIVIDADES MÁS
Ms = C['mas']
mm = ''.join(f'''<div class="papel ma" style="background-color:{['#F1EAD6', '#8FCFAE'][i]}"><h4>{e(q['t'])}</h4><p>{e(q['d'])}</p></div>''' for i, q in enumerate(Ms['actividades']))
S.append(f'''{titulo('Dos actividades más', Ms.get('titulo2', 'para evaluar este criterio'), 14, 34)}<div class=mas>{mm}
<div class="papel ma" style="background-color:#F0CD5A;padding-right:150px"><h4>{e(Ms['web_t'])}</h4><p>{e(Ms['web_d'])}</p></div></div>
{IMG('nina_tableta.png', 'right:34px;top:404px;height:196px;z-index:4;filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))')}
<div class=enlace style="top:{Ms.get('top_enlace', 566)}px">{e(C.get('web', 'lapizarradenico.netlify.app'))}</div>''')

# 10 · CIERRE
Z = C['cierre']
lin = ''.join(f'<div class="{"oro" if i in Z.get("oro", []) else ""}">{e(l)}</div>' for i, l in enumerate(Z['pregunta']))
S.append(f'''{etiqueta('LA PIZARRA DE NICO')}
<div class=preg style="top:44px;font-size:{Z.get('tam', 52)}px">{lin}</div>
<div class="papel fin" style="top:{Z.get('top_tarjeta', 410)}px"><h3>{e(Z['tarjeta'])}</h3><p>Cuéntamelo en comentarios</p></div>
{IC('libros', 150, 'left:338px;top:{0}px'.format(Z.get('top_libros', 380)))}{IC('cuaderno_check', 110, 'left:418px;top:{0}px;transform:rotate(8deg)'.format(Z.get('top_libros', 380) + 40))}
<div class=pie style="bottom:{58 if Z.get('credito') else 46}px;left:30px;right:{30 if Z.get('credito') else 150}px;font-size:11.5px;line-height:1.45">{e(Z['fuente'])}{('<br>' + e(Z['credito'])) if Z.get('credito') else ''}</div>''')

# --- línea de tiza que cruza TODAS las diapositivas (idea «sigue la línea»: invita a deslizar)
import math
pts = []
for k in range(0, 5401, 30):
    y = 650 + 9 * math.sin(k / 170) + 4 * math.sin(k / 53)
    pts.append(f'{k},{y:.1f}')
LINEA = f'<polyline points="{" ".join(pts)}" fill="none" stroke="#C4A470" stroke-width="3.2" stroke-dasharray="2 9" stroke-linecap="round" opacity=".8"/>'

css = open(os.path.join(AQUI, 'estilo.css'), encoding='utf-8').read()
css = css.replace('FUENTES/', R('fonts') + '/').replace('PIZARRA', R('assets/pizarra.jpg')).replace('PAPEL', R('assets/papel.png')).replace('LOGO', R('assets/logo_nv.png'))
out = f'<!doctype html><meta charset=utf-8><style>{css}</style><body>'
for i, b in enumerate(S):
    pizarrin = ''
    if i == 0: pizarrin = IMG('mascot.png', 'left:36px;bottom:16px;width:104px;z-index:6;transform:rotate(-5deg)')
    if i == 9: pizarrin = IMG('mascot.png', 'left:368px;top:{0}px;width:140px;z-index:6'.format(C['cierre'].get('top_piz', 440)))
    linea = f'<svg class=linea viewBox="{i * 540} 0 540 675">{LINEA}</svg>'
    out += f'<div class=s id=s{i + 1}>{linea}{b}{pizarrin}<div class=nv></div></div>'
# AJUSTE: cada línea del título de portada llena el ancho de la tarjeta, entre 60 y 86 px CSS (120–172 px en el JPG).
out += '''<script>document.fonts.ready.then(() => {
  document.querySelectorAll('.portada').forEach(c => {
    c.style.fontSize = '86px';
    const caja = c.clientWidth - 32, ancho = caja * .97, max = Math.max(...[...c.querySelectorAll('.ln')].map(l => l.scrollWidth));
    const fs = Math.max(60, Math.min(86, Math.floor(86 * ancho / max)));
    c.style.fontSize = fs + 'px';
    if (max * fs / 86 > caja) console.log('PORTADA: el título no cabe ni a 60 px; acórtalo o pártelo en más líneas');
  });
  window.ajustado = true;
});</script>'''
open(os.path.join(CAR, 'slides.html'), 'w', encoding='utf-8').write(out)
print('slides.html', len(S), 'diapositivas')
