// Captura reel.html fotograma a fotograma con Playwright.
//
//   node capturar.js                       -> todos los fotogramas en frames/ (30 fps)
//   node capturar.js --solo 0,2.5,10       -> solo esos instantes, en previas/ (para revisar)
//   node capturar.js --workers 4 --fps 30
//
// La página expone window.renderAt(t): cada fotograma es una función pura del tiempo,
// así que el resultado es idéntico en cada ejecución y no depende de la velocidad del equipo.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const opt = (name, def) => { const i = args.indexOf('--' + name); return i >= 0 ? args[i + 1] : def; };
const FPS = Number(opt('fps', 30));
const WORKERS = Number(opt('workers', 4));
const SOLO = opt('solo', null);
const OUT = path.resolve(__dirname, opt('out', SOLO ? 'previas' : 'frames'));
const URL = 'file://' + path.resolve(__dirname, 'reel.html') + (opt('query', '') ? '?' + opt('query', '') : '');

async function openPage(browser) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => { console.error('Error en la página:', e.message); process.exitCode = 1; });
  await page.goto(URL);
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => window.listo);
  const ok = await page.evaluate(() => ['Lora', 'Poppins'].every(f => document.fonts.check(`700 40px ${f}`)));
  if (!ok) throw new Error('No se han cargado las tipografías Lora/Poppins (carpeta fonts/).');
  return page;
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--allow-file-access-from-files'] });
  const first = await openPage(browser);
  const total = await first.evaluate(() => window.DURACION_TOTAL);
  const tabla = await first.evaluate(() => window.TABLA_TIEMPOS);

  let jobs;
  if (SOLO) {
    jobs = SOLO.split(',').map(Number).map((t, i) => ({ t, file: path.join(OUT, `t_${t.toFixed(2).padStart(6, '0')}.jpg`) }));
  } else {
    for (const f of fs.readdirSync(OUT)) if (f.endsWith('.jpg')) fs.unlinkSync(path.join(OUT, f));
    const n = Math.round(total * FPS);
    jobs = Array.from({ length: n }, (_, i) => ({ t: i / FPS, file: path.join(OUT, `f_${String(i).padStart(5, '0')}.jpg`) }));
    fs.writeFileSync(path.join(__dirname, 'duracion.txt'), total.toFixed(3));
    fs.writeFileSync(path.join(__dirname, 'tiempos_calculados.json'), JSON.stringify(tabla, null, 2));
    fs.writeFileSync(path.join(__dirname, 'eventos.json'), JSON.stringify(await first.evaluate(() => window.EVENTOS), null, 1));
    console.log(`Duración total: ${total.toFixed(2)} s · ${n} fotogramas a ${FPS} fps`);
  }

  const pages = [first];
  for (let i = 1; i < Math.min(WORKERS, jobs.length); i++) pages.push(await openPage(browser));
  let next = 0, done = 0;
  const t0 = Date.now();
  await Promise.all(pages.map(async page => {
    while (next < jobs.length) {
      const job = jobs[next++];
      await page.evaluate(async t => { window.renderAt(t); if (window.esperaFrame) await window.esperaFrame(); }, job.t);
      await page.screenshot({ path: job.file, type: 'jpeg', quality: 94 });
      if (++done % 150 === 0) console.log(`  ${done}/${jobs.length} fotogramas (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
    }
  }));
  await browser.close();
  console.log(`Listo: ${done} imágenes en ${path.relative(process.cwd(), OUT) || '.'}`);
})().catch(e => { console.error(e); process.exit(1); });
