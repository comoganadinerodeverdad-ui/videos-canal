import base64
M=base64.b64encode(open('mascot.png','rb').read()).decode()
def mascot(l,t,w,extra=''): return f'<img src="data:image/png;base64,{M}" style="position:absolute;left:{l}px;top:{t}px;width:{w}px;{extra}">'
STAR='<svg class=star viewBox="0 0 40 40" style="right:16px;top:30px"><path d="M20 2 L25 15 L39 16 L28 25 L32 38 L20 30 L8 38 L12 25 L1 16 L15 15Z" fill="#F0CD5A" stroke="#1B261F" stroke-width="2.5" stroke-linejoin="round"/></svg>'
def spark(x,y,s=14): return f'<svg style="position:absolute;left:{x}px;top:{y}px;width:{s}px" viewBox="0 0 20 20"><path d="M10 0 Q11 9 20 10 Q11 11 10 20 Q9 11 0 10 Q9 9 10 0Z" fill="#F1EAD6"/></svg>'
NV='<div class=nv></div>'
def foot(t,w=None,arrow=False):
    return f'<div class=foot><span>{t}</span></div>'
def title2(a,b,top=44): return f'<div class=t2 style="top:{top}px">{a}<br><i>{b}</i></div>'
# ---- icons (36px viewBox 48)
def ic(inner,bg): return f'<div class=ic style="background:{bg}"><svg viewBox="0 0 48 48" width="34" height="34" fill="none" stroke="#1B261F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{inner}</svg></div>'
I={
'dibujo':ic('<rect x="6" y="9" width="36" height="30" rx="4" fill="#F1EAD6"/><circle cx="16" cy="19" r="3.5" fill="#F0CD5A"/><path d="M8 35 L19 24 L27 31 L33 25 L41 34" stroke="#2B7A5A"/>','#CFE0EA'),
'tabla':ic('<rect x="7" y="8" width="34" height="32" rx="3" fill="#F1EAD6"/><path d="M7 19 H41 M7 29 H41 M24 8 V40"/>','#F7E3A3'),
'operacion':ic('<path d="M10 16 H22 M16 10 V22 M28 16 H40" /><path d="M10 34 L22 40 M22 34 L10 40" stroke="#E5836F"/><circle cx="34" cy="31" r="2" fill="#1B261F"/><circle cx="34" cy="41" r="2" fill="#1B261F"/><path d="M28 36 H40"/>','#BFE3D0'),
'ensayo':ic('<path d="M38 20 A14 14 0 1 0 36 33"/><path d="M38 9 V20 H27" />','#F3C7BC'),
'esquema':ic('<rect x="17" y="6" width="14" height="10" rx="2" fill="#F1EAD6"/><rect x="5" y="32" width="14" height="10" rx="2" fill="#F1EAD6"/><rect x="29" y="32" width="14" height="10" rx="2" fill="#F1EAD6"/><path d="M24 16 V24 M12 32 V24 H36 V32"/>','#CFE0EA'),
'regletas':ic('<rect x="6" y="26" width="16" height="16" rx="2" fill="#E5836F"/><rect x="26" y="26" width="16" height="16" rx="2" fill="#8DBBD6"/><rect x="16" y="8" width="16" height="16" rx="2" fill="#F0CD5A"/>','#F7E3A3'),
'estimar':ic('<path d="M10 18 Q17 11 24 18 T38 18"/><path d="M10 31 Q17 24 24 31 T38 31"/>','#BFE3D0'),
'sencillo':ic('<path d="M6 40 H16 V30 H26 V20 H36 V10 H42" /><circle cx="39" cy="7" r="3" fill="#F0CD5A"/>','#F3C7BC'),
}
def card(icon,t,d,color): return f'<div class=gc><b style="background:{color}"></b>{icon}<div><h4>{t}</h4><p>{d}</p></div></div>'
PIZZA='<svg viewBox="0 0 120 120" width="120" height="120"><circle cx="60" cy="60" r="54" fill="#E8B96A" stroke="#1B261F" stroke-width="4"/><circle cx="60" cy="60" r="44" fill="#F3D27A"/>'+''.join(f'<line x1="60" y1="60" x2="{60+44*__import__("math").cos(k*3.14159/4):.1f}" y2="{60+44*__import__("math").sin(k*3.14159/4):.1f}" stroke="#C99A4A" stroke-width="2.5"/>' for k in range(8))+'<circle cx="42" cy="44" r="6" fill="#E5836F" stroke="#1B261F" stroke-width="2"/><circle cx="76" cy="40" r="6" fill="#E5836F" stroke="#1B261F" stroke-width="2"/><circle cx="82" cy="72" r="6" fill="#E5836F" stroke="#1B261F" stroke-width="2"/><circle cx="46" cy="78" r="6" fill="#E5836F" stroke="#1B261F" stroke-width="2"/><circle cx="62" cy="60" r="5" fill="#8FCFAE" stroke="#1B261F" stroke-width="2"/></svg>'
CUAD='<svg viewBox="0 0 120 120" width="110" height="110"><rect x="14" y="30" width="52" height="68" rx="5" fill="#8DBBD6" stroke="#1B261F" stroke-width="4" transform="rotate(-8 40 64)"/><rect x="40" y="22" width="52" height="68" rx="5" fill="#F0CD5A" stroke="#1B261F" stroke-width="4" transform="rotate(6 66 56)"/><rect x="62" y="34" width="46" height="62" rx="5" fill="#E5836F" stroke="#1B261F" stroke-width="4"/><rect x="72" y="46" width="26" height="6" fill="#F1EAD6"/><rect x="72" y="58" width="26" height="6" fill="#F1EAD6"/></svg>'
def kid(c,x,y,bub):
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;width:64px" viewBox="0 0 64 96"><circle cx="32" cy="26" r="20" fill="{c}" stroke="#1B261F" stroke-width="3.5"/><circle cx="25" cy="23" r="2.5" fill="#1B261F"/><circle cx="39" cy="23" r="2.5" fill="#1B261F"/><path d="M24 32 Q32 40 40 32" stroke="#1B261F" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M6 92 Q6 54 32 54 Q58 54 58 92Z" fill="{c}" stroke="#1B261F" stroke-width="3.5"/></svg><div class=bub style="left:{x+8}px;top:{y-34}px">{bub}</div>'
S=[]
# 1 PORTADA (misma que siempre)
S.append(f'''{spark(48,40)}
<div class=card style="left:35px;top:55px;width:470px;height:210px"><div class=h style="font-size:31px;margin-top:38px;line-height:1.3">¿Tu alumnado elige<br>cómo resolver?</div></div>
<div class=gpill style="left:95px;top:200px;width:350px">CRITERIO DE MATES</div>{STAR}
<div class=box style="left:50px;top:290px;width:440px;height:76px"><b>Criterio 2.1 · tercer ciclo</b><span>elegir y justificar la estrategia</span></div>
{mascot(40,422,207)}
<div class=chip style="left:280px;top:412px;background:#8DBBD6">Dibujo</div><div class=chip style="left:280px;top:477px;background:#E5836F">Tabla</div><div class=chip style="left:280px;top:542px;background:#F0CD5A">Operación</div>
<div class=desl><b>DESLIZA</b><svg viewBox="0 0 40 24" width="34"><path d="M2 12 H34 M24 3 L35 12 L24 21" stroke="#1B261F" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>''')
# 2 criterio
S.append(f'''{spark(30,310)}<div class=card style="left:35px;top:55px;width:470px;height:270px"><div class=h style="font-size:26px;margin-top:66px;line-height:1.3;padding:0 14px">Seleccionar entre diferentes estrategias para resolver un problema, <u>justificando la elección</u>.</div></div>
<div class=lab style="background:#E5836F;top:40px">EL CRITERIO, TAL CUAL</div>{STAR}
<div class=box style="left:50px;top:342px;width:440px"><b>Decreto 66/2022</b><span>Cantabria · Matemáticas · tercer ciclo</span></div>
{kid('#8DBBD6',60,475,'÷')}{kid('#E5836F',140,490,'?')}{kid('#F0CD5A',220,470,'▦')}{kid('#8FCFAE',300,490,'≈')}{kid('#C4915A',380,475,'✎')}
{foot('Lo desmontamos en 4 piezas')}''')
# 3 cuatro piezas
def row(n,t,d,c,top,tc='#1B261F'): return f'<div class=rw style="top:{top}px"><div class=rl style="background:{c};color:{tc}">{n}</div><div class=rt><b>{t}</b><span>{d}</span></div></div>'
S.append(f'''{title2('El criterio,','en cuatro piezas')}{STAR}
{row('1','SELECCIONAR','Elige el alumno, no el maestro','#8DBBD6',150)}
{row('2','DIFERENTES ESTRATEGIAS','Conoce varios caminos','#E5836F',262)}
{row('3','UN PROBLEMA','De verdad, no de rutina','#F0CD5A',374)}
{row('4','JUSTIFICAR LA ELECCIÓN','Explica el porqué','#8FCFAE',486)}
{foot('Cuatro piezas, un criterio')}''')
# 4 estrategias
G=[card(I['dibujo'],'Dibujo','Lo pinta para verlo','#8DBBD6'),card(I['tabla'],'Tabla','Ordena los datos','#8DBBD6'),
   card(I['operacion'],'Operación','Suma, resta, ×, ÷','#E5836F'),card(I['ensayo'],'Ensayo y error','Prueba y corrige','#E5836F'),
   card(I['esquema'],'Esquema','Mapa de las partes','#F0CD5A'),card(I['regletas'],'Regletas','Lo toca y lo mueve','#F0CD5A'),
   card(I['estimar'],'Estimar','Calcula «más o menos»','#8FCFAE'),card(I['sencillo'],'Uno más fácil','Empieza con números pequeños','#8FCFAE')]
