/* ---------- v86 · Growth (29/11/2026): la plataforma de vídeos de 404growth.com/growth ----------
   Chris: «crear una plataforma dentro de 404 Growth donde se alojen vídeos ya grabados por categorías, y cuando vendemos el servicio
   simplemente damos acceso a esto». Las categorías se llaman tal cual son (nada de nombres inventados).
     /growth              la página (entrar, sin acceso, inicio, categoría y vídeo)
     /growth/api/login    POST  entra con el usuario y la contraseña del portal (la sesión vale para toda la web)
     /growth/api/logout   POST
     /growth/api/me       GET   qué ve: {state:'login'|'off'|'ok'} y, con acceso, categorías, vídeos y su progreso
     /growth/api/p        POST  progreso de un vídeo {id, pos, pct} o la tarea {id, done}
     /growth/api/v/<id>   GET   el vídeo, con rangos de bytes (Safari los necesita), desde R2 (binding TV, carpeta growth/)
     /growth/api/i/<id>   GET   la portada del vídeo
   Quién entra: el admin siempre; un cliente si su ficha tiene acceso en gacc (hasta una fecha o sin límite). Se da en el admin › Growth.
   En el admin › Growth (growthApi): categorías, vídeos (se suben por partes de 16 MiB a R2), y el acceso de cada cliente. */
