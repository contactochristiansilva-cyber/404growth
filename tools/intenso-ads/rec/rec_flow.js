// Graba la búsqueda en intensofragancias.com como vídeo fluido (anuncios de Intenso, v3 del 6/12/2026).
// Se ejecuta en el Playwright del Mac (browser_run_code_unsafe). Captura con el screencast de Chrome
// (1080×1920, cada fotograma con su hora) y lo baja como un .json a ~/Downloads/_to_delete/rec3-<n>.json.
// Pasos: portada → toca el buscador → escribe → toca la sugerencia → ficha → toca «100 ml» → baja un poco.
// En cada toque sale un círculo suave (como el dedo en el móvil). Cambiar Q/N/S abajo para cada búsqueda.
async (page) => {
  const Q = '__Q__', N = '__N__', S = '__S__';
  const OUT = '/Users/antoniosilvacamacho/Downloads/_to_delete/rec3-' + N + '.json';
  const b = page.context().browser();
  const ctx = await b.newContext({ viewport: { width: 432, height: 768 }, deviceScaleFactor: 2.5, isMobile: true, hasTouch: true, locale: 'es-ES', acceptDownloads: true });
  await ctx.addInitScript(() => {
    const css = '.pop,[data-pop],.ovl,[data-ovl]{display:none!important}' +
      '.tap404{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(40,40,40,.22);' +
      'pointer-events:none;z-index:2147483647;transform:scale(.4);opacity:1;transition:transform .45s cubic-bezier(.2,.7,.3,1),opacity .55s ease}';
    const add = () => { const s = document.createElement('style'); s.textContent = css; document.head.appendChild(s); };
    if (document.head) add(); else document.addEventListener('DOMContentLoaded', add);
    addEventListener('pointerdown', e => {
      const d = document.createElement('div'); d.className = 'tap404'; d.style.left = e.clientX + 'px'; d.style.top = e.clientY + 'px';
      document.body.appendChild(d); requestAnimationFrame(() => requestAnimationFrame(() => { d.style.transform = 'scale(1.15)'; d.style.opacity = '0'; }));
      setTimeout(() => d.remove(), 700);
    }, true);
  });
  const p = await ctx.newPage();
  await p.goto('https://intensofragancias.com/', { waitUntil: 'load' });
  await p.waitForTimeout(1500);
  const no = p.locator('[data-ck-no]:visible').first();
  if (await no.count()) await no.tap();
  await p.waitForTimeout(1200);
  const cdp = await ctx.newCDPSession(p); const frames = []; const marks = [];
  const mark = s => marks.push([s, Date.now() / 1000]);
  cdp.on('Page.screencastFrame', f => { frames.push([f.metadata.timestamp, f.data]); cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {}); });
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 90, maxWidth: 1080, maxHeight: 1920, everyNthFrame: 1 });
  mark('home'); await p.waitForTimeout(2600);
  const inp = p.locator('input[name=q][placeholder^="Escribe"]');
  mark('tap'); await inp.tap(); await p.waitForTimeout(450);
  mark('type'); await inp.pressSequentially(Q, { delay: 170 }); mark('typed');
  await p.waitForTimeout(1000);
  mark('pick'); await p.locator('.eqs-abs .eqs-i').filter({ hasText: S }).first().tap();
  await p.waitForLoadState('load'); mark('product'); await p.waitForTimeout(1700);
  mark('size'); await p.getByText('100 ml', { exact: true }).first().tap(); await p.waitForTimeout(1100);
  mark('scroll'); await p.evaluate(() => window.scrollBy({ top: 230, behavior: 'smooth' })); await p.waitForTimeout(1500);
  mark('end'); await cdp.send('Page.stopScreencast');
  const body = JSON.stringify({ q: Q, marks, frames });
  await ctx.route('https://dl.invalid/x.json', r => r.fulfill({ body, headers: { 'content-type': 'application/octet-stream', 'content-disposition': 'attachment; filename=x.json' } }));
  const p2 = await ctx.newPage();
  const [dl] = await Promise.all([p2.waitForEvent('download'), p2.goto('https://dl.invalid/x.json').catch(() => {})]);
  await dl.saveAs(OUT); await ctx.close();
  return { n: frames.length, secs: marks[marks.length - 1][1] - marks[0][1], mb: Math.round(body.length / 1e6), marks: marks.map(m => [m[0], +(m[1] - marks[0][1]).toFixed(2)]) };
}
