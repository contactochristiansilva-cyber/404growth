// Lote 52 (10/12/2026): Google Flow en modo manual, como el lote 51.
// La cola (flow/q52.json o q52b.json) se sube como archivo al input __up y se guarda en localStorage[__QK].
// Por trabajo (mkbat52.py): JS __gj(i) (espera, escribe el texto y elige cada referencia por JS) + clic REAL en la flecha de enviar.
// Si falta una referencia, __gj vacía la petición (el clic no envía nada) y apunta el trabajo en __nores.
window.__s = (ms) => new Promise((r) => setTimeout(r, ms));
window.__QK = window.__QK || 'q52';
window.__loadQ = () => { window.__Q = JSON.parse(localStorage[__QK]); return __Q.length; };
window.__ed = () => [...document.querySelectorAll('div[contenteditable=true]')].find((e) => (e.getAttribute('aria-label') || '').includes('crear')) || document.querySelector('div[contenteditable=true]');
window.__pt = (i) => { const e = __ed(); e.focus(); document.execCommand('selectAll', false); document.execCommand('insertText', false, __Q[i].t); return e.textContent.length; };
window.__clr = () => { const e = __ed(); e.focus(); document.execCommand('selectAll', false); document.execCommand('delete', false); };
window.__plus = () => [...document.querySelectorAll('button')].find((b) => (b.getAttribute('aria-label') || '').startsWith('Añadir ingredientes'));
window.__srch = async (txt) => {
  let inp = null;
  for (let k = 0; k < 30 && !inp; k++) { inp = document.querySelector('.cdk-overlay-container input[placeholder="Buscar recursos"]'); if (!inp) await __s(100); }
  if (!inp) return false;
  Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(inp, txt);
  inp.dispatchEvent(new Event('input', { bubbles: true }));
  await __s(1300); return true;
};
window.__pick = async (name) => {
  const base = name.replace('.jpg', '');
  for (let k = 0; k < 25; k++) {
    const o = [...document.querySelectorAll('.cdk-overlay-container [role=option]')].find((e) => (e.innerText || '').includes(base));
    if (o) { o.click(); await __s(900); return true; }
    await __s(200);
  }
  document.body.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', code: 'Escape', keyCode: 27, bubbles: true }));
  return false;
};
window.__F = JSON.parse(localStorage['__f_' + __QK] || '[]');
window.__sent = window.__sent || []; window.__nores = window.__nores || [];
window.__busy = () => { const e = __ed(); return e && e.textContent.trim().length > 0; };
window.__gj = async (i, wait = 7000) => {
  await __s(wait);
  if (__busy()) { __F.push(__sent.length ? __sent[__sent.length - 1] : i - 1); localStorage['__f_' + __QK] = JSON.stringify(__F); __clr(); await __s(500); }
  __pt(i); const res = [];
  for (let k = 0; k < __Q[i].r.length; k++) { const p = __plus(); if (p) p.click(); await __s(500); await __srch(__Q[i].r[k]); res.push(await __pick(__Q[i].r[k])); }
  if (res.includes(false)) { __nores.push(i); __clr(); return [i, 'SIN REF', res.join(',')]; }
  __sent.push(i); return [i, res.join(',')];
};
// Mensajes de error visibles en la rejilla (cupo, actividad inusual, políticas)
window.__err = () => { const t = document.body.innerText; return ['límite de uso', 'actividad inusual', 'infringir', 'demasiado rápido'].filter((w) => t.includes(w)); };

