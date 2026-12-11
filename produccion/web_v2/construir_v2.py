import re, sys
src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()

# ---------- cabecera: PWA, descripción, tema
h = h.replace('<link rel="icon" type="image/png" href="favicon.png">',
 '<link rel="icon" type="image/png" href="favicon.png"><link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#2D3E36">'
 '<link rel="apple-touch-icon" href="iconos/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Pizarra Nico">')
h = h.replace('<title>La pizarra de Nico</title>', '<title>La pizarra de Nico · Ideas y fichas gratis para evaluar mejor en primaria</title>')

# ---------- menú: buscar y fichas adaptadas
h = h.replace('<button data-i="5">Vídeos</button></nav>',
 '<button data-i="5">Vídeos</button><button data-i="6">Fichas adaptadas</button></nav>')
h = h.replace('<button class="burger"', '<button class="lupa" id="abrirBuscar" aria-label="Buscar"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg></button><button class="burger"')

# ---------- portada nueva (sustituye la sección #pizarra)
ini = h.index('<section class="room r1" id="pizarra">'); fin = h.index('</section>', ini) + len('</section>')
PIZ = '<svg viewBox="-130 -170 260 400" aria-hidden="true"><g stroke="#1B261F" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M-45,125 L-55,185" fill="none"/><ellipse cx="-62" cy="192" rx="32" ry="16" fill="#E5836F"/><path d="M45,125 L55,185" fill="none"/><ellipse cx="62" cy="192" rx="32" ry="16" fill="#E5836F"/><path d="M115,-20 L170,-80" fill="none"/><circle cx="174" cy="-86" r="16" fill="#F1EAD6"/><rect x="-115" y="-150" width="230" height="285" rx="26" fill="#C28E5A"/><rect x="-97" y="-132" width="194" height="225" rx="14" fill="#2F4A3C"/><rect x="-97" y="100" width="194" height="26" rx="8" fill="#C28E5A"/><circle cx="-42" cy="-70" r="30" fill="#fff"/><circle cx="-34" cy="-78" r="13" fill="#1B261F" stroke="none"/><circle cx="42" cy="-70" r="30" fill="#fff"/><circle cx="50" cy="-78" r="13" fill="#1B261F" stroke="none"/><path d="M-34,-8 Q0,32 34,-8" fill="#fff"/><path d="M-62,58 L-20,28 L10,52 L58,18" fill="none" stroke="#F1EAD6"/></g></svg>'
PORTADA = f'''<section class="room r1" id="pizarra">
<div class="hero"><div class="htxt"><p class="etq">LA PIZARRA DE NICO · MAESTRO DE PRIMARIA</p>
<h1>Ideas y fichas <span class="sub2">gratis</span> para evaluar mejor en primaria</h1>
<p class="lead">Analizo los criterios de evaluación pieza a pieza y los convierto en retos para el alumnado, listos para descargar. Sin registro y sin pagar nada.</p>
<div class="cta"><a class="btn big" href="#cursos" data-scroll="cursos">Elegir curso ↓</a><a class="btn big alt2" href="#como" data-scroll="como">Cómo funciona</a></div>
<p class="mini"><button class="lnk" id="ent">Entrar en el aula por áreas →</button> <button class="lnk" id="instalar" hidden>· Instalar como app</button></p>
<div class="perfil" id="areas" hidden><button class="btn" data-go="1">Lengua</button><button class="btn" data-go="2">Matemáticas</button><button class="btn" data-go="3">Conocimiento del medio</button><button class="btn" data-go="4">Mi forma de enseñar</button><button class="btn" data-go="5">Vídeos</button><button class="btn" data-go="6">Fichas adaptadas</button></div></div>
<div class="hpiz"><div class="pizarra-mini"><span>Criterio 5.1</span><b>1 · Producir</b><b>2 · Coherencia</b><b>3 · Proceso</b></div><div class="piz-hero">{PIZ}</div></div></div>
<div class="cifras" id="cifras"></div>
<div class="nov"><b>Novedades</b><div id="novedades"></div></div>
<div class="bloque" id="cursos"><h2>¿Qué curso das?</h2><p class="lead2">Elige tu curso y te enseño lo que hay para él.</p>
<div class="cursos"><button data-c="1">1.º</button><button data-c="2">2.º</button><button data-c="3">3.º</button><button data-c="4">4.º</button><button data-c="5">5.º</button><button data-c="6">6.º</button></div>
<div class="panel" id="panelCurso" hidden></div></div>
<div class="bloque prueba"><div><h2>Prueba antes de nada</h2><p class="lead2">Así es una ficha: un reto real para el alumnado, con su guía para el maestro.</p>
<ul class="ok"><li>Gratis y sin registro</li><li>Cada reto sale de un criterio del decreto</li><li>Con lo que vas a observar para evaluar</li></ul>
<a class="btn big" id="muestra" href="materiales/lengua-reto1-la-carta.pdf" download>⬇ Descarga una ficha de muestra (PDF)</a></div>
<img class="portadaPdf" src="materiales/miniaturas/lengua-reto1-la-carta.jpg" alt="Primera hoja de la ficha «La carta para otra clase»" loading="lazy"></div>
<div class="bloque" id="como"><h2>Cómo funciona</h2><p class="lead2">Tres pasos y la tienes en clase.</p>
<div class="pasos"><div><em>1</em><h3>Elige tu curso</h3><p>O busca por área o por título. Cada criterio viene explicado pieza a pieza.</p></div>
<div><em>2</em><h3>Descarga la ficha</h3><p>En PDF, gratis. Elige la versión que necesita cada alumno.</p></div>
<div><em>3</em><h3>Úsala en clase</h3><p>Cada reto dice en qué fijarte para evaluar justo lo que pide el criterio.</p></div></div></div>
<div class="bloque adapt"><h2>Fichas adaptadas</h2><p class="lead2">Misma ficha y mismo criterio, con distintos apoyos para que todo tu alumnado llegue.</p>
<div class="vers" id="versCortas"></div><button class="btn big" data-go="6">Ver cómo son →</button></div>
<div class="bloque redes"><h2>Sígueme</h2><p class="lead2">Cada semana, una idea nueva en vídeo.</p><a class="btn alt" href="https://www.instagram.com/la.pizarra.de.nico/">Instagram</a><a class="btn alt" href="https://www.tiktok.com/@la.pizarra.de.nico">TikTok</a><a class="btn alt" href="https://www.youtube.com/@lapizarradenico">YouTube</a></div>
<footer class="pie"><p>No pido datos de nadie: sin registro, sin cuentas y sin anuncios. Las fichas no llevan datos de alumnado ni de ningún centro.</p>
<p>Criterios: Decreto 66/2022 (Cantabria), BOC n.º 135. Ilustraciones propias. Siempre cito a los autores en los que me inspiro.</p><p>© La pizarra de Nico</p></footer>
</section>'''
h = h[:ini] + PORTADA + h[fin:]

