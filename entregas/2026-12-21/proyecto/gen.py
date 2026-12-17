# -*- coding: utf-8 -*-
"""Carrusel 21-dic «¿Trabaja solo uno?» (Mates 5.º y 6.º, criterio 8.2).
Texto APROBADO por Nico (17-dic) en produccion/cola/2026-12-21/carrusel.md: va tal cual, sin cambiar palabras.
Estilo, iconos y captura de carrusel_plantilla/ (diseño a 540×675 px CSS, captura a escala 2 = 1080×1350).
Uso: python3 gen.py  → slides.html;  node ../carrusel_plantilla/capturar.js .  → carrusel/01–10.jpg"""
import os, html, math
CAR = os.path.dirname(os.path.abspath(__file__))
PL = os.path.join(CAR, '..', 'carrusel_plantilla')
def R(p): return os.path.relpath(os.path.join(PL, p), CAR)
def IC(n, w, extra=''):
    pos = '' if ('left:' in extra or 'right:' in extra) else 'position:relative;'
    return f'<img class=ico src="{R("iconos/" + n + ".png")}" style="{pos}width:{w}px;height:{w}px;{extra}">'
def IMG(n, estilo): return f'<img src="{R("assets/" + n)}" style="position:absolute;{estilo}">'
def e(t): return html.escape(t, quote=False)
def etiqueta(t, top=20): return f'<div class=etq style="top:{top}px"><i></i><span>{e(t)}</span><i></i></div>'
def titulo(a, b='', top=22, tam=40):
    return f'<div class=tit style="top:{top}px;font-size:{tam}px">{e(a)}{"<br><em>" + e(b) + "</em>" if b else ""}</div>'
def marcar(texto, claves, colores=('#C8553D', '#A9853F')):
    out = e(texto)
    for i, k in enumerate(claves):
        assert e(k) in out, k
        out = out.replace(e(k), f'<span class=k style="color:{colores[i % 2]}">{e(k)}</span>', 1)
    return out
COL = ['#F1EAD6', '#E5836F', '#F0CD5A', '#8FCFAE', '#8DBBD6', '#F1EAD6']
S = []

# 1 · PORTADA: título gigante (mín. 130 px reales; el AJUSTE lo deja entre 66 y 90 px CSS = 132–180 px)
S.append(f'''{etiqueta('LA PIZARRA DE NICO')}
<div class=portada-col>
 <div class="papel portada"><div class=ln>¿Trabaja</div><div class="ln oro">solo uno?</div></div>
 <div class=pildora-p><b>MATES 5.º Y 6.º</b><br>CRITERIO 8.2</div>
</div>
{IMG('maestro_senala.png', 'right:88px;bottom:0;height:236px;z-index:4;filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))')}
<div class=desliza style="left:150px;bottom:40px">DESLIZA <b>→</b></div>''')

# 2 · EL PROBLEMA + TEXTO LITERAL
LIT = ('Colaborar en el reparto de tareas, asumiendo y respetando las responsabilidades individuales asignadas y empleando '
       'estrategias de trabajo en equipo sencillas dirigidas a la consecución de objetivos compartidos.')
CLAVES = ['reparto de tareas', 'asumiendo y respetando', 'responsabilidades individuales asignadas',
          'estrategias de trabajo en equipo sencillas', 'objetivos compartidos']
S.append(f'''<div class=gancho2 style="font-size:38px"><div>Cuatro en la mesa.</div><div class=oro>Uno calcula y tres miran.</div></div>
<div class=lbl style="top:132px;left:34px">CRITERIO 8.2 · TEXTO LITERAL</div>
<div class="papel cita" style="top:166px;height:262px;font-size:19px">«{marcar(LIT, CLAVES)}»
<div class=fuente>Decreto 66/2022, Cantabria · BOC n.º 135 · Matemáticas, criterio de evaluación 8.2</div></div>
<div class=mesa></div>
{IC('pieza_coral', 112, 'left:40px;top:462px;transform:rotate(-12deg)')}{IC('pieza_amarillo', 112, 'left:142px;top:486px;transform:rotate(8deg)')}
{IC('pieza_menta', 112, 'left:244px;top:462px;transform:rotate(-4deg)')}{IC('pieza_azul', 112, 'left:346px;top:486px;transform:rotate(14deg)')}
{IC('lapiz', 92, 'left:70px;top:430px;transform:rotate(-20deg);z-index:3')}''')

# 3 · SEIS PIEZAS
PZ = [('Repartir las tareas entre todos.', 'hojas'), ('Tener cada uno la suya.', 'lapiz'), ('Cumplirla.', 'cuaderno_check'),
      ('Respetar la de los demás.', 'bocadillos'), ('Organizarse de forma sencilla.', 'calendario'), ('Buscar la misma meta.', 'diana')]
