/* Prueba de patch_b2b.mjs. node t_b2b.mjs <worker parcheado> <d1shim.mjs>: reserva B2B, reserva normal, recordatorios, cambio de hora y no asistió. */
import fs from 'fs'; import path from 'path'; import { pathToFileURL } from 'url';
let s = fs.readFileSync(process.argv[2], 'utf8'); const tmp = path.resolve('t_b2b_mod.mjs');
s = s.replace(/^async function gTok\(/m, 'async function gTok(){return "t"}\nasync function gTok_(').replace(/^async function gApi\(/m, 'async function gApi(t,p,o){return globalThis.__g(p,o)}\nasync function gApi_(').replace(/^async function pushAll\(/m, 'async function pushAll(e,m){globalThis.__p.push(m)}\nasync function pushAll_(');
fs.writeFileSync(tmp, s + '\nexport { vslBook, callCron, noShowMail, rsPost, gbSlots, rsTok, DDL, getMeta, setMeta, v48Ready };');
const { makeD1 } = await import(pathToFileURL(path.resolve(process.argv[3]))); const M = await import(pathToFileURL(tmp));
let ok = 0, bad = 0; const t = (c, m) => { if (c) ok++; else { bad++; console.log('FALLO: ' + m); } };
const env = { DB: makeD1(), APP_KEY: 'x', SECRET: 'x' }; for (const q of M.DDL) env.DB._db.exec(q); try { await M.v48Ready(env); } catch (e) { console.log(e.message); }
const G = [], MAIL = []; globalThis.__p = []; globalThis.__g = (p, o) => { const b = o && o.body ? JSON.parse(o.body) : null; if (/freeBusy/.test(p)) return { calendars: { primary: { busy: [] } } }; G.push([o && o.method, p, b]); return { id: 'g' + G.length, hangoutLink: 'https://meet.google.com/abc', htmlLink: 'h', updated: 'u' }; };
globalThis.fetch = async (u, o) => { MAIL.push(JSON.parse(o.body)); return new Response('{}', { status: 200 }); };
await M.setMeta(env, 'nl_key', 'clave');
const req = { headers: new Headers({ 'cf-connecting-ip': '1.2.3.4' }) };
const sl = await M.gbSlots(env, true); const T = /tienda|8 vídeos|metodo|TPV|catálogo de/i;
const book = async (x) => { const r = await M.vslBook(req, env, Object.assign({ name: 'Ana Ruiz', email: 'ana@example.com', phone: '600123456', biz: 'Termalde', sec: 'otro' }, x), ''); return [r.status, await r.json()]; };
let [st, j] = await book({ start: sl[8], p: 'termalde-b2b', b2b: 1, bud: '' });
t(st === 200 && j.ok && j.met === '', 'reserva B2B hecha y sin /metodo ' + st + JSON.stringify(j).slice(0, 200));
let ev = G.at(-1)[2]; t(!T.test(ev.description) && /404growth\.com\/b2b\/termalde\//.test(ev.description) && /l\/r\//.test(ev.description), 'invitación: ' + ev.description);
t(!T.test(decodeURIComponent(j.gcal)), 'enlace de Google Calendar sin tiendas');
let m = MAIL.at(-1); t(m && !T.test(m.html) && !T.test(m.text) && /programa de gestión/.test(m.html), 'correo de confirmación sin tiendas: ' + ((m && (m.html.match(T) || m.text.match(T))) || ''));
t(/propuesta B2B/.test(__p.at(-1).body), 'aviso al móvil: ' + __p.at(-1).body);
const db = env.DB._db, L = db.prepare('SELECT * FROM ll WHERE id = ?').get(j.id); t(JSON.parse(L.ans).b2b === 1 && JSON.parse(L.ans).p === 'termalde-b2b', 'el lead guarda b2b');
const cal = db.prepare('SELECT notes FROM cal ORDER BY rowid DESC').get(); t(/Plataforma de pedidos B2B/.test(cal.notes) && !/Inversión|Tienda:/.test(cal.notes), 'notas internas ' + cal.notes);
// recordatorios
db.prepare('UPDATE ll SET start = ?, bk_at = 1, ts = 1 WHERE id = ?').run(Date.now() + 20 * 3600000, j.id); await M.callCron(env).catch((e) => console.log('cron', e.message)); m = MAIL.at(-1);
t(/Mañana hablamos/.test(m.subject) && !T.test(m.html) && !T.test(m.text) && /b2b\/termalde/.test(m.html), '24 h ' + m.subject + (m.html.match(T) || ''));
db.prepare('UPDATE ll SET start = ? WHERE id = ?').run(Date.now() + 40 * 60000, j.id); await M.callCron(env).catch(() => 0); m = MAIL.at(-1); t(/1 hora/.test(m.subject) && !T.test(m.html), '1 h');
const v = j.id + '.' + await M.rsTok(env, j.id); const sl2 = await M.gbSlots(env, true); const r2 = await (await M.rsPost(req, env, { v, start: sl2[20] })).json(); m = MAIL.at(-1); t(r2.ok && /Nueva hora/.test(m.subject) && !T.test(m.html), 'cambio de hora ' + JSON.stringify(r2).slice(0, 90));
await M.noShowMail(env, j.id); m = MAIL.at(-1); t(/Te esperé/.test(m.subject) && !T.test(m.html) && /b2b\/termalde\/#agenda/.test(m.html), 'no vino');
// una reserva normal no cambia
[st, j] = await book({ start: sl2[30], p: 'lanas-paloma', bud: '' }); m = MAIL.at(-1); t(st === 200 && /metodo\?c=/.test(j.met) && /8 vídeos/.test(m.html) && /Tu tienda online en 15 días/.test(decodeURIComponent(j.gcal)) && /8 vídeos cortos/.test(G.at(-1)[2].description), 'la reserva de una tienda sigue igual');
[st, j] = await book({ start: sl2[40], p: 'termalde-b2b', b2b: 1, dry: 1 }); t(j.dry === true, 'prueba interna');
fs.writeFileSync(tmp, ''); console.log(ok + ' bien, ' + bad + ' mal'); process.exit(bad ? 1 : 0);
