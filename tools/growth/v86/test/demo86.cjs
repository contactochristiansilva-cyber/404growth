// Capturas de Growth con datos de ejemplo: 3 categorías con vídeo (una completa, una a medias, una sin empezar).
// Uso: GROWTH_HTML=../growth.html SERVE=1 node srv86.mjs &  y  OUT=<carpeta> node demo86.cjs
const { chromium } = require('playwright'); const fs = require('fs');
const O = 'http://localhost:8786', OUT = process.env.OUT || '.';
(async () => {
  const br = await chromium.launch(); const ck = (t) => [{ name: 's404dev', value: t, domain: 'localhost', path: '/' }];
  const adm = await br.newContext(); await adm.addCookies(ck('tokadmin_aaaaaaaaaaaaaaaaaaaaaaaaaaaa')); const ap = await adm.newPage(); await ap.goto(O + '/growth');
  const file = fs.readFileSync('muestra.webm').toString('base64');
  await ap.evaluate(async (b64) => {
    const H = { 'x-404': '1', 'content-type': 'application/json' }, j = (m, p, b) => fetch('/admin/api/' + p, { method: m, headers: H, body: b ? JSON.stringify(b) : undefined }).then((r) => r.json());
    const bin = Uint8Array.from(atob(b64), (c) => c.charCodeAt(0)), d = await j('GET', 'growth');
    await j('POST', 'growth/acc/c_kissof01', { until: '' });
    const pick = [['primeros-pasos', 5], ['branding', 3], ['trafico-organico', 4], ['paid-media', 2]];
    for (const [c, n] of pick) for (const l of d.les.filter((x) => x.cat === c).sort((a, b) => a.n - b.n).slice(0, n)) {
      if (l.has) continue;
      await j('POST', 'growth/les/' + l.id, { task: 'Haz la tarea de este vídeo en tu tienda.', descr: 'Lo que vas a aprender en este vídeo, explicado paso a paso.' });
      const r = await j('POST', 'growth/les/' + l.id + '/v', { a: 'start', size: bin.length, type: 'video/webm' });
      const pr = await fetch('/admin/api/growth/les/' + l.id + '/vp?n=1', { method: 'PUT', headers: { 'x-404': '1' }, body: bin }).then((x) => x.json());
      await j('POST', 'growth/les/' + l.id + '/v', { a: 'done', parts: [{ n: 1, etag: pr.etag }], dur: 420 + l.n * 37, w: 1280, h: 720 });
    }
  }, file);
  const cx = await br.newContext({ viewport: { width: 1440, height: 900 } }); await cx.addCookies(ck('tokclient_cccccccccccccccccccccccccccc')); const p = await cx.newPage();
  await p.goto(O + '/growth'); await p.waitForSelector('.hero');
  await p.evaluate(async () => {
    const d = await fetch('/growth/api/me').then((r) => r.json()), P = (b) => fetch('/growth/api/p', { method: 'POST', headers: { 'x-404': '1', 'content-type': 'application/json' }, body: JSON.stringify(b) });
    const of = (c) => d.les.filter((x) => x.cat === c && x.has).sort((a, b) => a.n - b.n);
    for (const l of of('primeros-pasos')) { await P({ id: l.id, pos: 0, pct: 100 }); await P({ id: l.id, done: true }); }
    const b = of('branding'); await P({ id: b[0].id, pos: 0, pct: 100 }); await P({ id: b[0].id, done: true }); await P({ id: b[1].id, pos: 140, pct: 40 });
  });
  for (const vp of [{ w: 1440, h: 900, n: 'd' }, { w: 390, h: 844, n: 'm' }]) {
    await p.setViewportSize({ width: vp.w, height: vp.h }); await p.goto(O + '/growth#'); await p.reload(); await p.waitForSelector('.cat'); await p.waitForTimeout(2600);
    await p.screenshot({ path: OUT + '/demo-inicio-' + vp.n + '.png', fullPage: vp.n === 'd' });
    if (vp.n === 'm') { await p.evaluate(() => scrollTo(0, document.querySelector('.grid').offsetTop - 80)); await p.waitForTimeout(500); await p.screenshot({ path: OUT + '/demo-tarjetas-m.png' }); }
    await p.goto(O + '/growth#c/branding'); await p.waitForSelector('.chead'); await p.waitForTimeout(1400); await p.screenshot({ path: OUT + '/demo-categoria-' + vp.n + '.png' });
    const ok = await p.evaluate(() => { const w = document.querySelector('.wm'); return [w.scrollWidth, w.clientWidth, getComputedStyle(w).clipPath, document.documentElement.scrollWidth <= innerWidth]; });
    console.log(vp.n, JSON.stringify(ok));
  }
  const lg = await br.newContext({ viewport: { width: 390, height: 844 } }); const lp = await lg.newPage(); await lp.goto(O + '/growth'); await lp.waitForSelector('#lf'); await lp.waitForTimeout(2200); await lp.screenshot({ path: OUT + '/demo-entrar-m.png' });
  await br.close();
})().catch((e) => { console.log('ERROR', e); process.exit(1); });
