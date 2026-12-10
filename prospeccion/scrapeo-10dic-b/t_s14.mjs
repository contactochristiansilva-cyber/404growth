// 10/12 tarde: SEED14 (seed_20261216), scrapeo con WhatsApp comprobado y nichos nuevos.
// uso: node t_s14.mjs <número de tiendas> (desde una carpeta con d1shim.mjs y w14mod.mjs = copia del worker con export {…})
import { makeD1 } from './d1shim.mjs';
import * as W from './w14mod.mjs';
const N = +process.argv[2];
const { seedOnce, DDL, SEED14, SEED14_KEY, LEAD_DEL } = W;
let ok = 0, ko = 0; const t = (c, m) => { if (c) ok++; else { ko++; console.log('FALLO:', m); } };
const K = ['', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13'];
const keys = K.map(k => W['SEED' + k + '_KEY']);
const old = K.flatMap(k => W['SEED' + k]);
const norm = (u) => (u || '').toLowerCase().replace(/\/+$/, '');
t(SEED14_KEY === 'seed_20261216', 'clave');
t(SEED14.length === N && new Set(SEED14.map(x => x[0])).size === N, N + ' sin repetir');
const ids = new Set(old.map(x => x[0])); t(SEED14.every(x => !ids.has(x[0]) && !LEAD_DEL.includes(x[0])), 'ids nuevos');
const igs = new Set(old.map(x => norm(x[1].instagram))); const d1 = SEED14.filter(x => igs.has(norm(x[1].instagram))).map(x => x[0]); t(!d1.length, 'IG repetido ' + d1);
const phs = new Set(old.flatMap(x => [x[1].phone, x[1].whatsapp]).filter(Boolean)); const d2 = SEED14.filter(x => phs.has(x[1].phone)).map(x => x[0]); t(!d2.length, 'tel repetido ' + d2);
const o = SEED14.map(x => x[1]);
t(o.every(x => x.whatsapp && x.waOk === true && x.phone === x.whatsapp), 'todas con WhatsApp comprobado');
t(o.every(x => x.igFollowers >= (['suplementos', 'cosmetica'].includes(x.niche) ? 2000 : 5000)), 'seguidores mínimos');
t(o.every((x, i) => x.order === 7001 + i), 'order 7001…');
t(o.every(x => ['2026-12-16', '2026-12-17'].includes(x.lotDay)), 'días 16 y 17');
t(o.every(x => !x.slug && !x.pageUrl), 'sin propuesta');
const env = { DB: makeD1(), SEED_LOCAL: 1 }; for (const s of DDL) env.DB._db.exec(s); const db = env.DB._db;
for (const k of keys) db.prepare("INSERT INTO meta (k, v) VALUES (?, '1')").run(k);
db.prepare("INSERT INTO meta (k, v) VALUES ('crm_rev', '9')").run();
await seedOnce(env); const n = db.prepare("SELECT COUNT(*) c FROM docs WHERE coll='leads'").get().c;
t(n === N, 'entran todas: ' + n); t(db.prepare("SELECT v FROM meta WHERE k='crm_rev'").get().v === '10', 'sube crm_rev');
await seedOnce(env); t(db.prepare("SELECT COUNT(*) c FROM docs WHERE coll='leads'").get().c === N, 'una sola vez');
console.log(ok, 'bien,', ko, 'mal');
