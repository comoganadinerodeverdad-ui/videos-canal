// Piezas sacadas de las referencias de estilo de Nico (13-dic, produccion/referencias/2026-12-13/), hechas a nuestra manera:
//  - tituloMix: título en una línea con dos letras: Poppins gruesa + la palabra clave en Lora cursiva (entre *asteriscos*).
//  - barraProgreso: rayas finas arriba (debajo del 8,5 % de zona segura) que se llenan escena a escena: invita a aguantar.
//  - tarjeta / setTarjeta: tarjeta crema que flota (sombra suave, vaivén) con una lista que se va marcando ✓ en el instante justo.
//  - gesto: el avatar cambia de pose en cada idea, con un pequeño rebote al cambiar.
// Todo es función pura del tiempo t (igual que renderAt). Incluir con <script src="referencias.js"></script>.
(function () {
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const back = x => { x = cl(x); const c = 2.2; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
  const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));

  const CSS = `
  .tmix{position:absolute;left:60px;right:60px;text-align:center;font-family:Poppins;font-weight:800;color:#F1EAD6;line-height:1.05;
        letter-spacing:-1px;text-shadow:0 5px 0 rgba(0,0,0,.22);transform-origin:50% 60%}
  .tmix i{font-family:Lora;font-style:italic;font-weight:700;color:var(--clave,#E5836F);letter-spacing:0;margin:0 .06em}
  .barra{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:10px;z-index:90}
  .barra span{display:block;height:8px;border-radius:5px;background:rgba(241,234,214,.28);overflow:hidden;position:relative}
  .barra span b{position:absolute;left:0;top:0;bottom:0;background:#E5836F;border-radius:5px}
  .tarjeta{position:absolute;background:#FBF7EC;border-radius:28px;box-shadow:0 22px 40px rgba(0,0,0,.35),0 4px 0 rgba(0,0,0,.12);
        padding:30px 36px;font-family:Poppins;color:#1B261F;transform-origin:50% 50%}
  .tarjeta h4{margin:0 0 16px;font-family:Lora;font-size:40px;font-weight:700;display:flex;align-items:center;gap:14px}
  .tarjeta h4 em{display:inline-block;width:46px;height:46px;border-radius:12px;background:#E5836F;flex:none}
  .tarjeta .it{display:flex;align-items:center;gap:18px;font-size:36px;font-weight:600;margin:14px 0;color:#9AA39C}
  .tarjeta .it.si{color:#1B261F}
  .tarjeta .ck{flex:none;width:46px;height:46px;border-radius:50%;border:4px solid #C9C2AE;display:flex;align-items:center;justify-content:center;
        font-size:30px;color:#fff;font-weight:800}
  .tarjeta .it.si .ck{background:#3E9A6E;border-color:#3E9A6E}`;
  const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);

  // "La nota no *enseña*" → Poppins + <i>enseña</i> en Lora cursiva
  window.tituloMix = (id, texto, top, tam = 96, clave = '#E5836F') => {
    const h = esc(texto).replace(/\*([^*]+)\*/g, '<i>$1</i>');
    return `<div class="tmix" id="${id}" style="top:${top}px;font-size:${tam}px;--clave:${clave}">${h}</div>`;
  };
  // entrada del título: sube y rebota; la palabra clave llega un poco después con un «pop»
  window.setTitulo = (id, t, t0, t1 = 1e9) => {
    const e = document.getElementById(id); if (!e) return;
    const f = back((t - t0) / .35), sal = cl((t - t1) / .2);
    e.style.opacity = f > 0 && sal < 1 ? 1 - sal : 0;
    e.style.transform = `translateY(${(1 - f) * 40 - sal * 30}px) scale(${.85 + .15 * f}) rotate(${Math.sin(t * 1.6) * .6}deg)`;
    const k = e.querySelector('i'); if (k) { const g = back((t - t0 - .25) / .3); k.style.display = 'inline-block'; k.style.transform = `scale(${g})`; }
  };

  // barra de progreso: n rayas; la de la escena actual se llena según avanza
  window.barraProgreso = (id, top, n, ancho = 900) => {
    const w = (ancho - 10 * (n - 1)) / n;
    return `<div class="barra" id="${id}" style="top:${top}px">${Array.from({ length: n }, () => `<span style="width:${w}px"><b></b></span>`).join('')}</div>`;
  };
  window.setBarra = (id, t, cortes) => { // cortes = instantes en que empieza cada escena + el final
    const bs = document.getElementById(id).querySelectorAll('b');
    bs.forEach((b, i) => { b.style.width = (100 * cl((t - cortes[i]) / (cortes[i + 1] - cortes[i]))) + '%'; });
  };

  // tarjeta flotante con lista que se marca
  window.tarjeta = (id, titulo, items, estilo) =>
    `<div class="tarjeta" id="${id}" style="${estilo}"><h4><em></em>${esc(titulo)}</h4>${items.map(x => `<div class="it"><span class="ck">✓</span>${esc(x)}</div>`).join('')}</div>`;
  window.setTarjeta = (id, t, t0, ticks = [], t1 = 1e9) => {
    const e = document.getElementById(id); if (!e) return;
    const f = back((t - t0) / .4), sal = cl((t - t1) / .25);
    e.style.opacity = f > 0 && sal < 1 ? 1 : 0;
    e.style.transform = `translateY(${(1 - f) * 120 + 10 * Math.sin(t * 2.1) - sal * 80}px) rotate(${-1.5 + 1.2 * Math.sin(t * 1.3)}deg) scale(${(.8 + .2 * f) * (1 - .2 * sal)})`;
    e.querySelectorAll('.it').forEach((it, i) => {
      const si = ticks[i] != null && t >= ticks[i]; it.classList.toggle('si', si);
      const g = si ? back((t - ticks[i]) / .25) : 1; it.querySelector('.ck').style.transform = `scale(${si ? g : 1})`;
    });
  };

  // el avatar cambia de gesto en cada idea: lista [[t, 'pose'], ...]; devuelve la pose y el rebote del cambio
  window.gesto = (t, lista) => {
    let k = 0; for (let i = 0; i < lista.length; i++) if (t >= lista[i][0]) k = i;
    const e = t - lista[k][0], rebote = e < .3 ? Math.sin(e / .3 * Math.PI) * .05 : 0;
    return { pose: lista[k][1], rebote };
  };
})();
