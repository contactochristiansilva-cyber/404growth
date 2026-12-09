async (page) => {
  const L = __LIST__;
  const out = {};
  const get = async (u) => { try { const r = await page.request.get(u, { timeout: 12000, maxRedirects: 5, headers: { 'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131 Safari/537.36', 'accept-language': 'es-ES,es' } }); return { c: r.status(), h: r.headers(), t: await r.text() }; } catch (e) { return { c: 0, t: '', e: String(e).slice(0, 40) }; } };
  const one = async ([u, d]) => {
    const b = 'https://' + d;
    const a = await get(b + '/products.json?limit=250');
    if (a.c === 200 && /"products"\s*:\s*\[/.test(a.t)) { const n = (a.t.match(/"handle"\s*:/g) || []).length; out[u] = 'S' + n; return; }
    const w = await get(b + '/wp-json/wc/store/v1/products?per_page=1');
    if (w.c === 200 && /"prices"/.test(w.t)) { out[u] = 'W' + (w.h['x-wp-total'] || '?'); return; }
    const h = await get(b + '/');
    if (!h.c) { out[u] = 'X:' + (h.e || ''); return; }
    const t = h.t.toLowerCase();
    const pl = /prestashop/.test(t) ? 'P' : /wix\.com|wixstatic/.test(t) ? 'Wx' : /squarespace/.test(t) ? 'Sq' : /jimdo/.test(t) ? 'J' : /woocommerce/.test(t) ? 'Wc' : /shopify/.test(t) ? 'Sh' : /magento/.test(t) ? 'M' : '-';
    const cart = /add-to-cart|addtocart|añadir al carrito|anadir al carrito|añadir a la cesta|add to cart|carrito|cart\b|checkout/.test(t);
    const pr = (t.match(/\d+[.,]\d{2}\s?(?:€|&euro;|eur)|€\s?\d+[.,]\d{2}/g) || []).length;
    const err = /parking|for sale|se vende este dominio|domain is for sale|próximamente|en construcci|mantenimiento|coming soon|password|account suspended|cuenta suspendida/.test(t.slice(0, 20000));
    out[u] = 'H' + h.c + ' ' + pl + (cart ? ' cart' : '') + ' p' + pr + (err ? ' ERR' : '') + ' L' + Math.round(t.length / 1000);
  };
  const q = L.slice(); const run = async () => { while (q.length) await one(q.shift()); };
  await Promise.all(Array.from({ length: 10 }, run));
  return JSON.stringify(out);
}
