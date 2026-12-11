// Graba, como rec_node.js (fluido, SLOW veces más despacio), dos trozos de intensofragancias.com en el móvil:
//  1) las reseñas de la portada (.rv-sec) moviéndose: marcas rev → revend
//  2) el pop-up del perfume de bienvenida: aparece, se toca «Elegir» en el primero y sale el paso 2: marcas pop → pick → end
// Uso: NODE_PATH=$(npm root -g) node rec_pop.js <carpeta>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [OUT] = process.argv.slice(2); const SLOW = +(process.env.SLOW || 2.5); const w = ms => ms * SLOW;
(async () => {
  fs.mkdirSync(path.join(OUT, 'frames'), { recursive: true });
  const b = await chromium.launch({ args: ['--force-device-scale-factor=2.5'] });
  const ctx = await b.newContext({ viewport: { width: 432, height: 768 }, deviceScaleFactor: 2.5, isMobile: true, hasTouch: true, locale: 'es-ES' });
  await ctx.addInitScript(() => { try { sessionStorage.setItem('i404w-s', '1'); } catch (e) {} });
  await ctx.addInitScript(() => {
    const css = '.tap404{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(40,40,40,.22);' +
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
  await p.waitForTimeout(800);
  // reseñas: la sección centrada en pantalla, sin scroll suave
  await p.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; const s = document.querySelector('.rv-sec');
    if (s) { const r = s.getBoundingClientRect(); scrollTo(0, scrollY + r.top + r.height / 2 - innerHeight / 2); } });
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
  mark('rev'); await p.waitForTimeout(w(3500)); mark('revend');
  // pop-up de bienvenida
  await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(w(300));
  mark('pop'); await p.evaluate(() => window.i404wOpen && window.i404wOpen()); await p.waitForTimeout(w(2200));
  const pick = p.locator('[data-wg-pick]').first();
  mark('pick'); if (await pick.count()) await pick.tap(); await p.waitForTimeout(w(1800));
  mark('end'); await cdp.send('Page.stopScreencast'); await p.waitForTimeout(300);
  fs.writeFileSync(path.join(OUT, 'frames.txt'), list.join('\n'));
  fs.writeFileSync(path.join(OUT, 'marks.json'), JSON.stringify({ slow: SLOW, marks }));
  await b.close();
  console.log(JSON.stringify({ frames: k, marks: marks.map(m => [m[0], +(m[1] - marks[0][1]).toFixed(2)]) }));
})();