# ---------- página de fichas adaptadas (nueva sala) antes de </main>
ADAPT = '''<section class="room r7" id="adaptadas"><div class="card"><i style="background:var(--mint)"></i><h2>Fichas adaptadas</h2><p class="sub">Misma ficha, varias versiones</p>
<p>Cada reto puede tener varias versiones con <b>el mismo objetivo, el mismo contenido y el mismo criterio de evaluación</b>. Solo cambia cómo llega al alumno: la letra, los apoyos, los pasos o el reto extra. Así, toda la clase trabaja lo mismo y se corrige junta.</p>
<div id="versLargas"></div>
<h3 class="sec">Cómo encaja con el DUA</h3><p>Son medidas ordinarias de acceso y de metodología, no adaptaciones significativas. Están pensadas desde el Diseño Universal para el Aprendizaje: varias formas de presentar la información, de expresarse y de implicarse.</p>
<div class="aviso">Esta web no diagnostica ni decide medidas: eso lo decide el equipo docente con orientación. Las versiones son por tipo de apoyo y no llevan datos de ningún alumno.</div>
<p class="src">Las versiones se van publicando poco a poco. En cada ficha verás cuáles están ya listas y cuáles están «en preparación». Pictogramas: ilustraciones propias.</p></div></section>
'''
h = h.replace('</main>', ADAPT + '</main>')