const G_PART = 16 * 1048576, G_VMAX = 4 * 1073741824, G_PMAX = 1500000;
const G_ID = /^g_[A-Za-z0-9_-]{8,20}$/, G_CAT = /^[a-z0-9-]{2,40}$/, G_VK = /^growth\/g_[A-Za-z0-9_-]{8,20}\/[A-Za-z0-9_-]{8,30}\.(mp4|mov|webm|m4v)$/;
const G_SEED = [
  ["primeros-pasos", "Primeros pasos", "Los primeros 30 días con la tienda online abierta.", ["Cómo avisar a tus clientas de siempre de que ya vendes online", "El día de apertura", "Tus primeros 10 pedidos", "Qué mirar cada mañana", "Lo básico de Shopify"]],
  ["branding", "Branding", "Que tu marca se reconozca y se recuerde.", ["Tu marca en una frase", "Fotos de producto con el móvil", "Fotos con IA sin que se note", "El tono de tus textos", "Packaging y unboxing"]],
  ["posicionamiento", "Posicionamiento en el mercado", "Por qué te compran a ti y no a otro.", ["Cómo competir con Zara, Shein y Amazon", "Encuentra tu nicho", "Precio: barato, justo o caro", "Tu historia como ventaja"]],
  ["trafico-organico", "Tráfico orgánico", "Visitas a tu tienda sin pagar anuncios.", ["Instagram para tiendas", "Reels que venden", "Directos de venta", "TikTok para tiendas", "Tu ficha de Google Maps", "WhatsApp: listas de difusión y catálogo"]],
  ["paid-media", "Paid media", "Anuncios en Meta, Google y TikTok.", ["Meta Ads desde cero", "Tu primera campaña con 10 € al día", "Retargeting: vuelve a quien ya te visitó", "Catálogo dinámico", "Google Shopping", "Cómo leer los números de tus anuncios"]],
  ["grabar-anuncios", "Cómo grabar anuncios", "Contenido y anuncios grabados con el móvil.", ["Luz, sonido y encuadre en tu tienda", "Cómo salir a cámara", "Graba a tus clientas (UGC)", "Edita en 15 minutos", "Un mes de contenido en una mañana"]],
  ["anuncios-ganadores", "Anuncios ganadores", "Creatividades que venden.", ["Ángulos: por qué te compran", "Ganchos de 3 segundos", "6 guiones que funcionan en tiendas", "Anuncios estáticos que paran el scroll", "Prueba 5 anuncios y quédate con el bueno"]],
  ["lanzamientos", "Lanzamientos", "Novedades cada semana para vender más.", ["Por qué lanzar 2 o 3 veces por semana", "La lista de espera", "Stock ajustado sin perder ventas", "Stories de cuenta atrás", "El email del lanzamiento"]],
  ["conversion", "Conversión", "Que quien entra en tu tienda, compre.", ["La ficha de producto que vende", "Tallas y dudas antes de comprar", "Reseñas", "Envío gratis a partir de un importe", "Packs y venta en la cesta", "Cestas abandonadas"]],
  ["email-fidelizacion", "Email marketing y fidelización", "Que tus clientas vuelvan a comprar.", ["Email marketing con Shopify", "Los 5 correos automáticos", "Tu lista VIP", "El correo de cumpleaños", "Cómo pedir reseñas", "De clienta de la tienda a clienta online"]],
  ["campanas", "Campañas del año", "Las fechas que más venden, preparadas con tiempo.", ["Black Friday", "Navidad y Reyes", "Rebajas", "San Valentín", "Día de la Madre", "Fiestas de tu ciudad", "Vuelta al cole"]],
  ["numeros", "Números y rentabilidad", "Márgenes, presupuesto y cuándo empiezas a ganar.", ["Tu margen real por producto", "Cuánto gastar en anuncios", "Cuánto cobrar por el envío", "Cuándo empiezas a ganar dinero", "Las 5 cifras de cada lunes"]],
  ["logistica", "Logística y atención al cliente", "El día a día de los pedidos.", ["Prepara pedidos rápido", "Elige empresa de envíos", "Devoluciones", "Atención al cliente por WhatsApp", "Lo legal que debe tener tu tienda"]],
  ["ia", "IA para tu tienda", "Herramientas de IA que te ahorran horas.", ["Descripciones de producto en un minuto", "Fotos de producto con IA", "Un mes de ideas de contenido", "Contesta mensajes con IA", "Prompts listos para copiar"]],
  ["casos", "Casos reales", "Tiendas reales, analizadas. Crece cada mes.", ["Análisis de la tienda de un miembro", "Marcas que lo hacen bien", "Antes y después de un anuncio", "Directo de preguntas"]],
];
let gOk = false;
async function gReady(env) {
  if (gOk) return;
  await env.DB.batch([
    env.DB.prepare("CREATE TABLE IF NOT EXISTS gcat (id TEXT PRIMARY KEY, n INTEGER NOT NULL, name TEXT NOT NULL, descr TEXT NOT NULL DEFAULT '')"),
    env.DB.prepare("CREATE TABLE IF NOT EXISTS gles (id TEXT PRIMARY KEY, cat TEXT NOT NULL, n INTEGER NOT NULL, title TEXT NOT NULL, descr TEXT NOT NULL DEFAULT '', task TEXT NOT NULL DEFAULT '', links TEXT NOT NULL DEFAULT '[]', dur INTEGER NOT NULL DEFAULT 0, vk TEXT, vtype TEXT, vsize INTEGER NOT NULL DEFAULT 0, vw INTEGER NOT NULL DEFAULT 0, vh INTEGER NOT NULL DEFAULT 0, poster INTEGER NOT NULL DEFAULT 0, up TEXT, upk TEXT, upsize INTEGER NOT NULL DEFAULT 0, pub INTEGER NOT NULL DEFAULT 1, created INTEGER NOT NULL, updated INTEGER NOT NULL)"),
    env.DB.prepare("CREATE INDEX IF NOT EXISTS gles_cat ON gles (cat, n)"),
    env.DB.prepare("CREATE TABLE IF NOT EXISTS gprog (uid TEXT NOT NULL, lid TEXT NOT NULL, pct INTEGER NOT NULL DEFAULT 0, pos INTEGER NOT NULL DEFAULT 0, seen INTEGER NOT NULL DEFAULT 0, done INTEGER NOT NULL DEFAULT 0, at INTEGER NOT NULL, PRIMARY KEY (uid, lid))"),
    env.DB.prepare("CREATE TABLE IF NOT EXISTS gacc (cid TEXT PRIMARY KEY, until TEXT NOT NULL DEFAULT '', since INTEGER NOT NULL, first INTEGER, last INTEGER)"),
  ]);
  if (!(await getMeta(env, "growth_seed1"))) {
    const now = Date.now(), q = [];
    G_SEED.forEach((c, i) => {
      q.push(env.DB.prepare("INSERT OR IGNORE INTO gcat (id, n, name, descr) VALUES (?1, ?2, ?3, ?4)").bind(c[0], i + 1, c[1], c[2]));
      c[3].forEach((t, k) => q.push(env.DB.prepare("INSERT INTO gles (id, cat, n, title, created, updated) VALUES (?1, ?2, ?3, ?4, ?5, ?5)").bind(rid("g_"), c[0], k + 1, t, now)));
    });
    await env.DB.batch(q);
    await setMeta(env, "growth_seed1", String(now));
  }
  gOk = true;
}
const gLinks = (v) => { const a = parse(v, []); return Array.isArray(a) ? a.filter((x) => x && typeof x.t === "string" && okUrl(x.u)).slice(0, 12) : []; };
const gLes = (r, all) => {
  const o = { id: r.id, cat: r.cat, n: r.n, title: r.title, descr: r.descr, task: r.task, links: gLinks(r.links), dur: r.dur, has: !!r.vk, poster: r.poster || 0, vw: r.vw || 0, vh: r.vh || 0 };
  if (all) Object.assign(o, { pub: r.pub, vsize: r.vsize, vtype: r.vtype || "", up: !!r.up, updated: r.updated });
  return o;
};
async function gWho(req, env) {
  const me = await session(req, env);
  if (!me) return { st: 401 };
  if (me.role === "admin") return { me, ok: true, admin: true, name: "Christian", biz: "404 Growth", until: "" };
  if (me.role !== "client" || !me.client_id) return { st: 403 };
  const c = await env.DB.prepare("SELECT c.id, c.name, c.contact, a.until, a.first FROM clients c LEFT JOIN gacc a ON a.cid = c.id WHERE c.id = ?1").bind(me.client_id).first();
  if (!c) return { st: 403 };
  const ct = parse(c.contact, {}) || {}, first = String((ct.name || "")).trim().split(/\s+/)[0] || "";
  const has = c.until !== null && c.until !== undefined && (c.until === "" || c.until >= madridDay());
  return { me, ok: has, admin: false, cid: c.id, name: first, biz: c.name, until: c.until === null || c.until === undefined ? null : c.until, first: c.first };
}
async function gVideo(req, env, key, type) {
  const hd = await env.TV.head(key); if (!hd) return bad("missing", 404);
  const size = hd.size, ct = (hd.httpMetadata && hd.httpMetadata.contentType) || type || "video/mp4";
  let a = 0, z = size - 1, part = false;
  const rg = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get("range") || "");
  if (rg && (rg[1] || rg[2])) {
    if (rg[1]) { a = Number(rg[1]); z = rg[2] ? Math.min(Number(rg[2]), size - 1) : size - 1; } else { a = Math.max(0, size - Number(rg[2])); }
    if (a > z || a >= size) return new Response(null, { status: 416, headers: { "content-range": "bytes */" + size } });
    part = true;
  }
  const obj = await env.TV.get(key, part ? { range: { offset: a, length: z - a + 1 } } : undefined); if (!obj) return bad("missing", 404);
  const hh = Object.assign({}, SEC, { "content-type": ct, "accept-ranges": "bytes", "content-length": String(z - a + 1), "cache-control": "private, max-age=3600" });
  if (part) hh["content-range"] = "bytes " + a + "-" + z + "/" + size;
  return new Response(obj.body, { status: part ? 206 : 200, headers: hh });
}
const G_CSP = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'";
async function growthPublic(req, env, ctx, p) {
  const m = req.method;
  if (p === "") {
    if (m !== "GET") return bad("method", 405);
    return new Response(PAGES.growth, { headers: Object.assign({}, SEC, { "content-type": "text/html; charset=utf-8", "content-security-policy": G_CSP }) });
  }
  if (!p.startsWith("api/")) return go("/growth");
  const q = p.slice(4);
  if (m !== "GET" && !ours(req, env)) return bad("origin", 403);
  if (q === "login" && m === "POST") return login(req, env, "client");
  if (q === "logout" && m === "POST") return logout(req, env);
  await gReady(env);
  const w = await gWho(req, env), DBq = env.DB, now = Date.now();
  if (q === "me" && m === "GET") {
    const wa = contactOf(await cfgOf(env)).wa;
    if (w.st === 401) return json({ state: "login", wa });
    if (!w.ok) return json({ state: "off", name: w.name || "", biz: w.biz || "", until: w.until || null, wa });
    if (!w.admin) {
      await DBq.prepare("UPDATE gacc SET first = COALESCE(first, ?2), last = ?2 WHERE cid = ?1").bind(w.cid, now).run();
      if (!w.first) { const pr = pushAll(env, { title: "Ha entrado en Growth · " + w.biz, body: "Es la primera vez que abre la plataforma de vídeos.", tag: "growth-" + w.cid, url: "/admin#growth" }).catch(() => {}); if (ctx && ctx.waitUntil) ctx.waitUntil(pr); }
    }
    const cats = (await DBq.prepare("SELECT id, n, name, descr FROM gcat ORDER BY n").all()).results || [];
    const les = ((await DBq.prepare("SELECT * FROM gles WHERE pub = 1 ORDER BY n").all()).results || []).map((r) => gLes(r, false));
    const pr = (await DBq.prepare("SELECT lid, pct, pos, seen, done, at FROM gprog WHERE uid = ?1").bind(w.me.id).all()).results || [];
    const prog = {}; pr.forEach((x) => { prog[x.lid] = { pct: x.pct, pos: x.pos, seen: x.seen, done: x.done, at: x.at }; });
    return json({ state: "ok", name: w.name, biz: w.biz, until: w.until, admin: w.admin, wa, cats, les, prog });
  }
  if (w.st) return bad("auth", w.st);
  if (!w.ok) return bad("off", 403);
  if (q === "p" && m === "POST") {
    const b = await body(req, 4000); if (!b || !G_ID.test(String(b.id || ""))) return bad("body");
    const r = await DBq.prepare("SELECT id FROM gles WHERE id = ?1 AND pub = 1").bind(b.id).first(); if (!r) return bad("missing", 404);
    const pos = Math.max(0, Math.min(86400, Math.floor(Number(b.pos) || 0))), pct = Math.max(0, Math.min(100, Math.round(Number(b.pct) || 0)));
    const done = b.done === true ? 1 : b.done === false ? 0 : null, seen = pct >= 90 ? 1 : 0;
    await DBq.prepare("INSERT INTO gprog (uid, lid, pct, pos, seen, done, at) VALUES (?1, ?2, ?3, ?4, ?5, COALESCE(?6, 0), ?7) ON CONFLICT(uid, lid) DO UPDATE SET pct = MAX(pct, excluded.pct), pos = CASE WHEN ?8 = 1 THEN excluded.pos ELSE pos END, seen = MAX(seen, excluded.seen), done = CASE WHEN ?6 IS NULL THEN done ELSE ?6 END, at = excluded.at")
      .bind(w.me.id, b.id, pct, pos, seen, done, now, b.pos === undefined ? 0 : 1).run();
    const x = await DBq.prepare("SELECT pct, pos, seen, done FROM gprog WHERE uid = ?1 AND lid = ?2").bind(w.me.id, b.id).first();
    return json({ ok: true, prog: x });
  }
  const vm = /^(v|i)\/(g_[A-Za-z0-9_-]{8,20})$/.exec(q);
  if (vm && m === "GET") {
    if (!env.TV) return bad("novid", 503);
    const r = await DBq.prepare("SELECT id, vk, vtype, poster, pub FROM gles WHERE id = ?1").bind(vm[2]).first();
    if (!r || (!r.pub && !w.admin)) return bad("missing", 404);
    if (vm[1] === "v") { if (!r.vk) return bad("missing", 404); return gVideo(req, env, r.vk, r.vtype); }
    if (!r.poster) return bad("missing", 404);
    const obj = await env.TV.get("growth/" + r.id + "/poster.jpg"); if (!obj) return bad("missing", 404);
    return new Response(obj.body, { headers: Object.assign({}, SEC, { "content-type": "image/jpeg", "cache-control": "private, max-age=86400" }) });
  }
  return bad("missing", 404);
}
async function growthApi(req, env, p) {
  await gReady(env);
  const m = req.method, DBq = env.DB, now = Date.now(), q = p.split("/");   // growth, growth/cat/<id>, growth/les[/<id>[/v|vp|poster]], growth/acc/<cid>
  if (p === "growth" && m === "GET") {
    const cats = (await DBq.prepare("SELECT id, n, name, descr FROM gcat ORDER BY n").all()).results || [];
    const les = ((await DBq.prepare("SELECT * FROM gles ORDER BY n").all()).results || []).map((r) => gLes(r, true));
    const mem = (await DBq.prepare("SELECT c.id, c.name, c.contact, c.archived, (SELECT email FROM users WHERE client_id = c.id AND role = 'client' AND disabled = 0 ORDER BY created LIMIT 1) AS email, a.until, a.since, a.first, a.last FROM clients c LEFT JOIN gacc a ON a.cid = c.id WHERE c.archived = 0 OR a.cid IS NOT NULL ORDER BY (a.cid IS NULL), c.created DESC").all()).results || [];
    const sn = (await DBq.prepare("SELECT u.client_id AS cid, SUM(g.seen) AS seen, SUM(g.done) AS done, MAX(g.at) AS at FROM gprog g JOIN users u ON u.id = g.uid WHERE u.role = 'client' GROUP BY u.client_id").all()).results || [];
    const by = {}; sn.forEach((x) => { by[x.cid] = x; });
    const wk = await DBq.prepare("SELECT COUNT(*) AS n FROM gprog g JOIN users u ON u.id = g.uid WHERE u.role = 'client' AND g.seen = 1 AND g.at > ?1").bind(now - 7 * DAY).first();
    const today = madridDay();
    return json({ vid: !!env.TV, part: G_PART, vmax: G_VMAX, today, cats, les, seenWeek: (wk && wk.n) || 0,
      members: mem.map((x) => { const s = by[x.id] || {}; const ct = parse(x.contact, {}) || {}; return { id: x.id, name: x.name, who: ct.name || "", email: x.email || "", until: x.until === null || x.until === undefined ? null : x.until, on: x.until !== null && x.until !== undefined && (x.until === "" || x.until >= today), since: x.since || 0, first: x.first || 0, last: x.last || 0, seen: s.seen || 0, done: s.done || 0, at: s.at || 0 }; }) });
  }
  if (q[1] === "acc" && G_CID.test(q[2] || "") && m === "POST") {
    const c = await DBq.prepare("SELECT id FROM clients WHERE id = ?1").bind(q[2]).first(); if (!c) return bad("missing", 404);
    const b = await body(req) || {};
    if (b.until === null) { await DBq.prepare("DELETE FROM gacc WHERE cid = ?1").bind(q[2]).run(); return json({ ok: true }); }
    const u = typeof b.until === "string" ? b.until : "";
    if (u && !/^\d{4}-\d{2}-\d{2}$/.test(u)) return bad("date");
    await DBq.prepare("INSERT INTO gacc (cid, until, since) VALUES (?1, ?2, ?3) ON CONFLICT(cid) DO UPDATE SET until = excluded.until").bind(q[2], u, now).run();
    return json({ ok: true });
  }
  if (q[1] === "cat" && G_CAT.test(q[2] || "") && m === "POST") {
    const b = await body(req) || {}, name = str(b.name, 80), descr = str(b.descr, 300);
    if (!name) return bad("name");
    const ex = await DBq.prepare("SELECT id FROM gcat WHERE id = ?1").bind(q[2]).first();
    if (ex) await DBq.prepare("UPDATE gcat SET name = ?2, descr = ?3 WHERE id = ?1").bind(q[2], name, descr).run();
    else { const mx = await DBq.prepare("SELECT COALESCE(MAX(n), 0) AS n FROM gcat").first(); await DBq.prepare("INSERT INTO gcat (id, n, name, descr) VALUES (?1, ?2, ?3, ?4)").bind(q[2], mx.n + 1, name, descr).run(); }
    return json({ ok: true });
  }
  if (q[1] !== "les") return bad("missing", 404);
  const fields = async (b, cur) => {
    const o = {};
    if (b.cat !== undefined) { const c = await DBq.prepare("SELECT id FROM gcat WHERE id = ?1").bind(String(b.cat)).first(); if (!c) return null; o.cat = c.id; }
    if (b.title !== undefined) { o.title = str(b.title, 160); if (!o.title) return null; }
    if (b.descr !== undefined) o.descr = str(b.descr, 3000);
    if (b.task !== undefined) o.task = str(b.task, 1500);
    if (b.links !== undefined) o.links = JSON.stringify((Array.isArray(b.links) ? b.links : []).map((x) => ({ t: str(x && x.t, 120), u: str(x && x.u, 500) })).filter((x) => x.t && okUrl(x.u)).slice(0, 12));
    if (b.n !== undefined) o.n = Math.max(1, Math.min(999, Math.floor(Number(b.n) || 1)));
    if (b.pub !== undefined) o.pub = b.pub ? 1 : 0;
    return o;
  };
  if (!q[2] && m === "POST") {
    const b = await body(req) || {}; const o = await fields(Object.assign({ title: "" }, b));
    if (!o || !o.cat || !o.title) return bad("body");
    if (!o.n) { const mx = await DBq.prepare("SELECT COALESCE(MAX(n), 0) AS n FROM gles WHERE cat = ?1").bind(o.cat).first(); o.n = mx.n + 1; }
    const id = rid("g_");
    await DBq.prepare("INSERT INTO gles (id, cat, n, title, descr, task, links, pub, created, updated) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?9)")
      .bind(id, o.cat, o.n, o.title, o.descr || "", o.task || "", o.links || "[]", o.pub === undefined ? 1 : o.pub, now).run();
    return json({ ok: true, id });
  }
  if (!G_ID.test(q[2] || "")) return bad("missing", 404);
  const r = await DBq.prepare("SELECT * FROM gles WHERE id = ?1").bind(q[2]).first(); if (!r) return bad("missing", 404);
  if (!q[3] && m === "GET") return json({ les: gLes(r, true) });
  if (!q[3] && m === "POST") {
    const b = await body(req) || {}; const o = await fields(b, r); if (!o) return bad("body");
    const ks = Object.keys(o); if (!ks.length) return json({ ok: true });
    await DBq.prepare("UPDATE gles SET " + ks.map((k, i) => k + " = ?" + (i + 2)).join(", ") + ", updated = ?" + (ks.length + 2) + " WHERE id = ?1").bind(r.id, ...ks.map((k) => o[k]), now).run();
    return json({ ok: true });
  }
  if (!q[3] && m === "DELETE") {
    if (env.TV) { try { if (r.vk) await env.TV.delete(r.vk); if (r.poster) await env.TV.delete("growth/" + r.id + "/poster.jpg"); if (r.up && r.upk) await env.TV.resumeMultipartUpload(r.upk, r.up).abort(); } catch (e) {} }
    await DBq.batch([DBq.prepare("DELETE FROM gprog WHERE lid = ?1").bind(r.id), DBq.prepare("DELETE FROM gles WHERE id = ?1").bind(r.id)]);
    return json({ ok: true });
  }
  if (!env.TV) return bad("novid", 503);
  if (q[3] === "vp" && m === "PUT") {   // one part of the video, straight to R2
    const n = Number(new URL(req.url).searchParams.get("n"));
    if (!r.up || !r.upk || !Number.isInteger(n) || n < 1 || n > Math.ceil(r.upsize / G_PART)) return bad("part", 400);
    const len = Number(req.headers.get("content-length") || 0); if (!len || len > G_PART) return bad("big", 413);
    try { const part = await env.TV.resumeMultipartUpload(r.upk, r.up).uploadPart(n, req.body); return json({ ok: true, n, etag: part.etag }); }
    catch (e) { return bad("part", 502); }
  }
  if (q[3] === "poster" && m === "PUT") {
    const len = Number(req.headers.get("content-length") || 0); if (len > G_PMAX) return bad("big", 413);
    const buf = new Uint8Array(await req.arrayBuffer());
    if (buf.length > G_PMAX || !(buf.length > 3 && buf[0] === 0xff && buf[1] === 0xd8 && buf[2] === 0xff)) return bad("type", 415);
    await env.TV.put("growth/" + r.id + "/poster.jpg", buf, { httpMetadata: { contentType: "image/jpeg" } });
    await DBq.prepare("UPDATE gles SET poster = ?2, updated = ?2 WHERE id = ?1").bind(r.id, now).run();
    return json({ ok: true, poster: now });
  }
  if (q[3] === "v" && m === "POST") {
    const b = await body(req, 60000) || {};
    if (b.a === "start") {
      const size = Math.floor(Number(b.size) || 0), type = (str(b.type, 80).toLowerCase().split(";")[0] || "video/mp4").trim();
      if (size < 20000) return bad("small", 400);
      if (size > G_VMAX) return bad("big", 413);
      if (!/^video\/(mp4|quicktime|webm|x-m4v)$/.test(type)) return bad("type", 415);
      if (r.up && r.upk) { try { await env.TV.resumeMultipartUpload(r.upk, r.up).abort(); } catch (e) {} }
      const ext = type === "video/quicktime" ? "mov" : type === "video/webm" ? "webm" : type === "video/x-m4v" ? "m4v" : "mp4";
      const k = "growth/" + r.id + "/" + (rid("") + rid("")).slice(0, 16) + "." + ext;
      let mu; try { mu = await env.TV.createMultipartUpload(k, { httpMetadata: { contentType: type } }); } catch (e) { return bad("novid", 503); }
      await DBq.prepare("UPDATE gles SET up = ?2, upk = ?3, upsize = ?4 WHERE id = ?1").bind(r.id, mu.uploadId, k, size).run();
      return json({ ok: true, ps: G_PART, parts: Math.ceil(size / G_PART) });
    }
    if (b.a === "done") {
      if (!r.up || !r.upk) return bad("missing", 404);
      const parts = (Array.isArray(b.parts) ? b.parts : []).map((x) => ({ partNumber: Math.floor(Number(x && x.n)), etag: str(x && x.etag, 200) })).filter((x) => x.partNumber >= 1 && x.etag).sort((x, y) => x.partNumber - y.partNumber);
      if (parts.length !== Math.ceil(r.upsize / G_PART) || parts.some((x, i) => x.partNumber !== i + 1)) return bad("parts", 400);
      let obj; try { obj = await env.TV.resumeMultipartUpload(r.upk, r.up).complete(parts); } catch (e) { return bad("parts", 400); }
      if (r.vk && r.vk !== r.upk) { try { await env.TV.delete(r.vk); } catch (e) {} }
      const dur = Math.max(0, Math.min(86400, Math.round(Number(b.dur) || 0))), vw = Math.max(0, Math.min(8000, Math.floor(Number(b.w) || 0))), vh = Math.max(0, Math.min(8000, Math.floor(Number(b.h) || 0)));
      const type = r.upk.endsWith(".mov") ? "video/quicktime" : r.upk.endsWith(".webm") ? "video/webm" : "video/mp4";
      await DBq.prepare("UPDATE gles SET vk = ?2, vtype = ?3, vsize = ?4, dur = ?5, vw = ?6, vh = ?7, up = NULL, upk = NULL, upsize = 0, updated = ?8 WHERE id = ?1")
        .bind(r.id, r.upk, type, (obj && obj.size) || r.upsize, dur, vw, vh, now).run();
      return json({ ok: true });
    }
    if (b.a === "abort") {
      if (r.up && r.upk) { try { await env.TV.resumeMultipartUpload(r.upk, r.up).abort(); } catch (e) {} }
      await DBq.prepare("UPDATE gles SET up = NULL, upk = NULL, upsize = 0 WHERE id = ?1").bind(r.id).run();
      return json({ ok: true });
    }
    if (b.a === "del") {
      try { if (r.vk) await env.TV.delete(r.vk); if (r.poster) await env.TV.delete("growth/" + r.id + "/poster.jpg"); } catch (e) {}
      await DBq.prepare("UPDATE gles SET vk = NULL, vtype = NULL, vsize = 0, dur = 0, vw = 0, vh = 0, poster = 0, updated = ?2 WHERE id = ?1").bind(r.id, now).run();
      return json({ ok: true });
    }
  }
  return bad("missing", 404);
}
const G_CID = /^c_[A-Za-z0-9_-]{6,20}$/;
