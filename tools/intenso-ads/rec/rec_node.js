// Graba la búsqueda en intensofragancias.com como vídeo fluido (anuncios de Intenso, v3 del 6/12/2026).
// Node + Playwright (Chromium). Móvil 432×768 a 2,5x → fotogramas de 1080×1920 con el screencast de Chrome,
// cada uno con su hora (frames/NNNNN.jpg + frames.txt con «archivo hora»). En cada toque sale un círculo suave.
// Pasos: portada → toca el buscador → escribe → toca la sugerencia → ficha → toca «100 ml» → baja un poco.
// Para que salga fluido a 1080×1920 (el screencast solo da ~13 fotogramas por segundo a ese tamaño) todo se graba
// SLOW veces más despacio (las animaciones de la página también, con Animation.setPlaybackRate) y el montaje lo acelera.
// Uso: NODE_PATH=$(npm root -g) node rec_node.js "<búsqueda>" "<texto de la sugerencia>" <carpeta>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [Q, S, OUT] = process.argv.slice(2); const SLOW = +(process.env.SLOW || 2.5); const w = ms => ms * SLOW;
(async () => {
  fs.mkdirSync(path.join(OUT, 'frames'), { recursive: true });
  const b = await chromium.launch({ args: ['--force-device-scale-factor=2.5'] });
  const ctx = await b.newContext({ viewport: { width: 432, height: 768 }, deviceScaleFactor: 2.5, isMobile: true, hasTouch: true, locale: 'es-ES' });
  await ctx.addInitScript(() => { try { sessionStorage.setItem('i404w-s', '1'); } catch (e) {} });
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
  await p.waitForTimeout(2500);
  const no = p.locator('[data-ck-no]:visible').first();
  if (await no.count()) await no.tap();
  await p.waitForTimeout(1500);
  const cdp = await ctx.newCDPSession(p); let k = 0; const list = []; const marks = [];
  const mark = s => marks.push([s, Date.now() / 1000]);
  cdp.on('Page.screencastFrame', f => {
    const name = String(k++).padStart(5, '0') + '.jpg';
    fs.writeFileSync(path.join(OUT, 'frames', name), Buffer.from(f.data, 'base64'));
    list.push(name + ' ' + f.metadata.timestamp);
    cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {});
  });
  await cdp.send('Animation.enable'); await cdp.send('Animation.setPlaybackRate', { playbackRate: 1 / SLOW });
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 85, maxWidth: 1080, maxHeight: 1920, everyNthFrame: 1 });
  mark('home'); await p.waitForTimeout(w(2600));
  const inp = p.locator('input[name=q][placeholder^="Escribe"]');
  mark('tap'); await inp.tap(); await p.waitForTimeout(w(450));
  mark('type'); await inp.pressSequentially(Q, { delay: w(170) }); mark('typed');
  await p.waitForTimeout(w(1000));
  mark('pick'); await Promise.all([p.waitForURL(/products/), p.locator('.eqs-abs .eqs-i').filter({ hasText: S }).first().tap()]);
  await p.waitForLoadState('load'); await cdp.send('Animation.setPlaybackRate', { playbackRate: 1 / SLOW }); mark('product'); await p.waitForTimeout(w(1700));
  mark('size'); const bb = await p.locator('.szs button').filter({ hasText: '100 ml' }).first().boundingBox();
  await p.touchscreen.tap(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.waitForTimeout(w(1100));
  mark('scroll'); await p.evaluate(d => new Promise(r => { document.documentElement.style.scrollBehavior = 'auto'; const y0 = scrollY, t0 = performance.now(), dy = document.querySelector('.szs').getBoundingClientRect().top - 430;
    const f = t => { const k = Math.min((t - t0) / d, 1), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, y0 + dy * e); k < 1 ? requestAnimationFrame(f) : r(); };
    requestAnimationFrame(f); }), w(900)); await p.waitForTimeout(w(600));
  mark('end'); await cdp.send('Page.stopScreencast'); await p.waitForTimeout(300);
  fs.writeFileSync(path.join(OUT, 'frames.txt'), list.join('\n'));
  fs.writeFileSync(path.join(OUT, 'marks.json'), JSON.stringify({ slow: SLOW, marks }));
  await b.close();
  console.log(JSON.stringify({ frames: k, marks: marks.map(m => [m[0], +(m[1] - marks[0][1]).toFixed(2)]) }));
})();