# ---------- buscador (capa)
h = h.replace('<button id="back"', '''<div id="buscador" hidden><div class="bcaja"><div class="bfila"><input id="q" type="search" placeholder="Busca una ficha, un área o un vídeo…" aria-label="Buscar" autocomplete="off"><button class="vb" id="cerrarBuscar" aria-label="Cerrar">×</button></div><div id="res"></div></div></div>
<button id="back"''')

# ---------- visor: miniatura + selector de versión (sustituye draw())
viejo = h[h.index('[].forEach.call(document.querySelectorAll(\'.viewer\')'):h.index('var last=0,t;')]
VISOR = r'''
var VERS=[{k:'estandar',n:'Estándar',c:'#C4A470',d:'La de toda la clase.',m:[]},
{k:'lectura',n:'Lectura fácil',c:'#8DBBD6',p:'dislexia o dificultades de lectura',d:'Letra grande sin serifa, interlineado amplio, frases cortas y menos texto en cada hoja.',m:[['Letra de alta legibilidad, grande y sin serifa','Representación'],['Interlineado amplio y frases cortas','Representación'],['Menos texto por hoja y enunciados leídos en voz alta la primera vez','Representación']]},
{k:'visual',n:'Apoyos visuales',c:'#8FCFAE',p:'TEA o quien necesita anticipación',d:'Secuencia de pasos con imágenes, espacios claros y anticipación: «primero…, después…».',m:[['Pasos en secuencia con apoyo visual','Representación'],['Anticipación: primero, después, al final','Implicación'],['Espacios de respuesta claros y siempre en el mismo sitio','Acción y expresión']]},
{k:'pasos',n:'Paso a paso',c:'#F0CD5A',p:'TDAH o dificultades de atención',d:'Una tarea por hoja, pasos muy cortos, casillas para marcar lo hecho y tiempos orientativos.',m:[['Una tarea por hoja','Implicación'],['Casillas para marcar lo hecho','Acción y expresión'],['Tiempos orientativos en cada paso','Implicación']]},
{k:'ampliacion',n:'Ampliación',c:'#E5836F',p:'altas capacidades o quien quiere más',d:'El mismo reto con una pregunta más abierta o una vuelta más.',m:[['Pregunta abierta o reto extra','Implicación'],['Más autonomía para elegir cómo hacerlo','Acción y expresión']]}];
var VIEW={};
[].forEach.call(document.querySelectorAll('.viewer'),function(v){var set=SETS[v.dataset.set],i=0,ver='estandar',top=v.querySelector('.vt'),body=v.querySelector('.vbody');
function mini(f){return f.replace('materiales/','materiales/miniaturas/').replace('.pdf','.jpg')}
function draw(){var it=set[i],vv=(it.v||{});vv.estandar=it.file;var V=VERS.filter(function(x){return x.k===ver})[0];top.textContent=(i+1)+' de '+set.length;
var h='<div class="vgrid"><img class="vmini" src="'+mini(it.file)+'" alt="Primera hoja de «'+it.t+'»" loading="lazy"><div><h3>'+it.t+'</h3><p>'+it.d+'</p></div></div>';
if(it.f.length){h+='<p class="fij"><b>En qué nos vamos a fijar</b></p><ul>'+it.f.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul>'}
h+='<p class="src">'+it.h+'</p>';
if(it.f.length){h+='<p class="fij"><b>Versión</b></p><div class="selv" role="radiogroup" aria-label="Versión de la ficha">'+VERS.map(function(x){var lista=!!vv[x.k];return '<button role="radio" aria-checked="'+(x.k===ver)+'" data-v="'+x.k+'" style="--c:'+x.c+'" class="'+(x.k===ver?'on':'')+(lista?'':' prep')+'">'+x.n+(lista?'':' <small>pronto</small>')+'</button>'}).join('')+'</div>';
if(ver!=='estandar')h+='<p class="vdesc"><b>'+V.n+'</b> (pensada para '+V.p+'): '+V.d+'</p>'}
h+=vv[ver]?'<a class="btn" href="'+vv[ver]+'" download>Descargar PDF'+(ver==='estandar'?'':' · '+V.n)+'</a>':'<span class="btn off" aria-disabled="true">En preparación</span>';
body.innerHTML=h;[].forEach.call(body.querySelectorAll('.selv button'),function(b){b.addEventListener('click',function(){ver=b.dataset.v;draw()})})}
v.querySelector('[data-d="-1"]').addEventListener('click',function(){i=(i+set.length-1)%set.length;draw()});
v.querySelector('[data-d="1"]').addEventListener('click',function(){i=(i+1)%set.length;draw()});
VIEW[v.dataset.set]={el:v,show:function(k){i=k;draw()}};draw()});
'''
h = h.replace(viejo, VISOR)

