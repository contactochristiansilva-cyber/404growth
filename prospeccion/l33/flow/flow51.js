// Lote 51 (9/12/2026, como el 49): Google Flow en modo manual, como los lotes 39-41.
// Trabajos en localStorage.__q51 (flow/q51.json: [{s, id, f, r:[refs], t, i}], ordenados por formato).
// Por trabajo (mkbat51.py): JS __go(i) (escribe el texto y busca la 1.ª referencia) + tecla REAL «Down Return»;
// __gk(i,k) para la 2.ª y la 3.ª; y clic REAL en la flecha de enviar. Sin referencias: __go0(i).

// ---------- PROJECT ----------
window.__Q = JSON.parse(localStorage.__q51);
window.__s = (ms) => new Promise((r) => setTimeout(r, ms));
window.__ed = () => [...document.querySelectorAll('div[contenteditable=true]')].find((e) => (e.getAttribute('aria-label') || '').includes('crear')) || document.querySelector('div[contenteditable=true]');
window.__pt = (i) => { const e = __ed(); e.focus(); document.execCommand('selectAll', false); document.execCommand('insertText', false, __Q[i].t); return e.textContent.length; };
window.__plus = () => [...document.querySelectorAll('button')].find((b) => (b.getAttribute('aria-label') || '').startsWith('Añadir ingredientes'));
window.__srch = async (txt) => {
  let inp = null;
  for (let k = 0; k < 30 && !inp; k++) { inp = document.querySelector('.cdk-overlay-container input[placeholder="Buscar recursos"]'); if (!inp) await __s(100); }
  if (!inp) return 'sin buscador';
  Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(inp, txt);
  inp.dispatchEvent(new Event('input', { bubbles: true }));
  await __s(1300); return txt;
};
window.__pr = async (i, k) => { if (!document.querySelector('.cdk-overlay-container input[placeholder="Buscar recursos"]')) { const p = __plus(); if (p) p.click(); } return await __srch(__Q[i].r[k]); };
window.__F = JSON.parse(localStorage.__f51 || '[]');
window.__busy = () => { const e = __ed(); return e && e.textContent.trim().length > 0; };   // la petición anterior no se fue
window.__go = async (i) => {
  await __s(2200);
  if (__busy()) { __F.push(__Q[i - 1] ? i - 1 : i); localStorage.__f51 = JSON.stringify(__F); }
  __pt(i); return await __pr(i, 0);
};
window.__go0 = async (i) => { await __s(2200); if (__busy()) { __F.push(i - 1); localStorage.__f51 = JSON.stringify(__F); } return __pt(i); };
window.__gk = async (i, k) => { await __s(1100); return await __pr(i, k); };

// ---------- VIEWER (otra pestaña, en /edit/<id de la foto más nueva>) ----------
// (es el de flow39.js con __q51) — window.__Q = JSON.parse(localStorage.__q51); y el resto igual:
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

// ---------- RECEIVER (cada pestaña flow.google.com/robots.txt, con su nombre r1, r2…) ----------
// window.__me = 'r1'; { const bc = new BroadcastChannel("l48"); bc.onmessage = (e) => { if (e.data.to !== __me) return; const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([e.data.json], { type: 'application/json' })); a.download = e.data.name; document.body.appendChild(a); a.click(); bc.postMessage({ ack: __me, len: e.data.json.length }); }; }

// ---------- FORMATO (lote 44): abre el chip del modelo y pulsa el formato; después, tecla Escape REAL ----------
window.__fmt = async (f) => {
  const chip = [...document.querySelectorAll('button')].find((b) => /Nano Banana/.test(b.innerText || '') && b.getBoundingClientRect().top > innerHeight - 150);
  if (!chip) return 'sin chip'; chip.click(); await __s(700);
  const opt = [...document.querySelectorAll('.cdk-overlay-container button, .cdk-overlay-container [role=radio], .cdk-overlay-container div')].find((e) => (e.innerText || '').trim().endsWith(f) && (e.innerText || '').trim().length <= 12);
  if (!opt) return 'sin opción ' + f; opt.click(); await __s(400); return 'ok ' + f;
};

// ---------- SUBIDA DE REFERENCIAS (lote 48): input propio + drop sintético en la rejilla, de 20 en 20 ----------
window.__mkup = () => { let i = document.getElementById('__up'); if (!i) { i = document.createElement('input'); i.type = 'file'; i.multiple = true; i.id = '__up'; i.style.cssText = 'position:fixed;top:0;left:0;z-index:99999'; document.body.appendChild(i); i.onchange = () => { window.__pend = (window.__pend || []).concat([...i.files]); }; } return 'ok'; };
window.__drop = async () => { const g = document.querySelector('.cdk-virtual-scrollable') || document.body; let n = 0; while ((window.__pend || []).length) { const part = __pend.splice(0, 20); const dt = new DataTransfer(); part.forEach((f) => dt.items.add(f)); for (const t of ['dragenter', 'dragover', 'drop']) g.dispatchEvent(new DragEvent(t, { bubbles: true, cancelable: true, dataTransfer: dt })); n += part.length; await __s(6000); } return n; };

// ---------- REFERENCIAS EN JSON (lote 51): archivos {nombre: base64} subidos al input __up → File → __pend ----------
window.__fromjson = async () => { const i = document.getElementById('__up'); let n = 0; window.__pend = []; for (const f of i.files) { if (!f.name.endsWith('.json')) { __pend.push(f); continue; } const o = JSON.parse(await f.text()); for (const [k, v] of Object.entries(o)) { const b = Uint8Array.from(atob(v), (c) => c.charCodeAt(0)); __pend.push(new File([b], k, { type: 'image/jpeg' })); n++; } } return n; };

// ---------- UNA LLAMADA POR TRABAJO (lote 49+): la referencia se elige por JS con clic en su [role=option] ----------
window.__pick = async (name) => {
  for (let k = 0; k < 25; k++) {
    const o = [...document.querySelectorAll('.cdk-overlay-container [role=option]')].find((e) => (e.innerText || '').includes(name.replace('.jpg', ''))) || document.querySelector('.cdk-overlay-container [role=option]');
    if (o) { o.click(); await __s(900); return true; }
    await __s(200);
  }
  return false;
};
window.__gj = async (i) => {
  await __s(2200);
  if (__busy()) { __F.push(i - 1); localStorage.__f51 = JSON.stringify(__F); }
  __pt(i); const res = [];
  for (let k = 0; k < __Q[i].r.length; k++) { const p = __plus(); if (p) p.click(); await __s(500); await __srch(__Q[i].r[k]); res.push(await __pick(__Q[i].r[k])); }
  return [i, res.join(','), document.querySelectorAll('[data-chip-ref], .ref-chip').length];
};
