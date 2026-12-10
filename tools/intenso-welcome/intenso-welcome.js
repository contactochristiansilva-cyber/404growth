/* Regalo de bienvenida (10/12/2026): un Esenciales de 30 ml gratis en el primer pedido.
   Se elige con la lupa (pop-up o cesta) y, al elegirlo, se pide siempre el correo. Sin códigos de descuento.
   El regalo es el producto oculto «perfume-de-bienvenida» (0 €, tipo Pack, «Perfume 1: Nº X»), que el flujo de stock descuenta como 30 ml de ese perfume. */
(() => {
  const W = window.I404W || {};
  if (!W.v) return;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (m) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));
  const fmt = (c) => (c / 100).toFixed(2).replace('.', ',') + ' €';
  const H = { 'Content-Type': 'application/json', Accept: 'application/json' };
  const KEY = 'i404w';
  const st = {
    get() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } },
    set(o) { try { localStorage.setItem(KEY, JSON.stringify({ ...st.get(), ...o })); } catch (e) {} },
  };
  const isWel = (it) => it.variant_id === W.v;
  const getCart = () => fetch('/cart.js', { headers: { Accept: 'application/json' } }).then((r) => r.json());
  const SRCH = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>';
  const GIFT = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18M12 8C10 4 6 4 6.5 6.5S12 8 12 8zM12 8c2-4 6-4 5.5-1.5S12 8 12 8z"/></svg>';

  /* ---------- datos de cada perfume (solo Esenciales con el 30 ml disponible) ---------- */
  const SKIP = /^(esenciales|nicho|extractos|mujer|hombre|unisex|mas-vendidos|novedades|stock-ml|oculto|para-.*|nota: .*|linea-.*)$/i;
  const PJ = {};
  const pj = (h) => PJ[h] || (PJ[h] = fetch(`/products/${encodeURIComponent(h)}.js`).then((r) => (r.ok ? r.json() : null)).catch(() => null));
  async function info(h) {
    const p = await pj(h);
    if (!p || p.type !== 'Esenciales') return null;
    const v = (p.variants || []).find((x) => /^30 ?ml$/i.test(String(x.title).trim()));
    if (!v || !v.available) return null;
    const fam = (p.tags || []).find((t) => !SKIP.test(t)) || '';
    const gen = (p.tags || []).find((t) => /^(mujer|hombre|unisex)$/i.test(t)) || '';
    let img = p.featured_image || '';
    if (img) img = (img.startsWith('//') ? 'https:' + img : img) + (img.includes('?') ? '&' : '?') + 'width=160';
    return { h: p.handle, n: p.title, f: [fam, gen].filter(Boolean).join(' · '), img, price: v.price };
  }
  let BEST = null;
  async function best() {
    if (BEST) return BEST;
    const all = [];
    for (const u of ['/collections/mas-vendidos/products.json?limit=40', '/collections/esenciales/products.json?limit=40']) {
      try {
        const j = await fetch(u).then((r) => (r.ok ? r.json() : null));
        const hs = ((j && j.products) || []).filter((p) => p.product_type === 'Esenciales').map((p) => p.handle);
        for (const h of hs) if (!all.includes(h)) all.push(h);
        if (all.length >= 8) break;
      } catch (e) { /* siguiente */ }
    }
    return (BEST = all);
  }
  async function search(q) {
    q = q.trim();
    const hs = [];
    if (q.length < 2) hs.push(...(await best()));
    else {
      try { const r = window.intensoEq ? await window.intensoEq(q) : null; if (r) hs.push(...r); } catch (e) { /* sin equivalencias */ }
      try {
        if (window.intensoSug) for (const x of await window.intensoSug(q, 8)) if (x.t === 'p') hs.push(...x.p.hs);
      } catch (e) { /* sin sugerencias */ }
      const num = q.replace(/^n[ºo°.]?\s*/i, '').trim();
      if (/^[a-z]{0,3}\d+$/i.test(num)) hs.push(num.toLowerCase());
      try {
        const u = `/search/suggest.json?q=${encodeURIComponent(q)}&resources[type]=product&resources[limit]=10&resources[options][unavailable_products]=hide&resources[options][fields]=title,product_type,tag,variants.title`;
        const j = await fetch(u).then((r) => r.json());
        for (const p of (j.resources && j.resources.results && j.resources.results.products) || []) if (p.type === 'Esenciales') hs.push(p.handle);
      } catch (e) { /* sin búsqueda */ }
    }
    const uniq = [...new Set(hs)].slice(0, 16);
    return (await Promise.all(uniq.map(info))).filter(Boolean).slice(0, 4);
  }

  /* ---------- pop-up ---------- */
  const box = $('[data-wg]');
  const bg = $('[data-wg-bg]');
  const q = box && $('[data-wg-q]', box);
  const res = box && $('[data-wg-res]', box);
  const s1 = box && $('[data-wg-s1]', box);
  const s2 = box && $('[data-wg-s2]', box);
  const mail = box && $('[data-wg-m]', box);
  const err = box && $('[data-wg-err]', box);
  let list = [], chosen = null, seq = 0, tq;

  async function run(text) {
    const my = ++seq;
    res.innerHTML = '<p class="wg-wait">Buscando…</p>';
    const r = await search(text);
    if (my !== seq) return;
    list = r;
    const head = text.trim().length < 2 && r.length ? '<p class="wg-rh">Los más elegidos</p>' : '';
    res.innerHTML = r.length
      ? head + '<div class="wg-rl">' + r.map((x, i) => `<div class="wg-r"><span class="wg-ri">${x.img ? `<img src="${esc(x.img)}" alt="" loading="lazy">` : ''}</span><span class="wg-rt"><b>${esc(x.n)}</b><small>${esc(x.f)}${x.f ? ' · ' : ''}30 ml</small></span><span class="wg-rp"><s>${fmt(x.price)}</s><em>Gratis</em></span><button class="wg-btn" type="button" data-wg-pick="${i}">Elegir</button></div>`).join('') + '</div>'
      : '<p class="wg-none">No lo encontramos entre los Esenciales disponibles. Prueba con otro nombre, un número o una nota (vainilla, ámbar…).</p>';
  }
  function step(n) {
    s1.hidden = n !== 1;
    s2.hidden = n !== 2;
    if (n === 2 && chosen) {
      $('[data-wg-pickbox]', box).innerHTML = `<span class="wg-ri">${chosen.img ? `<img src="${esc(chosen.img)}" alt="">` : ''}</span><span class="wg-rt"><b>${esc(chosen.n)} <em>· Gratis</em></b><small>${esc(chosen.f)}${chosen.f ? ' · ' : ''}30 ml</small></span><button class="lnk" type="button" data-wg-back>Cambiar</button>`;
      if (!mail.value) mail.value = st.get().mail || W.cust || '';
      err.hidden = true;
      setTimeout(() => mail.focus(), 60);
    }
    if (n === 1) setTimeout(() => q && q.focus(), 60);
  }
  let lastFocus = null;
  function show() {
    if (!box) return;
    lastFocus = document.activeElement;
    box.hidden = false; bg.hidden = false;
    document.documentElement.classList.add('wg-on');
    step(1);
    if (!res.innerHTML) run(q.value || '');
  }
  function hide(snooze) {
    if (!box || box.hidden) return;
    box.hidden = true; bg.hidden = true;
    document.documentElement.classList.remove('wg-on');
    if (snooze) st.set({ snooze: Date.now() + 3 * 864e5 });
    lastFocus && lastFocus.focus && lastFocus.focus();
  }
  window.i404wOpen = show;

  if (box) {
    q.addEventListener('input', () => { clearTimeout(tq); tq = setTimeout(() => run(q.value), 220); });
    q.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); clearTimeout(tq); run(q.value); } });
    box.addEventListener('click', (e) => {
      const p = e.target.closest('[data-wg-pick]');
      if (p) { chosen = list[+p.dataset.wgPick]; if (chosen) step(2); return; }
      if (e.target.closest('[data-wg-back]')) { step(1); return; }
      if (e.target.closest('[data-wg-x]')) hide(true);
    });
    bg.addEventListener('click', () => hide(true));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !box.hidden) hide(true); });
    s2.addEventListener('submit', async (e) => {
      e.preventDefault();
      const m = mail.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(m)) { err.textContent = 'Escribe un correo válido.'; err.hidden = false; mail.focus(); return; }
      const btn = $('button[type=submit]', s2);
      btn.disabled = true; err.hidden = true;
      try {
        await addGift(chosen, m);
        if ($('[data-wg-nl]', s2).checked) subscribe(m);
        hide(false);
        refresh(true);
      } catch (ex) {
        err.textContent = 'No hemos podido añadirlo. Inténtalo de nuevo.'; err.hidden = false;
      }
      btn.disabled = false;
    });
  }

  async function addGift(p, m) {
    const c = await getCart();
    for (const it of c.items.filter(isWel)) await fetch('/cart/change.js', { method: 'POST', headers: H, body: JSON.stringify({ id: it.key, quantity: 0 }) });
    const r = await fetch('/cart/add.js', { method: 'POST', headers: H, body: JSON.stringify({ items: [{ id: W.v, quantity: 1, properties: { 'Perfume 1': p.n, _u: '/products/' + p.h, _img: p.img } }] }) });
    if (!r.ok) throw new Error('add');
    await fetch('/cart/update.js', { method: 'POST', headers: H, body: JSON.stringify({ attributes: { 'Regalo de bienvenida': p.n + ' · 30 ml', 'Correo del regalo': m } }) });
    st.set({ mail: m, pick: p.h, snooze: 0 });
  }
  function subscribe(m) {
    const f = new FormData();
    f.append('form_type', 'customer'); f.append('utf8', '✓');
    f.append('contact[email]', m); f.append('contact[tags]', 'newsletter,regalo-bienvenida');
    fetch('/contact', { method: 'POST', body: f, credentials: 'same-origin' }).catch(() => {});
  }
  async function refresh(openCart) {
    if ($('[data-cart-page]')) { location.reload(); return; }
    if (openCart) { const o = $('[data-open="cart"]'); if (o) { o.click(); return; } }
    if (window.intensoCart) window.intensoCart();
  }

  /* ---------- en la cesta (lateral y página) ---------- */
  function blockHTML(cart) {
    const gift = cart.items.find(isWel);
    const paid = cart.items.some((it) => !isWel(it) && it.product_type !== 'Regalo');
    if (gift) {
      const pr = gift.properties || {};
      const img = pr._img || (gift.image ? gift.image + (gift.image.includes('?') ? '&' : '?') + 'width=160' : '');
      return `<div class="wgc wgc-on"><span class="wg-ri">${img ? `<img src="${esc(img)}" alt="">` : ''}</span><span class="wgc-t"><b>${esc(pr['Perfume 1'] || '')} · 30 ml</b><small>Tu perfume de bienvenida · Esenciales</small><span class="wgc-a"><button class="lnk" type="button" data-wg-open>Cambiar</button><button class="lnk" type="button" data-wg-rm="${esc(gift.key)}">Quitar</button></span></span><em class="wgc-free">Gratis</em></div>`;
    }
    if (!W.ok || !paid || !box) return '';
    return `<div class="wgc"><div class="wgc-h">${GIFT}<b>Tu primer perfume, de regalo</b><em class="wgc-free">Gratis</em></div><p>Es tu primer pedido: elige un Esenciales de 30 ml y te lo regalamos. Al elegirlo, te pedimos tu correo.</p><button type="button" class="wgc-q" data-wg-open>${SRCH}<span>Escribe tu perfume favorito</span></button></div>`;
  }
  async function paint(cart) {
    if (!cart) cart = await getCart();
    const gift = cart.items.find(isWel);
    if (gift && !W.ok) { /* cliente que ya ha comprado: el regalo no vale */
      await fetch('/cart/change.js', { method: 'POST', headers: H, body: JSON.stringify({ id: gift.key, quantity: 0 }) });
      return refresh(false);
    }
    const html = blockHTML(cart);
    const lines = $('[data-cart-lines]');
    if (lines) {
      let el = $('[data-wgc]', lines);
      if (!el) { el = document.createElement('div'); el.setAttribute('data-wgc', ''); const cl = $('.cl-list', lines); if (cl) cl.insertAdjacentElement('afterend', el); else lines.appendChild(el); }
      el.innerHTML = html;
    }
    const pg = $('[data-wg-page]');
    if (pg) pg.innerHTML = html;
  }
  window.addEventListener('intenso:cart', (e) => paint(e.detail));
  if ($('[data-wg-page]')) paint();
  document.addEventListener('click', async (e) => {
    if (e.target.closest('[data-wg-open]')) { e.preventDefault(); show(); return; }
    const rm = e.target.closest('[data-wg-rm]');
    if (rm) {
      e.preventDefault(); rm.disabled = true;
      await fetch('/cart/change.js', { method: 'POST', headers: H, body: JSON.stringify({ id: rm.dataset.wgRm, quantity: 0 }) });
      refresh(false);
    }
  });

  /* al pagar: el correo del regalo ya escrito en el pago */
  window.i404co = async () => {
    try {
      const s = st.get();
      if (!s.mail || W.cust) return '';
      const c = await getCart();
      return c.items.some(isWel) ? '?checkout%5Bemail%5D=' + encodeURIComponent(s.mail) : '';
    } catch (e) { return ''; }
  };

  /* ---------- cuándo sale solo: primera visita del día, a los 5 s, si no hay otro panel abierto ---------- */
  if (box && W.ok) {
    const s = st.get();
    let seen = false;
    try { seen = sessionStorage.getItem('i404w-s') === '1'; } catch (e) { seen = false; }
    if (!(s.snooze > Date.now()) && !seen) {
      const busy = () => $('.drawer.is-open') || $$('[data-ck]').some((x) => !x.hidden && x.offsetParent !== null) || !box.hidden;
      const tryShow = async (n) => {
        if (busy()) { if (n < 12) setTimeout(() => tryShow(n + 1), 5000); return; }
        try { const c = await getCart(); if (c.items.some(isWel)) return; } catch (e) { /* sigue */ }
        try { sessionStorage.setItem('i404w-s', '1'); } catch (e) { /* sin sesión */ }
        show();
      };
      const go = () => setTimeout(() => tryShow(0), 5000);
      if (document.readyState === 'complete') go(); else window.addEventListener('load', go, { once: true });
    }
  }
})();