S.append(f'''<div class=hc style="background:#8FCFAE"><svg viewBox="0 0 48 48" width="44" fill="none" stroke="#1B261F" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 38 H20 Q24 38 24 30 V18 Q24 10 32 10 H40 M33 3 L40 10 L33 17 M24 28 Q24 38 32 38 H40 M33 31 L40 38 L33 45"/></svg></div>
<div class=ht><small>¿CUÁLES?</small><div>Diferentes</div><i>estrategias</i></div>{STAR}{spark(500,128)}
<div class=grid2>{''.join(G)}</div>{foot('Cuantas más conoce, mejor elige')}''')
# 5 qué observamos
def chk(c,t,d,top): return f'<div class=ck style="top:{top}px"><em style="background:{c}"><svg viewBox="0 0 24 24" width="26"><path d="M5 12.5 L10 17.5 L19 7" stroke="#1B261F" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></em><div><b>{t}</b><span>{d}</span></div></div>'
S.append(f'''{title2('¿Qué observamos','cuando resuelven?')}{STAR}
{chk('#8FCFAE','Conoce varias estrategias','No siempre usa la misma',160)}
{chk('#F0CD5A','Elige con sentido','La que mejor encaja con el problema',270)}
{chk('#E5836F','Lo explica con sus palabras','Dice por qué la eligió',380)}
<div class=box style="left:50px;top:508px;width:440px"><b>Observar mientras trabajan</b><span>no solo corregir al final</span></div>
{foot('Mirar el camino, no solo el resultado')}''')
# 6 actividad 1
S.append(f'''<div class=lab style="background:#8DBBD6;color:#1B261F;top:22px">ACTIVIDAD 1</div>{title2('Pizzas para repartir','Elige tu camino',58)}{STAR}
<div class=card style="left:35px;top:158px;width:470px;height:150px;text-align:left"><div style="position:absolute;left:18px;top:18px">{PIZZA.replace('width="120" height="120"','width="112" height="112"')}</div><div class=h style="position:absolute;left:146px;top:0;bottom:0;display:flex;align-items:center;right:18px;font-size:22px;line-height:1.3"><div>Hay <u>5 pizzas</u> para <u>8 amigos</u>. ¿Cuánto toca a cada uno?</div></div></div>
{row('1','Elige','dibujo, operación o regletas','#8DBBD6',330)}
{row('2','Resuélvelo','a tu manera','#E5836F',430)}
{row('3','Explica','«Elegí… porque…»','#F0CD5A',530)}
{foot('Elegir y explicar')}'''.replace("top:330px","top:330px;height:88px").replace("top:430px","top:430px;height:88px").replace("top:530px","top:530px;height:80px"))
# 7 actividad 2
S.append(f'''<div class=lab style="background:#E5836F;top:22px">ACTIVIDAD 2</div>{title2('Dos caminos','un mismo resultado',58)}{STAR}
<div class=card style="left:35px;top:158px;width:470px;height:150px;text-align:left"><div style="position:absolute;left:18px;top:20px">{CUAD}</div><div class=h style="position:absolute;left:140px;top:0;bottom:0;display:flex;align-items:center;right:16px;font-size:19px;line-height:1.3"><div>Compras <u>3 cuadernos de 2,50 €</u> y <u>un boli de 1,20 €</u>. Pagas con 10 €. ¿Cuánto te devuelven?</div></div></div>
{row('1','Resuélvelo','de una forma','#8DBBD6',330)}
{row('2','Ahora','de otra forma distinta','#E5836F',430)}
{row('3','Decide','cuál prefieres y por qué','#F0CD5A',530)}
{foot('Comparar caminos')}'''.replace("top:330px","top:330px;height:88px").replace("top:430px","top:430px;height:88px").replace("top:530px","top:530px;height:80px"))
# 8 ojo
S.append(f'''{title2('Muchos caminos,','una misma respuesta')}{STAR}
<div class=card style="left:35px;top:155px;width:470px;height:330px;background:#F1EAD6"><div class=lab2>OJO AL EVALUAR</div>
<svg viewBox="0 0 470 330" style="position:absolute;left:0;top:0;width:470px;height:330px"><path d="M40 230 C170 220 290 190 410 100" stroke="#F0CD5A" stroke-width="9" fill="none" stroke-linecap="round" stroke-dasharray="1 14"/><path d="M40 270 C170 270 300 200 410 100" stroke="#E5836F" stroke-width="9" fill="none" stroke-linecap="round" stroke-dasharray="1 14"/><path d="M40 310 C180 320 320 210 410 100" stroke="#8DBBD6" stroke-width="9" fill="none" stroke-linecap="round" stroke-dasharray="1 14"/><path d="M410 70 L420 92 L443 94 L426 109 L431 132 L410 120 L389 132 L394 109 L377 94 L400 92Z" fill="#F0CD5A" stroke="#1B261F" stroke-width="3.5" stroke-linejoin="round"/>
<text x="46" y="220" font-family="Poppins" font-weight="700" font-size="13" fill="#1B261F">Dibujo</text><text x="46" y="262" font-family="Poppins" font-weight="700" font-size="13" fill="#1B261F">Tabla</text><text x="46" y="302" font-family="Poppins" font-weight="700" font-size="13" fill="#1B261F">Operación</text></svg></div>
{mascot(28,500,105)}
<div class=gb style="left:150px;top:500px;width:345px;height:96px"><b>Si solo miras la respuesta correcta, no evalúas todo el criterio</b></div>
{foot('Opciones distintas, el mismo criterio')}'''.replace('<div class=foot>','<div class=foot style="display:none">'))
# 9 CTA
S.append(f'''{spark(40,40)}<div class=card style="left:35px;top:55px;width:470px;height:170px"><div class=h style="font-size:31px;margin-top:38px;line-height:1.3">Más actividades<br>para este criterio</div></div>{STAR}
{mascot(30,270,235)}
<div class=gb style="left:275px;top:310px;width:220px;height:140px;background:#1f2c26;border:3px solid #C4A470"><b style="font-family:Lora,serif;color:#F1EAD6;font-size:20px;line-height:1.35">Los iré subiendo a la web<br><span style="color:#C4A470;font-size:16px;font-family:Poppins;font-weight:600">(enlace en mi perfil)</span></b></div>
<svg style="position:absolute;left:362px;top:470px;width:46px" viewBox="0 0 40 52"><path d="M4 2 H36 V50 L20 38 L4 50Z" fill="#C4A470" stroke="#1B261F" stroke-width="3" stroke-linejoin="round"/></svg>
{foot('La pizarra de Nico')}''')
# 10 pregunta
S.append(f'''{spark(40,40)}<div class=card style="left:35px;top:55px;width:470px;height:230px"><div class=h style="font-size:32px;margin-top:44px;line-height:1.3">¿Pides siempre que<br>justifiquen su<br>estrategia?</div></div>{STAR}
{mascot(30,320,205)}
<div class=gb style="left:270px;top:350px;width:225px;height:110px;background:#1f2c26;border:3px solid #C4A470"><b style="font-family:Lora,serif;color:#F1EAD6;font-size:20px;line-height:1.35">Cuéntame cómo lo<br>haces en tu aula</b></div>
<div class=src>Criterio: Decreto 66/2022 (Cantabria)</div>
{foot('Cuéntamelo en comentarios')}''')
css='''*{box-sizing:border-box;margin:0}html,body{background:#111}
.s{position:relative;width:540px;height:675px;background:#2D3E36;overflow:hidden;font-family:Poppins,sans-serif;color:#1B261F}
.c{position:absolute;border-radius:50%;background:rgba(241,234,214,.055)}
.card{position:absolute;background:#F1EAD6;border:3px solid #1B261F;border-radius:32px;text-align:center}
.h{font-family:Lora,serif;font-weight:700;color:#1B261F}.h u{text-decoration:underline;text-decoration-color:#E5836F;text-decoration-thickness:3px;text-underline-offset:4px}
.gpill{position:absolute;background:#C4A470;border:3px solid #1B261F;border-radius:999px;height:50px;line-height:44px;text-align:center;font-weight:800;font-size:24px;letter-spacing:.3px}
.lab{position:absolute;left:50%;transform:translateX(-50%);z-index:3;padding:5px 22px;border:3px solid #1B261F;border-radius:999px;font-weight:800;font-size:14px;color:#fff;white-space:nowrap}
.lab2{position:absolute;left:24px;top:22px;background:#1B261F;color:#F1EAD6;border:2px solid #C4A470;border-radius:999px;padding:4px 16px;font-weight:700;font-size:12px}
.box{position:absolute;background:#1f2c26;border:2px solid #C4A470;border-radius:20px;padding:9px;text-align:center;color:#F1EAD6}
.box b{display:block;font-weight:700;font-size:18px}.box span{display:block;color:#C4A470;font-weight:600;font-size:16px}
.chip{position:absolute;width:210px;height:55px;border:3px solid #1B261F;border-radius:18px;text-align:center;line-height:49px;font-weight:700;font-size:19px}
.desl{position:absolute;left:50px;top:622px;width:260px;height:40px;background:#F1EAD6;border:3px solid #1B261F;border-radius:999px;display:flex;align-items:center;justify-content:space-between;padding:0 26px 0 40px}.desl b{font-weight:800;font-size:18px}
.foot{position:absolute;left:36px;bottom:14px}.foot span{display:inline-block;background:#C4A470;border:3px solid #1B261F;border-radius:999px;font-weight:700;font-size:16px;padding:7px 24px;height:40px;line-height:24px}
.nv{position:absolute;right:20px;bottom:14px;width:64px;height:64px;border-radius:50%;background:url(LOGO_NV_URI) center/cover no-repeat}
.star{position:absolute;width:44px;z-index:4}
.t2{position:absolute;left:0;right:0;text-align:center;font-family:Lora,serif;font-weight:700;font-size:27px;line-height:1.3;color:#F1EAD6}.t2 i{font-style:normal;color:#C4A470}
.rw{position:absolute;left:35px;width:470px;height:98px;background:#F1EAD6;border:3px solid #1B261F;border-radius:22px;display:flex;overflow:hidden}
.rl{width:96px;display:flex;align-items:center;justify-content:center;font-family:Lora,serif;font-weight:700;font-size:36px;border-right:3px solid #1B261F;flex:none}
.rt{padding:0 16px;display:flex;flex-direction:column;justify-content:center}.rt b{font-weight:800;font-size:17px;line-height:1.2}.rt span{font-weight:600;font-size:15px;color:#3b4d43;margin-top:4px}
.ck{position:absolute;left:35px;width:470px;height:92px;background:#F1EAD6;border:3px solid #1B261F;border-radius:22px;display:flex;align-items:center;gap:16px;padding:0 18px}
.ck em{width:46px;height:46px;border-radius:50%;border:3px solid #1B261F;display:flex;align-items:center;justify-content:center;flex:none}
.ck b{display:block;font-weight:800;font-size:19px}.ck span{display:block;font-weight:600;font-size:15px;color:#3b4d43;margin-top:3px}
.hc{position:absolute;left:35px;top:38px;width:80px;height:80px;border-radius:50%;border:3px solid #1B261F;display:flex;align-items:center;justify-content:center}
.ht{position:absolute;left:132px;top:36px;font-family:Lora,serif;font-weight:700;font-size:28px;line-height:1.2;color:#F1EAD6}.ht small{display:block;font-family:Poppins;font-weight:700;font-size:16px;color:#C4A470}.ht i{font-style:normal;color:#C4A470}
.grid2{position:absolute;left:35px;top:158px;width:470px;display:grid;grid-template-columns:1fr 1fr;gap:12px 12px}
.gc{position:relative;height:104px;background:#F1EAD6;border:3px solid #1B261F;border-radius:20px;display:flex;align-items:center;gap:10px;padding:0 10px 0 18px;overflow:hidden}
.gc b{position:absolute;left:0;top:0;bottom:0;width:8px}
.gc h4{font-weight:800;font-size:17px;line-height:1.1}.gc p{font-weight:600;font-size:12.5px;color:#3b4d43;margin-top:3px;line-height:1.25}
.ic{width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}
.bub{position:absolute;width:48px;height:34px;background:#F1EAD6;border:3px solid #1B261F;border-radius:14px;text-align:center;line-height:28px;font-weight:800;font-size:18px}
.gb{position:absolute;background:#C4A470;border:3px solid #1B261F;border-radius:22px;display:flex;align-items:center;justify-content:center;text-align:center;padding:10px 16px}.gb b{font-weight:700;font-size:17px;line-height:1.3}
.src{position:absolute;left:0;right:0;bottom:66px;text-align:center;font-weight:600;font-size:13px;color:#F1EAD6}'''
out=f'<!doctype html><meta charset=utf-8><style>{css}</style><body>'
circs=[(-60,-50,150),(440,560,180),(420,100,70),(10,420,120)]
for i,b in enumerate(S):
    cs=''.join(f'<div class=c style="left:{x}px;top:{y}px;width:{w}px;height:{w}px"></div>' for x,y,w in circs)
    out+=f'<div class=s id=s{i}>{cs}{b}{NV}</div>'
LOGO=base64.b64encode(open('../../2026-12-11/logo_nv.png','rb').read()).decode()   # símbolo NV del perfil de Nico
out=out.replace('LOGO_NV_URI','data:image/png;base64,'+LOGO)
open('slides2.html','w',encoding='utf-8').write(out)
