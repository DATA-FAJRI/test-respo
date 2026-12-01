// Aperçu : node preview.cjs <dossier> t1 t2 ...  → PNG des instants donnés
const { chromium } = require('playwright');
const path = require('node:path');
(async () => {
  const [out, ...times] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.resolve(__dirname, 'scene.html'));
  await p.evaluate(() => document.fonts.ready);
  for (const t of times) {
    await p.evaluate(t => window.render(t), Number(t));
    await p.screenshot({ path: `${out}/t${String(t).padStart(5, '0')}.png` });
  }
  console.log(errs.length ? errs : 'ok');
  await b.close();
})();
