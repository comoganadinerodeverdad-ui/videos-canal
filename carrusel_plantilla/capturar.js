// Captura cada diapositiva .s de slides.html como JPG 1080×1350. Uso: node capturar.js <carpeta> [--solo 1,3]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const dir = path.resolve(process.argv[2]); const out = path.join(dir, 'carrusel'); fs.mkdirSync(out, { recursive: true });
  const solo = process.argv.includes('--solo') ? process.argv[process.argv.indexOf('--solo') + 1].split(',').map(Number) : null;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 540, height: 700 }, deviceScaleFactor: 2 });
  p.on('console', m => console.log(m.text()));
  await p.goto('file://' + path.join(dir, 'slides.html')); await p.evaluate(() => document.fonts.ready);
  await p.waitForFunction(() => window.ajustado === true, null, { timeout: 10000 }).catch(() => console.log('AVISO: no se ajustó la portada'));
  await p.waitForFunction(() => [...document.images].every(i => i.complete && i.naturalWidth > 0), null, { timeout: 20000 })
    .catch(async () => { console.log('FALTAN IMÁGENES:', await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src))); });
  const n = await p.locator('.s').count();
  for (let i = 1; i <= n; i++) {
    if (solo && !solo.includes(i)) continue;
    await p.locator('#s' + i).screenshot({ path: path.join(out, String(i).padStart(2, '0') + '.jpg'), type: 'jpeg', quality: 93 });
  }
  console.log('capturadas', solo ? solo.length : n); await b.close();
  // Portada en miniatura (200 px y recorte 3:4 de la cuadrícula) para enseñársela a Nico al entregar
  if (!solo || solo.includes(1)) {
    const mini = path.resolve(__dirname, '..', 'produccion', 'herramientas', 'miniatura.py');
    try { console.log(require('child_process').execFileSync('python3', [mini, path.join(out, '01.jpg'), path.join(dir, 'portada_miniatura.png')]).toString().trim()); }
    catch (err) { console.log('AVISO: no se pudo hacer la miniatura', err.message); }
  }
})();
