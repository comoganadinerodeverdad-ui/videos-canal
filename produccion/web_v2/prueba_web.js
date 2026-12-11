// Prueba la web v2: capturas en móvil y ordenador + comprobaciones de funciones.
const { chromium, devices } = require('playwright'); const path = require('path');
(async () => {
  const dir = process.argv[2], out = process.argv[3]; const base = 'http://localhost:8765/';
  const b = await chromium.launch(); const errores = [];
  for (const [nm, ctxOpt] of [['movil', { ...devices['Pixel 7'] }], ['ordenador', { viewport: { width: 1366, height: 860 } }]]) {
    const ctx = await b.newContext(ctxOpt); const p = await ctx.newPage();
    p.on('pageerror', e => errores.push(nm + ': ' + e.message)); p.on('console', m => { if (m.type() === 'error') errores.push(nm + ' consola: ' + m.text()) });
    await p.goto(base, { waitUntil: 'networkidle' }).catch(() => {}); await p.waitForTimeout(800);
    await p.screenshot({ path: `${out}/${nm}_01_portada.png` });
    await p.screenshot({ path: `${out}/${nm}_02_portada_entera.png`, fullPage: true });
    await p.click('.cursos [data-c="6"]'); await p.waitForTimeout(300);
    await p.locator('#cursos').screenshot({ path: `${out}/${nm}_03_curso_6.png` });
    await p.click('#panelCurso [data-set="L"]'); await p.waitForTimeout(900);
    await p.screenshot({ path: `${out}/${nm}_04_visor_lengua.png` });
    await p.click('.viewer[data-set="L"] .selv [data-v="lectura"]'); await p.waitForTimeout(300);
    await p.locator('.viewer[data-set="L"]').screenshot({ path: `${out}/${nm}_05_version_lectura.png` });
    await p.click('#abrirBuscar'); await p.fill('#q', 'agua'); await p.waitForTimeout(300);
    await p.screenshot({ path: `${out}/${nm}_06_buscador.png` });
    const nres = await p.locator('#res button').count();
    await p.locator('#res button').first().click(); await p.waitForTimeout(900);
    const sala = await p.evaluate(() => location.hash);
    await p.goto(base + '#adaptadas', { waitUntil: 'networkidle' }); await p.waitForTimeout(400);
    await p.screenshot({ path: `${out}/${nm}_07_fichas_adaptadas.png`, fullPage: nm === 'movil' ? false : true });
    if (nm === 'movil') {
      const sw = await p.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); return !!r });
      const man = await (await p.request.get(base + 'manifest.webmanifest')).json();
      const pdfs = await p.evaluate(() => { const s = []; Object.keys(SETS_TEST || {}).forEach(() => { }); return [...document.querySelectorAll('a[download]')].map(a => a.getAttribute('href')) }).catch(() => []);
      const cifras = await p.evaluate(() => [...document.querySelectorAll('#cifras b')].map(b => b.textContent));
      console.log(JSON.stringify({ resultados_agua: nres, sala_tras_buscar: sala, service_worker: sw, manifest: man.name, cifras }));
    }
    await ctx.close();
  }
  console.log('ERRORES:', errores.length ? errores : 'ninguno'); await b.close();
})();
