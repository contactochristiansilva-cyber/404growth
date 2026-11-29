// v86 · Growth en el navegador: entrar, inicio, categoría, subir un vídeo desde el admin, verlo y que cuente como visto.
// Uso: SERVE=1 node srv86.mjs &  y  node ui86.cjs  (necesita muestra.webm)
const { chromium } = require('playwright');
const O = 'http://localhost:8786', OUT = process.env.OUT || '.';
let ok = 0, bad = 0; const eq = (a, b, m) => { if (JSON.stringify(a) === JSON.stringify(b)) ok++; else { bad++; console.log('FALLA', m, JSON.stringify(a), JSON.stringify(b)); } };
(async () => {
  const br = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const ck = (t) => [{ name: 's404dev', value: t, domain: 'localhost', path: '/' }];
  // el admin le da acceso a Kiss of Life
  const adm = await br.newContext({ viewport: { width: 1440, height: 900 } }); await adm.addCookies(ck('tokadmin_aaaaaaaaaaaaaaaaaaaaaaaaaaaa'));
  const ap = await adm.newPage(); const errs = []; ap.on('pageerror', (e) => errs.push(String(e)));
  await ap.goto(O + '/admin#growth'); await ap.waitForSelector('#gw .gw-cat', { timeout: 15000 });
  eq(await ap.locator('#gw .gw-cat').count(), 15, 'admin: 15 categorías');
  await ap.screenshot({ path: OUT + '/a-admin-videos.png' });
  await ap.click('#gw [data-gw=tab][data-gwv=m]'); await ap.waitForSelector('#gw .gw-m');
  eq(await ap.locator('#gw .gw-m').count(), 3, 'admin: 3 clientes');
  await ap.locator('#gw .gw-m', { hasText: 'Kiss of Life' }).locator('[data-gw=acc]', { hasText: '90 días' }).click();
  await ap.waitForSelector('#gw .gw-m:has-text("Kiss of Life") .chip.ok'); eq(true, true, 'admin: acceso dado');
  await ap.screenshot({ path: OUT + '/a-admin-acceso.png' });
  // subir un vídeo al segundo de Branding
  await ap.click('#gw [data-gw=tab][data-gwv=v]'); await ap.waitForSelector('#gw .gw-cat');
  await ap.locator('#gw .gw-cat').nth(1).locator('[data-gw=ed]').nth(1).click(); await ap.waitForSelector('#gw-t');
  await ap.fill('#gw-k', 'Haz 10 fotos de tu producto estrella con luz de ventana.');
  await ap.fill('#gw-d', 'Cómo hacer fotos de producto que vendan, solo con el móvil.\nSin estudio ni focos.');
  await ap.fill('#gw-l', 'Plantilla de fotos | https://docs.google.com/plantilla\nhttps://404growth.com/blog');
  await ap.click('#gw [data-gw=save]'); await ap.waitForTimeout(500);
  await ap.setInputFiles('#gw-f', 'muestra.webm');
  await ap.waitForSelector('#gw video', { timeout: 30000 }); await ap.waitForTimeout(400);
  eq(await ap.locator('#gw .gw-note', { hasText: '0:06' }).count() > 0, true, 'admin: duración leída del vídeo');
  await ap.screenshot({ path: OUT + '/a-admin-editor.png' });
  const st = await ap.evaluate(() => fetch('/admin/api/growth', { headers: { 'x-404': '1' } }).then((r) => r.json()));
  const L = st.les.find((l) => l.has); eq([!!L, L && L.poster > 0, L && L.vw, L && L.links.length], [true, true, 1280, 2], 'admin: vídeo, portada sacada sola, medidas y enlaces');
  eq(errs, [], 'admin sin errores');
  // el cliente entra con su contraseña (móvil)
  for (const vp of [{ w: 390, h: 844, n: 'm' }, { w: 1440, h: 900, n: 'd' }]) {
    const cx = await br.newContext({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: 1 }); const p = await cx.newPage(); const pe = []; p.on('pageerror', (e) => pe.push(String(e)));
    await p.goto(O + '/growth'); await p.waitForSelector('#lf');
    if (vp.n === 'm') await p.waitForTimeout(450); await p.screenshot({ path: OUT + '/c-login-' + vp.n + '.png' });
    await p.fill('#le', 'ana@ejemplo.com'); await p.fill('#lp', 'clave-de-prueba-123'); await p.click('#lb');
    await p.waitForSelector('.hero'); eq(/^(Buenos días|Buenas tardes|Buenas noches), ¡Ana!/.test(await p.textContent('.hero h1')), true, vp.n + ': saluda según la hora con ¡Ana!');
    eq(await p.locator('.cat .rw').count(), 15, vp.n + ': un anillo por categoría'); eq(await p.locator('.cat .seg i').count(), 79, vp.n + ': un tramo por vídeo');
    eq(await p.evaluate(() => getComputedStyle(document.querySelector('.top')).borderBottomWidth), '0px', vp.n + ': cabecera sin línea');
    eq(await p.locator('.cat').count(), 15, vp.n + ': 15 categorías'); eq(await p.locator('.cont').count(), vp.n === 'm' ? 1 : 0, vp.n + ': siguiente vídeo (en el ordenador ya está visto)');
    eq(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true, vp.n + ': sin scroll lateral en el inicio');
    await p.waitForTimeout(450); await p.screenshot({ path: OUT + '/c-inicio-' + vp.n + '.png', fullPage: vp.n === 'd' });
    await p.locator('.cat').nth(1).click(); await p.waitForSelector('.chead'); eq(await p.locator('.list li').count(), 5, vp.n + ': 5 vídeos en Branding');
    eq(await p.locator('a.row').count(), 1, vp.n + ': solo uno con vídeo');
    eq(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true, vp.n + ': sin scroll lateral en la categoría');
    await p.waitForTimeout(450); await p.screenshot({ path: OUT + '/c-categoria-' + vp.n + '.png' });
    await p.locator('a.row').first().click(); await p.waitForSelector('#vd');
    eq(await p.locator('.task').count(), 1, vp.n + ': tarea'); eq(await p.locator('.mat a').count(), 2, vp.n + ': material');
    eq(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true, vp.n + ': sin scroll lateral en el vídeo');
    if (vp.n === 'm') {
      await p.evaluate(() => { const v = document.getElementById('vd'); v.muted = true; return v.play(); });
      await p.waitForFunction(() => document.getElementById('vd').ended, null, { timeout: 20000 }); await p.waitForTimeout(800);
      await p.waitForSelector('.side .n:has-text("✓")', { timeout: 5000 }).catch(() => {});
      eq(await p.locator('.side .n', { hasText: '✓' }).count(), 1, 'm: verlo entero cuenta como visto');
      await p.check('#tk'); await p.waitForTimeout(500);
    }
    await p.waitForTimeout(450); await p.screenshot({ path: OUT + '/c-video-' + vp.n + '.png', fullPage: vp.n === 'd' });
    await p.goto(O + '/growth#'); await p.waitForSelector('.hero');
    if (vp.n === 'd') { eq((await p.textContent('.top nav')).includes('100 %'), true, 'd: 100 % arriba'); eq(await p.textContent('.cat.done .chip'), '✓ Completada', 'd: Branding completada'); }
    eq(pe, [], vp.n + ': sin errores');
    await cx.close();
  }
  // saltar al final no cuenta: otro cliente nuevo con acceso
  const st2 = await ap.evaluate(() => fetch('/admin/api/growth', { headers: { 'x-404': '1' } }).then((r) => r.json()));
  const km = st2.members.find((m) => m.id === 'c_kissof01'); eq([km.seen, km.done], [1, 1], 'admin: ve el vídeo visto y la tarea');
  await ap.evaluate(() => fetch('/admin/api/growth/acc/c_quelo002', { method: 'POST', headers: { 'x-404': '1', 'content-type': 'application/json' }, body: JSON.stringify({ until: '' }) }));
  const cx = await br.newContext({ viewport: { width: 1280, height: 800 } }); await cx.addCookies(ck('tokclient_dddddddddddddddddddddddddddd')); const p = await cx.newPage();
  await p.goto(O + '/growth#v/' + L.id); await p.waitForSelector('#vd');
  await p.evaluate(() => new Promise((res) => { const v = document.getElementById('vd'); v.muted = true; v.addEventListener('loadedmetadata', () => { v.currentTime = 5.8; v.play().then(res, res); }, { once: true }); if (v.readyState > 0) { v.currentTime = 5.8; v.play().then(res, res); } }));
  await p.waitForFunction(() => document.getElementById('vd').ended, null, { timeout: 10000 }); await p.waitForTimeout(800);
  const pr = await p.evaluate((id) => fetch('/growth/api/me').then((r) => r.json()).then((d) => d.prog[id] || {}), L.id);
  eq(!!pr.seen, false, 'saltar al final no cuenta como visto');
  await br.close(); console.log(ok, 'bien', bad, 'mal'); process.exit(bad ? 1 : 0);
})().catch((e) => { console.log('ERROR', e); process.exit(1); });