# ---------- go(): ahora con 8 salas y saltos internos
h = h.replace("function go(i){i=Math.max(0,Math.min(rooms.length-1,i));", "function go(i){i=Math.max(0,Math.min(rooms.length-1,i));if(typeof nvClose==='function')nvClose();")

# ---------- lógica nueva al final del script
EXTRA = r'''
/* ===== datos editables a mano ===== */
var CRITERIOS=[{area:'Lengua',sala:1,set:'L',crit:'5.1',ciclo:3,t:'Producir textos escritos con plan, revisión y versión final'},
{area:'Conocimiento del medio',sala:3,set:'M',crit:'2.3',ciclo:3,t:'Diseñar y realizar experimentos guiados'}];
// Lo último que se ha subido (lo actualiza Nico): tipo, título, enlace o acción
var NOVEDADES=[{tipo:'Fichas',t:'5 experimentos de Conocimiento del medio (criterio 2.3)',go:3,set:'M',k:1},
{tipo:'Carrusel',t:'El criterio 5.1 de Lengua, pieza a pieza',url:'https://www.instagram.com/p/DgwkYRGESUm/'},
{tipo:'Reel',t:'¿Quién empezó? Convivencia en el aula',url:'https://www.instagram.com/reel/Dgt_k3HhAxh/'},
{tipo:'Fichas',t:'5 retos de escritura de Lengua (criterio 5.1)',go:1,set:'L',k:1}];
var AREAS={L:'Lengua',M:'Conocimiento del medio'},SALAS={L:1,M:3};
/* ===== cifras reales, calculadas de lo que hay ===== */
var nF=0,nR=0;Object.keys(SETS).forEach(function(k){SETS[k].forEach(function(it){nF++;if(it.f.length)nR++})});
var nV=document.querySelectorAll('#redes .vid').length;
document.getElementById('cifras').innerHTML=[[nF,'fichas en PDF para descargar'],[nR,'retos y experimentos para el alumnado'],[CRITERIOS.length,'criterios analizados pieza a pieza'],['0 €','sin registro y sin anuncios']].map(function(c){return '<div><b>'+c[0]+'</b><span>'+c[1]+'</span></div>'}).join('');
/* ===== abrir una ficha concreta desde fuera ===== */
function abrir(sala,set,k){go(sala);if(set&&VIEW[set]){var v=VIEW[set].el,p=v.parentElement;while(p&&p!==document.body){if(p.tagName==='DETAILS')p.open=true;p=p.parentElement}VIEW[set].show(k||0);setTimeout(function(){v.scrollIntoView({behavior:'smooth',block:'center'})},60)}}
document.getElementById('novedades').innerHTML=NOVEDADES.map(function(n,i){return (n.url?'<a class="nv" href="'+n.url+'">':'<button class="nv" data-n="'+i+'">')+'<em>'+n.tipo+'</em>'+n.t+(n.url?'</a>':'</button>')}).join('');
[].forEach.call(document.querySelectorAll('button.nv'),function(b){b.addEventListener('click',function(){var n=NOVEDADES[+b.dataset.n];abrir(n.go,n.set,n.k)})});
/* ===== entrar por curso ===== */
var CICLO={1:1,2:1,3:2,4:2,5:3,6:3},NC={1:'primer',2:'segundo',3:'tercer'};
[].forEach.call(document.querySelectorAll('.cursos button'),function(b){b.addEventListener('click',function(){
[].forEach.call(document.querySelectorAll('.cursos button'),function(x){x.classList.toggle('on',x===b)});
var c=+b.dataset.c,ci=CICLO[c],L=CRITERIOS.filter(function(x){return x.ciclo===ci}),p=document.getElementById('panelCurso');
var h='<h3>'+c+'.º de primaria · '+NC[ci]+' ciclo</h3>';
if(L.length){h+=L.map(function(x){var n=SETS[x.set].filter(function(i){return i.f.length}).length;return '<div class="pc"><div><b>'+x.area+' · criterio '+x.crit+'</b><span>'+x.t+' · '+n+' retos + guía</span></div><button class="btn" data-s="'+x.sala+'" data-set="'+x.set+'">Ver fichas →</button></div>'}).join('')}
else{h+='<p>Todavía no hay fichas de este ciclo: estoy empezando por el tercero. Mientras tanto, las ideas de <b>Mi forma de enseñar</b> y los <b>vídeos</b> sirven para cualquier curso, y muchos retos del tercer ciclo se pueden adaptar.</p><button class="btn" data-s="4">Mi forma de enseñar →</button><button class="btn alt" data-s="5">Vídeos →</button>'}
p.innerHTML=h;p.hidden=false;[].forEach.call(p.querySelectorAll('[data-s]'),function(x){x.addEventListener('click',function(){abrir(+x.dataset.s,x.dataset.set,1)})});
try{localStorage.setItem('curso',c)}catch(e){}})});
try{var cg=localStorage.getItem('curso');if(cg){var bc=document.querySelector('.cursos [data-c="'+cg+'"]');if(bc)bc.click()}}catch(e){}
/* ===== versiones ===== */
document.getElementById('versCortas').innerHTML=VERS.map(function(x){return '<span style="--c:'+x.c+'">'+x.n+'</span>'}).join('');
document.getElementById('versLargas').innerHTML=VERS.map(function(x){return '<div class="vl" style="--c:'+x.c+'"><h4>'+x.n+'</h4><p>'+(x.p?'<span class="sub">Pensada para '+x.p+'</span><br>':'')+x.d+'</p>'+(x.m.length?'<table><tr><th>Qué cambia</th><th>Principio DUA</th></tr>'+x.m.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+r[1]+'</td></tr>'}).join('')+'</table>':'')+'</div>'}).join('');
/* ===== saltos suaves en la portada ===== */
[].forEach.call(document.querySelectorAll('[data-scroll]'),function(a){a.addEventListener('click',function(e){e.preventDefault();document.getElementById(a.dataset.scroll).scrollIntoView({behavior:'smooth'})})});
/* ===== buscador ===== */
var IDX=[];Object.keys(SETS).forEach(function(k){SETS[k].forEach(function(it,j){IDX.push({t:it.t,a:AREAS[k],tipo:it.f.length?'Ficha':'Guía',run:function(){abrir(SALAS[k],k,j)}})})});
[].forEach.call(document.querySelectorAll('.room'),function(r,ri){[].forEach.call(r.querySelectorAll('.vid b'),function(b){if(ri===5)IDX.push({t:b.textContent,a:'Vídeos',tipo:'Vídeo',run:function(){go(5)}})})});
CRITERIOS.forEach(function(x){IDX.push({t:'Criterio '+x.crit+': '+x.t,a:x.area,tipo:'Criterio',run:function(){abrir(x.sala,x.set,0)}})});
IDX.push({t:'Fichas adaptadas: lectura fácil, apoyos visuales, paso a paso, ampliación',a:'Mi forma de enseñar',tipo:'Página',run:function(){go(6)}});
function norm(s){return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'')}
var bus=document.getElementById('buscador'),q=document.getElementById('q'),res=document.getElementById('res');
function pinta(){var w=norm(q.value.trim());var L=w?IDX.filter(function(x){return norm(x.t+' '+x.a+' '+x.tipo).indexOf(w)>=0}):IDX.slice(0,8);
res.innerHTML=L.length?L.map(function(x){return '<button data-k="'+IDX.indexOf(x)+'"><em>'+x.tipo+' · '+x.a+'</em>'+x.t+'</button>'}).join(''):'<p class="vacio">No encuentro nada con «'+q.value+'». Prueba con «carta», «agua» o «Lengua».</p>';
[].forEach.call(res.querySelectorAll('button'),function(b){b.addEventListener('click',function(){bus.hidden=true;IDX[+b.dataset.k].run()})})}
document.getElementById('abrirBuscar').addEventListener('click',function(){bus.hidden=false;q.value='';pinta();setTimeout(function(){q.focus()},30)});
document.getElementById('cerrarBuscar').addEventListener('click',function(){bus.hidden=true});
bus.addEventListener('click',function(e){if(e.target===bus)bus.hidden=true});
document.addEventListener('keydown',function(e){if(e.key==='Escape')bus.hidden=true});q.addEventListener('input',pinta);
window.addEventListener('hashchange',function(){var k=rooms.map(function(r){return r.id}).indexOf(location.hash.slice(1));if(k>=0&&!rooms[k].classList.contains('show'))go(k)});
/* ===== app instalable ===== */
if('serviceWorker' in navigator){window.addEventListener('load',function(){navigator.serviceWorker.register('sw.js').catch(function(){})})}
var aviso=null,bi=document.getElementById('instalar');window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();aviso=e;bi.hidden=false});
bi.addEventListener('click',function(){if(aviso){aviso.prompt();aviso=null;bi.hidden=true}});
'''
h = h.replace("btns[0].classList.add('on');\n})();", "btns[0].classList.add('on');" + EXTRA + "\n})();")
# nvClose para cerrar el menú al navegar
h = h.replace("var bg=document.getElementById('burger'),nv=document.getElementById('nav');", "var bg=document.getElementById('burger'),nv=document.getElementById('nav');function nvClose(){if(!nv)return;nv.classList.remove('open');bg.setAttribute('aria-expanded','false')}")