pz = ''.join(f'''<div class=pz style="background:{COL[i]}"><b>{i + 1}</b><div class=pzt><h4 style="font-size:19px;max-width:150px">{e(t)}</h4></div>{IC(ic, 112, 'position:absolute;right:-4px;bottom:-10px')}</div>''' for i, (t, ic) in enumerate(PZ))
S.append(f'''{titulo('Seis piezas', '', 30, 46)}<div class=pzs style="top:118px">{pz}</div>''')

# 4 · LA CLAVE Y OJO
kk = ''
for i, (pal, d, ic, c) in enumerate([('«Asignadas»:', 'cada tarea tiene un nombre.', 'lapiz', '#E5836F'),
                                       ('«Compartidos»:', 'la meta es de todos.', 'bandera_meta', '#8DBBD6')]):
    kk += f'''<div class="papel kc" style="left:{30 + i * 246}px;top:44px;height:350px"><div class=kh style="background:{c};font-size:21px">{e(pal)}</div>
{IC(ic, 170, 'display:block;margin:4px auto 0')}<div class=kd style="top:236px;font-size:19px">{e(d)}</div></div>'''
S.append(f'''{kk}
<div class=aviso style="top:420px;height:150px;align-items:center"><em>!</em><span style="font-size:20px"><b style="color:#B03A2E">O<span style="margin-left:-.09em">j</span>o:</b> que el resultado esté bien no significa que hayan trabajado en equipo.</span></div>
<div class=pie>Criterio 8.2 · Decreto 66/2022 (Cantabria)</div>''')

# 5 · CÓMO HACERLO: los cuatro papeles y las cuatro normas
ROL = [('Lector:', 'lee el reto.', 'libro_abierto', '#F0CD5A'), ('Calculador:', 'hace las cuentas en voz alta.', 'lapiz', '#8FCFAE'),
       ('Comprobador:', 'revisa que se cumple todo.', 'lupa', '#8DBBD6'), ('Portavoz:', 'explica cómo lo han pensado.', 'microfono', '#E5836F')]
rr = ''.join(f'''<div class="papel rol" style="left:{24 + (i % 2) * 250}px;top:{86 + (i // 2) * 158}px"><div class=rh style="background:{c}">{e(n)}</div>
{IC(ic, 84, 'position:absolute;right:4px;bottom:2px')}<div class=rd>{e(d)}</div></div>''' for i, (n, d, ic, c) in enumerate(ROL))
NORMAS = ['Nadie hace el papel de otro; se ayuda preguntando.', 'No se avanza hasta que los cuatro lo entienden.',
          'Al final se pregunta a cualquiera.', 'En el siguiente reto, los papeles cambian.']
nn = ''.join(f'<li><em>{i + 1}</em>{e(x)}</li>' for i, x in enumerate(NORMAS))
S.append(f'''{titulo('Cómo hacerlo', '', 20, 42)}{rr}<ul class="papel normas">{nn}</ul>''')

# 6 · EJEMPLO: LA MERIENDA DE FIN DE AÑO
PR = [('Pack de 6 zumos: 3 €', 'zumo', '#F0CD5A'), ('Bizcocho de 8 trozos: 4 €', 'bizcocho', '#8FCFAE'), ('Bolsa de 12 mandarinas: 2 €', 'mandarina', '#8DBBD6')]
pp = ''.join(f'''<div class="papel precio" style="top:{318 + i * 98}px;background-color:{c}">{IC(ic, 96, 'position:absolute;left:8px;top:-6px')}<span>{e(t)}</span></div>''' for i, (t, ic, c) in enumerate(PR))
S.append(f'''{titulo('Ejemplo:', 'la merienda de fin de año', 22, 36)}
<div class="papel enun">Sois 24 y tenéis 30 euros. Cada persona necesita un zumo, un trozo de bizcocho y una mandarina.</div>
{IC('monedas', 150, 'left:376px;top:196px;transform:rotate(6deg);z-index:4')}{pp}''')

# 7 · ASÍ TRABAJA EL EQUIPO
EQ = [('1. Lector.', 'Tiene la hoja. Lee el reto y los precios en voz alta. Los demás no la tocan.', '«Somos veinticuatro y los zumos vienen de seis en seis».', 'libro_abierto', '#F0CD5A'),
      ('2. Calculador.', 'Hace las cuentas diciendo lo que piensa.', '«Necesitamos 4 packs, 3 bizcochos y 2 bolsas. Son 12 más 12 más 4: 28 euros».', 'lapiz', '#8FCFAE'),
      ('3. Comprobador.', 'Revisa que llega para todos y que no se pasan.', '«4 por 6, 24 zumos. 3 por 8, 24 trozos. 2 por 12, 24 mandarinas. Y 28 es menos de 30».', 'lupa', '#8DBBD6'),
      ('4. Portavoz.', 'Se asegura de que los cuatro lo entienden y lo explica a la clase.', '«Compramos justo para 24 y nos sobran 2 euros».', 'microfono', '#E5836F')]