// ---------- SUBIDA: input propio, la cola y las referencias en JSON {nombre: base64}; drop en la rejilla de 15 en 15 ----------
window.__mkup = () => { let i = document.getElementById('__up'); if (!i) { i = document.createElement('input'); i.type = 'file'; i.multiple = true; i.id = '__up'; i.style.cssText = 'position:fixed;top:0;left:0;z-index:99999'; document.body.appendChild(i); } window.__files = window.__files || []; i.onchange = () => { window.__files = __files.concat([...i.files]); }; return 'ok'; };
window.__fromjson = async () => {
  let n = 0; window.__pend = window.__pend || [];
  for (const f of __files) {
    const o = JSON.parse(await f.text());
    if (Array.isArray(o)) { localStorage[__QK] = JSON.stringify(o); __loadQ(); continue; }
    for (const [k, v] of Object.entries(o)) { const b = Uint8Array.from(atob(v), (c) => c.charCodeAt(0)); __pend.push(new File([b], k, { type: 'image/jpeg' })); n++; }
  }
  window.__files = []; return n;
};
window.__drop = async () => { const g = document.querySelector('.cdk-virtual-scrollable') || document.body; let n = 0; while ((window.__pend || []).length) { const part = __pend.splice(0, 15); const dt = new DataTransfer(); part.forEach((f) => dt.items.add(f)); for (const t of ['dragenter', 'dragover', 'drop']) g.dispatchEvent(new DragEvent(t, { bubbles: true, cancelable: true, dataTransfer: dt })); n += part.length; await __s(8000); } return n; };

// ---------- VIEWER (otra pestaña del proyecto, en /edit/<id de la foto más nueva>) ----------
window.__viewer = () => {
  __loadQ();
  window.__nz = (s) => s.replace(/\s+/g, ' ').trim();
  window.__TM = {}; __Q.forEach((q) => { __TM[__nz(q.t)] = q; });
  window.__big = () => { let b = null, ba = 0; for (const i of document.querySelectorAll('img')) { const r = i.getBoundingClientRect(); const a = r.width * r.height; if (a > ba && i.complete && i.naturalWidth > 200) { ba = a; b = i; } } return b; };
  window.__jpg = async (img) => { const src = img.src.replace(/=[a-z0-9-]+$/i, '=s0'); const r = await fetch(src); const bm = await createImageBitmap(await r.blob()); const c = document.createElement('canvas'); c.width = bm.width; c.height = bm.height; c.getContext('2d').drawImage(bm, 0, 0); return { d: c.toDataURL('image/jpeg', 0.92), w: bm.width, h: bm.height }; };
  window.__R = window.__R || {}; window.__st = { n: 0, seen: 0, miss: [], nomatch: 0, done: false };
  window.__run = async (max, stopAfter = 40) => {
    let run = 0;
    for (let k = 0; k < max; k++) {
      const tp = document.querySelector('.text-part'); const t = tp ? __nz(tp.textContent) : '';
      if (t) { run = 0; const q = __TM[t]; if (q) { const kk = q.s + '__' + q.id; if (!__R[kk]) { try { __R[kk] = await __jpg(__big()); __R[kk].i = q.i; __st.n++; } catch (e) { __st.miss.push('ERR ' + kk); } } } else { __st.miss.push(t.slice(0, 50)); __st.nomatch++; } }
      else { run++; if (run >= stopAfter) { __st.done = 'fin (subidas)'; return; } }
      __st.seen++; const before = location.pathname; const prev = (__big() || {}).src || '';
      document.body.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', code: 'ArrowRight', keyCode: 39, which: 39, bubbles: true }));
      let w = 0; while (location.pathname === before && w < 60) { await __s(100); w++; }
      if (location.pathname === before) { __st.done = 'stuck'; return; }
      let w2 = 0; while (w2 < 60) { const im = __big(); if (im && im.complete && im.src !== prev) break; await __s(100); w2++; }
      await __s(150);
    }
    __st.done = true;
  };
  window.__send = (to, name, keys) => { const o = {}; (keys || Object.keys(__R)).forEach((k) => { o[k] = __R[k]; }); const bc = new BroadcastChannel('l48'); const json = JSON.stringify(o); bc.postMessage({ to, name, json }); return json.length; };
  return Object.keys(__TM).length;
};
'flow52 ok';
