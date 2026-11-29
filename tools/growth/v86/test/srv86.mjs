// Servidor de prueba de la v86 (Growth): el Worker entero (su fetch) sobre node:sqlite y un R2 de mentira.
// Antes: cp <worker v86> w86mod.mjs && echo "export { DDL, MIGR, growthPublic, growthApi, gReady, kdf, ITER };" >> w86mod.mjs
// Sesiones de prueba: cookie s404dev=<token> (admin: TA, cliente con acceso: TC, cliente sin acceso: TD). Usuario de prueba para entrar: ana@ejemplo.com / clave-de-prueba-123
import http from 'node:http';
import crypto from 'node:crypto';
import { makeD1 } from './d1shim.mjs';
import { makeR2 } from './r2mock.mjs';
const W = await import('./w86mod.mjs');
const PORT = Number(process.env.PORT || 8786), ORIGIN = 'http://localhost:' + PORT;
export const env = { DB: makeD1(), TV: makeR2(), DEV: ORIGIN };
for (const s of W.DDL) env.DB._db.exec(s);
for (const q of W.MIGR) { try { env.DB._db.exec(q); } catch (e) {} }
const sha = (t) => crypto.createHash('sha256').update(t).digest('base64url');
export const TOK = { TA: 'tokadmin_aaaaaaaaaaaaaaaaaaaaaaaaaaaa', TC: 'tokclient_cccccccccccccccccccccccccccc', TD: 'tokclient_dddddddddddddddddddddddddddd' };
const now = Date.now(), db = env.DB._db;
db.prepare("INSERT INTO clients (id, name, lang, created, contact) VALUES ('c_kissof01', 'Kiss of Life', 'es', ?, ?)").run(now, JSON.stringify({ name: 'Ana Pérez' }));
db.prepare("INSERT INTO clients (id, name, lang, created, contact) VALUES ('c_quelo002', 'Qué Locura', 'es', ?, ?)").run(now - 1000, JSON.stringify({ name: 'Marta' }));
db.prepare("INSERT INTO clients (id, name, lang, created) VALUES ('c_sinusr03', 'Udalaitz', 'es', ?)").run(now - 2000);
const salt = 'AAAAAAAAAAAAAAAAAAAAAA', hash = await W.kdf('clave-de-prueba-123', salt, W.ITER);
const U = (id, email, role, cid) => db.prepare("INSERT INTO users (id, email, role, client_id, salt, hash, iter, created) VALUES (?, ?, ?, ?, ?, ?, ?, ?)").run(id, email, role, cid, salt, hash, W.ITER, now);
U('u_adm', 'chris@404growth.com', 'admin', null); U('u_ana', 'ana@ejemplo.com', 'client', 'c_kissof01'); U('u_mar', 'marta@ejemplo.com', 'client', 'c_quelo002');
const S = (t, uid) => db.prepare("INSERT INTO sessions (h, uid, created, expires) VALUES (?, ?, ?, ?)").run(sha(t), uid, now, now + 864e5);
S(TOK.TA, 'u_adm'); S(TOK.TC, 'u_ana'); S(TOK.TD, 'u_mar');
export async function call(path, o = {}) {
  const h = Object.assign({}, o.headers || {});
  if (o.tok) h.cookie = 's404dev=' + o.tok;
  if (o.method && o.method !== 'GET' && !o.noOrigin) { h.origin = ORIGIN; h['x-404'] = '1'; }
  if (o.json !== undefined) { h['content-type'] = 'application/json'; o.body = JSON.stringify(o.json); }
  return W.default.fetch(new Request(ORIGIN + path, { method: o.method || 'GET', headers: h, body: o.body }), env, { waitUntil() {} });
}
if (process.env.SERVE === '1') {
  http.createServer(async (q, s) => {
    const chunks = []; for await (const c of q) chunks.push(c); const buf = Buffer.concat(chunks);
    if (process.env.GROWTH_HTML && /^\/growth\/?(\?|$)/.test(q.url)) { s.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }); s.end((await import('node:fs')).readFileSync(process.env.GROWTH_HTML)); return; }   // para revisar growth.html sin volver a parchear el worker
    const hd = Object.assign({}, q.headers, { 'cf-connecting-ip': '9.9.9.9' });
    const r = await W.default.fetch(new Request(ORIGIN + q.url, { method: q.method, headers: hd, body: ['GET', 'HEAD'].includes(q.method) ? undefined : buf }), env, { waitUntil() {} });
    const h = {}; r.headers.forEach((v, k) => { if (k !== 'strict-transport-security') h[k] = v; }); s.writeHead(r.status, h); s.end(Buffer.from(await r.arrayBuffer()));
  }).listen(PORT, () => console.log('ok', PORT));
}