ee = ''.join(f'''<div class=eq style="background:{c}">{IC(ic, 58, 'position:absolute;left:4px;top:4px')}<p><b>{e(n)}</b> {e(d)} <i>{e(q)}</i></p></div>''' for n, d, q, ic, c in EQ)
S.append(f'''{titulo('Así trabaja el equipo', '', 16, 34)}<div class=eqs>{ee}</div>
<div class="papel porque"><b>Por qué es cooperativo:</b> sin el lector no hay datos, sin el calculador no hay cuentas, sin el comprobador no saben si está bien y sin el portavoz no se cuenta. Después, el maestro puede preguntar a cualquiera de los cuatro.</div>''')

# 8 · QUÉ MIRAS
MI = ['¿Sabe cuál es su tarea?', '¿La cumple?', '¿Deja que los demás hagan la suya?', '¿Ayuda sin quitar el lápiz?', '¿Sabe contar cómo lo resolvieron?']
mm = ''.join(f'''<div class=fila style="background:{COL[(i + 2) % 5]};display:flex;align-items:center;gap:14px;padding:12px 16px"><em class=chk2>✓</em><b style="font-family:Lora,serif;font-size:19px;font-weight:700">{e(x)}</b></div>''' for i, x in enumerate(MI))
S.append(f'''{titulo('Qué miras', '', 24, 44)}<div class=filas style="top:104px;right:150px;gap:12px">{mm}</div>
{IC('cuaderno_check', 150, 'right:6px;top:120px;transform:rotate(8deg)')}
{IMG('nina_piensa.png', 'right:24px;top:300px;height:230px;z-index:4;filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))')}''')

# 9 · DOS ACTIVIDADES MÁS
S.append(f'''{titulo('Dos actividades más', '', 22, 38)}
<div class=mas style="top:92px">
 <div class="papel ma" style="padding-right:130px;min-height:150px"><h4>Cada uno tiene una pista:</h4><p style="font-size:15px">cuatro datos repartidos, que se dicen pero no se enseñan.</p>{IC('sobre', 120, 'position:absolute;right:6px;top:14px;transform:rotate(-6deg)')}</div>
 <div class="papel ma" style="background-color:#8FCFAE;padding-right:130px;min-height:150px"><h4>Semáforo del equipo:</h4><p style="font-size:15px">verde, amarillo o rojo en cada norma.</p>{IC('semaforo', 130, 'position:absolute;right:2px;top:10px')}</div>
 <div class="papel ma" style="background-color:#F0CD5A;padding-right:150px;min-height:96px"><h4 style="font-size:18px">Las actividades las iré subiendo a la web (enlace en mi perfil).</h4></div>
</div>
{IMG('nina_tableta.png', 'right:34px;top:404px;height:196px;z-index:4;filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))')}
<div class=enlace style="top:566px">lapizarradenico.netlify.app</div>''')

# 10 · CIERRE
roles = ''.join(IC(ic, 112, f'left:{22 + k * 96}px;top:{330 + (k % 2) * 30}px;transform:rotate({[-8, 6, -4, 9][k]}deg)') for k, ic in enumerate(['libro_abierto', 'lapiz', 'lupa', 'microfono']))
S.append(f'''{etiqueta('LA PIZARRA DE NICO')}
<div class=preg style="top:52px;font-size:56px"><div>¿Qué papel</div><div class=oro>se pelean</div><div>en tu clase?</div></div>
{roles}
<div class=pie style="bottom:58px;left:30px;right:30px;font-size:11.5px;line-height:1.45">Decreto 66/2022 (Cantabria).<br>Me inspiro en Johnson, Johnson y Holubec, «El aprendizaje cooperativo en el aula». Actividades: idea propia.</div>''')

# línea de tiza que cruza las 10 diapositivas
pts = [f'{k},{650 + 9 * math.sin(k / 170) + 4 * math.sin(k / 53):.1f}' for k in range(0, 5401, 30)]
LINEA = f'<polyline points="{" ".join(pts)}" fill="none" stroke="#C4A470" stroke-width="3.2" stroke-dasharray="2 9" stroke-linecap="round" opacity=".8"/>'