# ---------- estilos nuevos
CSS = '''<style>
#pizarra.show{display:block!important;padding:0!important;min-height:0}
.hero{display:grid;grid-template-columns:1.2fr .8fr;gap:4vw;align-items:center;padding:110px 7vw 50px;max-width:1200px;margin:0 auto}
.etq{color:var(--gold);font:700 12px Poppins,sans-serif;letter-spacing:2px;margin:0 0 10px}
.hero h1{font-size:clamp(34px,5vw,58px);line-height:1.08;margin:0 0 14px}.hero h1 .sub2{color:var(--yel);background:linear-gradient(transparent 62%,rgba(229,131,111,.55) 62%)}
.lead{font-size:clamp(16px,1.6vw,19px);opacity:.92;max-width:560px;margin:0 0 20px}
.btn.big{font-size:17px;padding:14px 24px}.btn.alt2{background:transparent;color:var(--cream);border-color:var(--cream)}
.mini{font-size:14px;opacity:.9}.lnk{background:none;border:0;color:var(--cream);font:600 14px Poppins,sans-serif;text-decoration:underline;cursor:pointer;padding:4px 0}
#areas{margin-top:10px}
.hpiz{position:relative;min-height:300px}
.pizarra-mini{background:#2F4A3C;border:10px solid #C28E5A;border-radius:18px;box-shadow:0 8px 0 #1B261F;padding:20px 22px;transform:rotate(-2deg);font-family:Lora,serif}
.pizarra-mini span{display:block;color:var(--yel);font-weight:700;font-size:22px;margin-bottom:6px}.pizarra-mini b{display:block;font-weight:600;font-size:19px;border-bottom:2px dashed rgba(241,234,214,.35);padding:6px 0}
.piz-hero{position:absolute;right:-10px;bottom:-40px;width:120px;animation:salto 2.6s ease-in-out infinite}
@keyframes salto{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px) rotate(-3deg)}}
.cifras{display:grid;grid-template-columns:repeat(4,1fr);background:#1f2b24;border-top:3px solid var(--ink);border-bottom:3px solid var(--ink)}
.cifras div{padding:22px 7%;border-right:1px solid rgba(241,234,214,.15)}.cifras b{display:block;font:700 clamp(30px,3.4vw,44px) Lora,serif;color:var(--yel);line-height:1}.cifras span{font-size:14px;opacity:.85}
.nov{max-width:1100px;margin:22px auto 0;padding:0 6vw;display:flex;gap:10px;align-items:center;flex-wrap:wrap}.nov>b{color:var(--gold);font-family:Lora,serif;font-size:18px}
#novedades{display:flex;gap:8px;overflow-x:auto;flex:1;padding:4px 0;scrollbar-width:thin}
.nv{flex:none;background:rgba(241,234,214,.08);border:2px solid rgba(241,234,214,.25);color:var(--cream);border-radius:14px;padding:8px 14px;font:500 14px Poppins,sans-serif;text-decoration:none;cursor:pointer;text-align:left;max-width:300px}
.nv em{display:block;font-style:normal;font-weight:700;font-size:11px;letter-spacing:1px;color:var(--yel);text-transform:uppercase}
.bloque{max-width:1100px;margin:0 auto;padding:54px 6vw 10px}.bloque h2{font-size:clamp(28px,3.4vw,40px);margin-bottom:6px}
.lead2{opacity:.85;margin:0 0 18px}
.cursos{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}
.cursos button{font:700 30px Lora,serif;color:var(--ink);background:var(--cream);border:3px solid var(--ink);border-top:8px solid var(--gold);border-radius:18px;padding:18px 0;cursor:pointer;box-shadow:0 4px 0 var(--ink);transition:transform .12s}
.cursos button:hover,.cursos button.on{transform:translateY(-3px);background:var(--yel)}
.panel{margin-top:16px;background:var(--cream);color:var(--ink);border:3px solid var(--ink);border-radius:20px;padding:18px 20px}.panel h3{font-size:22px;margin-bottom:10px}
.pc{display:flex;justify-content:space-between;align-items:center;gap:12px;border-top:2px dashed rgba(27,38,31,.25);padding:12px 0}.pc b{display:block}.pc span{font-size:14px;color:#4b5d51}
.prueba{display:grid;grid-template-columns:1fr 300px;gap:40px;align-items:center}
.ok{list-style:none;padding:0;margin:0 0 20px}.ok li{padding:4px 0 4px 34px;position:relative}.ok li::before{content:"✓";position:absolute;left:0;top:3px;width:24px;height:24px;border-radius:50%;background:var(--gold);color:var(--ink);font-weight:800;text-align:center;line-height:24px;font-size:14px}
.portadaPdf{width:100%;border:3px solid var(--ink);border-radius:12px;background:#fff;transform:rotate(3deg);box-shadow:0 10px 0 rgba(0,0,0,.25)}
.pasos{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.pasos div{background:var(--cream);color:var(--ink);border:3px solid var(--ink);border-radius:20px;padding:18px}
.pasos em{display:inline-flex;width:40px;height:40px;border-radius:12px;background:var(--gold);border:3px solid var(--ink);font:700 20px Lora,serif;font-style:normal;align-items:center;justify-content:center;margin-bottom:8px}.pasos h3{font-size:20px;margin-bottom:4px}.pasos p{margin:0;font-size:15px}
.vers{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}.vers span{border:2px solid var(--ink);background:var(--c);color:var(--ink);border-radius:999px;padding:6px 14px;font-weight:700;font-size:14px}
.redes{padding-bottom:30px}
.pie{border-top:2px solid rgba(241,234,214,.15);margin-top:40px;padding:24px 6vw 90px;font-size:13px;opacity:.8;text-align:center}.pie p{margin:4px 0}
.lupa{width:44px;height:44px;border-radius:12px;border:2px solid var(--cream);background:rgba(36,50,41,.85);color:var(--cream);cursor:pointer;margin-left:auto;display:flex;align-items:center;justify-content:center;padding:0}
header{gap:10px}
#buscador{position:fixed;inset:0;z-index:60;background:rgba(20,28,23,.75);display:flex;justify-content:center;align-items:flex-start;padding:80px 16px}#buscador[hidden]{display:none!important}
.bcaja{width:100%;max-width:620px;background:var(--cream);color:var(--ink);border:3px solid var(--ink);border-radius:20px;padding:14px;max-height:75vh;overflow:auto}
.bfila{display:flex;gap:8px}#q{flex:1;font:500 17px Poppins,sans-serif;padding:12px 14px;border:3px solid var(--ink);border-radius:14px;background:#fff}
#res button{display:block;width:100%;text-align:left;background:#fff8e6;border:2px solid rgba(27,38,31,.2);border-radius:12px;padding:10px 12px;margin-top:8px;font:600 15px Poppins,sans-serif;color:var(--ink);cursor:pointer}#res em{display:block;font-style:normal;font-size:12px;color:#7a6a45;font-weight:700}
.vacio{padding:10px 4px;margin:0}
.vgrid{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:start}.vmini{width:96px;border:2px solid var(--ink);border-radius:6px;background:#fff;box-shadow:3px 3px 0 rgba(27,38,31,.25)}
.selv{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}.selv button{border:2px solid var(--ink);background:#fff;border-radius:999px;padding:5px 12px;font:600 13px Poppins,sans-serif;cursor:pointer;color:var(--ink)}
.selv button.on{background:var(--c);box-shadow:0 2px 0 var(--ink)}.selv button.prep{opacity:.7;border-style:dashed}.selv small{font-size:10px;font-weight:700;text-transform:uppercase;color:#8a5a3c}
.vdesc{font-size:14px;background:#fff;border-left:5px solid var(--gold);padding:8px 10px;border-radius:6px}
.btn.off{background:#ddd5bf;color:#6b6656;cursor:not-allowed;border-style:dashed}
.vl{border:3px solid var(--ink);border-left:12px solid var(--c);border-radius:16px;background:#fff8e6;padding:12px 16px;margin:10px 0}.vl h4{margin:0 0 4px}.vl p{margin:0 0 6px;font-size:15px}
.vl table{width:100%;border-collapse:collapse;font-size:14px}.vl th{text-align:left;background:rgba(27,38,31,.08);padding:5px 8px}.vl td{border-top:1px solid rgba(27,38,31,.15);padding:5px 8px}
.aviso{background:var(--yel);border:3px solid var(--ink);border-radius:14px;padding:12px 14px;font-weight:600;margin:14px 0}
.room.r7{background:var(--cream)}
.viewer .vbody div,.viewer .selv{padding:0!important}.vbody{padding:12px 14px 10px}
@media(max-width:820px){details div{padding:0 6px 10px}details details{margin:6px 0;border-width:2px;border-radius:12px}summary{padding:9px 10px}.vgrid{display:block}.vgrid::after{content:"";display:block;clear:both}.vmini{float:right;width:72px;margin:2px 0 6px 10px}details details{border-left:0;border-right:0;border-radius:0;margin:6px -6px}details details div{padding:0 2px 10px}.vbody h3{font-size:18px}}
@media(max-width:820px){.hero{grid-template-columns:1fr;padding:92px 6vw 34px;gap:26px}.hpiz{min-height:0;margin:0 10px 30px}.piz-hero{width:88px;bottom:-34px}
.cifras{grid-template-columns:1fr 1fr}.cifras div{padding:16px 6vw;border-bottom:1px solid rgba(241,234,214,.15)}
.cursos{grid-template-columns:repeat(3,1fr)}.prueba{grid-template-columns:1fr}.portadaPdf{max-width:240px;margin:0 auto;display:block}.pasos{grid-template-columns:1fr}
.pc{flex-direction:column;align-items:flex-start}.btn.big{width:100%;text-align:center;margin:0 0 10px}.nov{flex-direction:column;align-items:flex-start}#novedades{width:100%}}
</style>'''
h = h.replace('</head>', CSS + '</head>')
open(dst, 'w', encoding='utf-8').write(h)
print('ok', len(h))
