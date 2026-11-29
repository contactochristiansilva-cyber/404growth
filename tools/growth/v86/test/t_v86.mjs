// v86 · Growth: la API de la plataforma y la del admin. node t_v86.mjs
import { env, TOK, call } from './srv86.mjs';
let ok = 0, bad = 0; const eq = (a, b, m) => { if (JSON.stringify(a) === JSON.stringify(b)) ok++; else { bad++; console.log('FALLA', m, JSON.stringify(a), JSON.stringify(b)); } };
const J = async (r) => ({ s: r.status, j: await r.json().catch(() => null) });
const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Madrid' }).format(new Date());
const add = (n) => { const t = new Date(today + 'T12:00:00'); t.setDate(t.getDate() + n); return t.toISOString().slice(0, 10); };
let r = await call('/growth'); eq(r.status, 200, 'la página'); eq(/media-src 'self'/.test(r.headers.get('content-security-policy')), true, 'CSP con vídeo'); eq((await r.text()).includes('Entra en Growth'), true, 'la página trae el formulario');
r = await J(await call('/growth/api/me')); eq(r.j.state, 'login', 'sin sesión pide entrar'); eq(!!r.j.wa, true, 'con el WhatsApp de Chris');
r = await J(await call('/growth/api/me', { tok: TOK.TC })); eq(r.j.state, 'off', 'cliente sin acceso'); eq(r.j.name, 'Ana', 'su nombre de pila');
r = await J(await call('/growth/api/p', { tok: TOK.TC, method: 'POST', json: { id: 'g_xxxxxxxxxxxx', pct: 10 } })); eq(r.s, 403, 'sin acceso no guarda progreso');
r = await J(await call('/admin/api/growth', { tok: TOK.TC })); eq(r.s, 401, 'un cliente no entra en la API del admin');
r = await J(await call('/admin/api/growth', { tok: TOK.TA })); const A = r.j;
eq(A.cats.length, 15, '15 categorías'); eq(A.cats.map((c) => c.name).slice(0, 5), ['Primeros pasos', 'Branding', 'Posicionamiento en el mercado', 'Tráfico orgánico', 'Paid media'], 'nombres tal cual');
eq(A.les.length, 79, '79 vídeos planificados'); eq(A.les.filter((l) => l.has).length, 0, 'ninguno con vídeo aún'); eq(A.members.length, 3, 'los 3 clientes');
eq(A.members.find((m) => m.id === 'c_sinusr03').email, '', 'sin usuario del portal');
r = await J(await call('/admin/api/growth/acc/c_kissof01', { tok: TOK.TA, method: 'POST', json: { until: add(90) } })); eq(r.j.ok, true, 'dar 90 días');
r = await J(await call('/admin/api/growth/acc/c_kissof01', { tok: TOK.TA, method: 'POST', noOrigin: true, json: { until: '' } })); eq(r.s, 403, 'sin origen no cambia nada');
r = await J(await call('/growth/api/me', { tok: TOK.TC })); eq(r.j.state, 'ok', 'con acceso'); eq(r.j.cats.length, 15, 've las categorías'); eq(r.j.les.length, 79, 've los vídeos'); eq(r.j.until, add(90), 'hasta cuándo');
eq(!!env.DB._db.prepare("SELECT first FROM gacc WHERE cid = 'c_kissof01'").get().first, true, 'se apunta su primera entrada');
r = await J(await call('/growth/api/me', { tok: TOK.TA })); eq([r.j.state, r.j.admin], ['ok', true], 'el admin lo ve todo');
// un vídeo: 20 MB en dos partes de 16 MiB + el resto
const L = A.les.find((l) => l.cat === 'branding' && l.n === 2), id = L.id, size = 20 * 1048576 + 12345, file = new Uint8Array(size); for (let i = 0; i < size; i++) file[i] = i % 251;
r = await J(await call('/admin/api/growth/les/' + id + '/v', { tok: TOK.TA, method: 'POST', json: { a: 'start', size, type: 'video/mp4' } })); eq([r.j.parts, r.j.ps], [2, 16 * 1048576], 'empieza en 2 partes');
r = await J(await call('/admin/api/growth/les/' + id + '/vp?n=3', { tok: TOK.TA, method: 'PUT', body: file.slice(0, 10) })); eq(r.s, 400, 'no acepta una parte de más');
const parts = [];
for (let n = 1; n <= 2; n++) { const b = file.slice((n - 1) * 16 * 1048576, Math.min(size, n * 16 * 1048576)); r = await J(await call('/admin/api/growth/les/' + id + '/vp?n=' + n, { tok: TOK.TA, method: 'PUT', body: b, headers: { 'content-length': String(b.length) } })); parts.push({ n, etag: r.j.etag }); }
r = await J(await call('/admin/api/growth/les/' + id + '/v', { tok: TOK.TA, method: 'POST', json: { a: 'done', parts: parts.slice(0, 1), dur: 300 } })); eq(r.s, 400, 'faltan partes');
r = await J(await call('/admin/api/growth/les/' + id + '/v', { tok: TOK.TA, method: 'POST', json: { a: 'done', parts, dur: 312.4, w: 1920, h: 1080 } })); eq(r.j.ok, true, 'vídeo terminado');
r = await J(await call('/admin/api/growth/les/' + id, { tok: TOK.TA })); eq([r.j.les.has, r.j.les.dur, r.j.les.vsize, r.j.les.vw], [true, 312, size, 1920], 'el vídeo queda en la ficha');
r = await call('/growth/api/v/' + id, { tok: TOK.TC, headers: { range: 'bytes=100-199' } }); const got = new Uint8Array(await r.arrayBuffer());
eq([r.status, r.headers.get('content-range'), got.length, got[0]], [206, 'bytes 100-199/' + size, 100, 100 % 251], 'el cliente lo ve por rangos');
r = await call('/growth/api/v/' + id, { tok: TOK.TD }); eq(r.status, 403, 'sin acceso no ve el vídeo');
r = await call('/growth/api/v/' + id); eq(r.status, 401, 'sin sesión no ve el vídeo');
const jpg = new Uint8Array([0xff, 0xd8, 0xff, 0xe0, 1, 2, 3, 4]);
r = await J(await call('/admin/api/growth/les/' + id + '/poster', { tok: TOK.TA, method: 'PUT', body: new Uint8Array([1, 2, 3, 4]) })); eq(r.s, 415, 'la portada tiene que ser JPEG');
r = await J(await call('/admin/api/growth/les/' + id + '/poster', { tok: TOK.TA, method: 'PUT', body: jpg })); eq(r.j.ok, true, 'portada');
r = await call('/growth/api/i/' + id, { tok: TOK.TC }); eq([r.status, r.headers.get('content-type')], [200, 'image/jpeg'], 'el cliente ve la portada');
// el progreso
const P = async (b) => (await J(await call('/growth/api/p', { tok: TOK.TC, method: 'POST', json: Object.assign({ id }, b) }))).j.prog;
eq(await P({ pos: 30, pct: 50 }), { pct: 50, pos: 30, seen: 0, done: 0 }, 'a medias');
eq(await P({ pos: 280, pct: 95 }), { pct: 95, pos: 280, seen: 1, done: 0 }, 'visto');
eq(await P({ pos: 5, pct: 20 }), { pct: 95, pos: 5, seen: 1, done: 0 }, 'volver a verlo no le quita el visto');
eq(await P({ done: true }), { pct: 95, pos: 5, seen: 1, done: 1 }, 'tarea hecha sin tocar la posición');
eq(await P({ done: false }), { pct: 95, pos: 5, seen: 1, done: 0 }, 'tarea desmarcada');
r = await J(await call('/growth/api/me', { tok: TOK.TC })); eq(r.j.prog[id].seen, 1, 'el progreso vuelve en me'); eq(r.j.les.find((l) => l.id === id).has, true, 'y el vídeo sale con vídeo');
r = await J(await call('/growth/api/me', { tok: TOK.TA })); eq(r.j.prog[id], undefined, 'el progreso es de cada persona');
// editar, crear, ocultar
r = await J(await call('/admin/api/growth/les/' + id, { tok: TOK.TA, method: 'POST', json: { title: 'Fotos de producto con el móvil', task: 'Haz 10 fotos de tu producto estrella.', links: [{ t: 'Plantilla', u: 'https://docs.google.com/x' }, { t: 'Mal', u: 'http://no.es' }, { t: 'Js', u: 'javascript:alert(1)' }] } }));
r = await J(await call('/admin/api/growth/les/' + id, { tok: TOK.TA })); eq([r.j.les.task, r.j.les.links.length], ['Haz 10 fotos de tu producto estrella.', 1], 'solo enlaces https');
r = await J(await call('/admin/api/growth/les', { tok: TOK.TA, method: 'POST', json: { cat: 'branding', title: 'Un vídeo nuevo', pub: false } })); const nid = r.j.id; eq(/^g_/.test(nid), true, 'crear');
r = await J(await call('/admin/api/growth/les', { tok: TOK.TA, method: 'POST', json: { cat: 'nada', title: 'x' } })); eq(r.s, 400, 'categoría que no existe');
r = await J(await call('/growth/api/me', { tok: TOK.TC })); eq(r.j.les.some((l) => l.id === nid), false, 'oculto no sale al cliente');
r = await J(await call('/growth/api/p', { tok: TOK.TC, method: 'POST', json: { id: nid, pct: 10 } })); eq(r.s, 404, 'ni guarda progreso');
r = await J(await call('/admin/api/growth', { tok: TOK.TA })); eq(r.j.les.find((l) => l.id === nid).n, 6, 'va el último de su categoría');
r = await J(await call('/admin/api/growth/cat/branding', { tok: TOK.TA, method: 'POST', json: { name: 'Branding y marca', descr: 'Que te reconozcan.' } }));
r = await J(await call('/growth/api/me', { tok: TOK.TC })); eq(r.j.cats[1].name, 'Branding y marca', 'categoría cambiada');
eq(r.j.les.find((l) => l.id === id).vsize, undefined, 'el cliente no ve datos internos');
// el admin ve el progreso de cada cliente
r = await J(await call('/admin/api/growth', { tok: TOK.TA })); const k = r.j.members.find((m) => m.id === 'c_kissof01'); eq([k.on, k.seen, k.until], [true, 1, add(90)], 'el admin ve cuántos ha visto'); eq(r.j.seenWeek, 1, 'vistos esta semana');
// el acceso caduca, sin límite, quitar
await call('/admin/api/growth/acc/c_kissof01', { tok: TOK.TA, method: 'POST', json: { until: add(-1) } });
r = await J(await call('/growth/api/me', { tok: TOK.TC })); eq([r.j.state, r.j.until], ['off', add(-1)], 'acceso caducado');
await call('/admin/api/growth/acc/c_kissof01', { tok: TOK.TA, method: 'POST', json: { until: '' } });
r = await J(await call('/growth/api/me', { tok: TOK.TC })); eq(r.j.state, 'ok', 'sin límite');
r = await J(await call('/admin/api/growth/acc/c_kissof01', { tok: TOK.TA, method: 'POST', json: { until: '27/2/2027' } })); eq(r.s, 400, 'fecha mal');
await call('/admin/api/growth/acc/c_kissof01', { tok: TOK.TA, method: 'POST', json: { until: null } });
r = await J(await call('/growth/api/me', { tok: TOK.TC })); eq(r.j.state, 'off', 'acceso quitado');
// quitar el vídeo y borrar
const vk = env.DB._db.prepare('SELECT vk FROM gles WHERE id = ?').get(id).vk; eq(env.TV.objs.has(vk), true, 'el vídeo está en R2');
r = await J(await call('/admin/api/growth/les/' + id + '/v', { tok: TOK.TA, method: 'POST', json: { a: 'del' } })); eq([env.TV.objs.has(vk), env.TV.objs.has('growth/' + id + '/poster.jpg')], [false, false], 'quitar el vídeo lo borra de R2');
r = await J(await call('/admin/api/growth/les/' + id, { tok: TOK.TA, method: 'DELETE' })); eq(env.DB._db.prepare('SELECT COUNT(*) n FROM gprog WHERE lid = ?').get(id).n, 0, 'borrar se lleva el progreso');
// entrar con usuario y contraseña desde /growth
r = await call('/growth/api/login', { method: 'POST', json: { email: 'ana@ejemplo.com', password: 'mal' } }); eq(r.status, 401, 'contraseña mal');
r = await call('/growth/api/login', { method: 'POST', json: { email: 'ana@ejemplo.com', password: 'clave-de-prueba-123' } }); eq([r.status, /s404dev=[A-Za-z0-9_-]{20,}; Path=\//.test(r.headers.get('set-cookie') || '')], [200, true], 'entrar desde /growth da la sesión de toda la web');
r = await call('/growth/otra'); eq([r.status, r.headers.get('location')], [302, '/growth'], 'otras rutas vuelven a /growth');
console.log(ok, 'bien', bad, 'mal'); process.exit(bad ? 1 : 0);