EXTRA = '''
.mesa{position:absolute;left:24px;right:24px;top:540px;height:44px;border-radius:22px;background:#8A6B42;box-shadow:0 6px 0 #6E5434,0 14px 20px rgba(0,0,0,.3)}
.rol{width:242px;height:146px;padding:0;overflow:hidden}
.rh{font-family:Lora,serif;font-weight:700;font-size:21px;padding:8px 14px}
.rd{font-family:Lora,serif;font-size:17px;line-height:1.28;padding:8px 92px 0 14px}
.normas{left:24px;right:24px;top:412px;padding:12px 16px;list-style:none}
.normas li{font-family:Lora,serif;font-size:16.5px;line-height:1.3;display:flex;align-items:center;gap:10px;padding:4px 0}
.normas em{flex:none;width:26px;height:26px;border-radius:50%;background:#C4A470;border:2px solid #1B261F;font-style:normal;font-weight:800;font-size:13px;display:flex;align-items:center;justify-content:center}
.enun{left:30px;right:30px;top:120px;padding:18px 22px;font-family:Lora,serif;font-weight:700;font-size:23px;line-height:1.35}
.precio{left:50px;right:50px;height:80px;padding-top:0;padding-bottom:0;display:flex;align-items:center;padding-left:118px;font-family:Lora,serif;font-weight:700;font-size:21px}
.eqs{position:absolute;left:16px;right:16px;top:60px;bottom:212px;display:flex;flex-direction:column;gap:8px}
.eq{position:relative;border-radius:12px;padding:8px 12px 8px 66px;flex:1;display:flex;align-items:center;background-image:url(PAPELX)!important;background-blend-mode:multiply;box-shadow:0 3px 0 rgba(0,0,0,.15),0 6px 12px rgba(0,0,0,.22)}
.eq p{font-size:15.6px;line-height:1.36;font-weight:500}.eq b{font-family:Lora,serif;font-size:17px}.eq i{font-family:Lora,serif;font-style:italic;font-weight:700}
.porque{left:16px;right:16px;bottom:82px;padding:11px 14px;font-size:15px;line-height:1.42;font-weight:500;background-color:#C4A470!important}
.porque b{font-family:Lora,serif;font-size:16px}
.chk2{flex:none;width:30px;height:30px;border-radius:50%;background:#1B261F;color:#F0CD5A;font-style:normal;font-weight:800;font-size:17px;display:flex;align-items:center;justify-content:center}
'''
css = open(os.path.join(PL, 'estilo.css'), encoding='utf-8').read() + EXTRA
css = css.replace('FUENTES/', R('fonts') + '/').replace('PIZARRA', R('assets/pizarra.jpg')).replace('PAPELX', R('assets/papel.png')).replace('PAPEL', R('assets/papel.png')).replace('LOGO', R('assets/logo_nv.png'))
out = f'<!doctype html><meta charset=utf-8><style>{css}</style><body>'
for i, b in enumerate(S):
    piz = ''
    if i == 0: piz = IMG('mascot.png', 'left:36px;bottom:16px;width:104px;z-index:6;transform:rotate(-5deg)')
    if i == 9: piz = IMG('mascot.png', 'left:390px;top:330px;width:130px;z-index:6')
    out += f'<div class=s id=s{i + 1}><svg class=linea viewBox="{i * 540} 0 540 675">{LINEA}</svg>{b}{piz}<div class=nv></div></div>'
# AJUSTE de la portada: cada línea llena la tarjeta, entre 66 y 90 px CSS (132–180 px en el JPG; mínimo de Nico: 130)
out += '''<script>document.fonts.ready.then(() => {
  document.querySelectorAll('.portada').forEach(c => {
    c.style.fontSize = '90px';
    const caja = c.clientWidth - 32, ancho = caja * .97, max = Math.max(...[...c.querySelectorAll('.ln')].map(l => l.scrollWidth));
    const fs = Math.max(66, Math.min(90, Math.floor(90 * ancho / max)));
    c.style.fontSize = fs + 'px'; console.log('PORTADA: ' + fs * 2 + ' px en el JPG');
    if (max * fs / 90 > caja) console.log('PORTADA: el título no cabe');
  });
  // aviso si algún texto se sale de su tarjeta
  document.querySelectorAll('.papel:not(.precio),.eq,.fila,.aviso').forEach(el => { if (el.scrollHeight > el.clientHeight + 2 && getComputedStyle(el).height !== 'auto') console.log('DESBORDE en', el.closest('.s').id, el.className, el.scrollHeight, el.clientHeight); });
  window.ajustado = true;
});</script>'''
open(os.path.join(CAR, 'slides.html'), 'w', encoding='utf-8').write(out)
print('slides.html', len(S), 'diapositivas')
