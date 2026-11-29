// 29/11: SEED11 (seed_20261129), las 34 tiendas del scrapeo del 29/11 (lote 49).
// uso: node t_s49.mjs (desde una carpeta con d1shim.mjs y w49mod.mjs = copia del worker con export {…})
import { makeD1 } from './d1shim.mjs';
import * as W from './w49mod.mjs';
const { seedOnce, DDL, SEED11, SEED11_KEY, LEAD_DEL } = W;
let ok = 0, ko = 0; const t = (c, m) => { if (c) ok++; else { ko++; console.log('FALLO:', m); } };
const keys = ['SEED_KEY','SEED2_KEY','SEED3_KEY','SEED4_KEY','SEED5_KEY','SEED6_KEY','SEED7_KEY','SEED8_KEY','SEED9_KEY','SEED10_KEY'].map(k => W[k]);
const old = ['SEED','SEED2','SEED3','SEED4','SEED5','SEED6','SEED7','SEED8','SEED9','SEED10'].flatMap(k => W[k]);
const norm = (u) => (u || '').toLowerCase().replace(/\/+$/, '');
t(SEED11_KEY === 'seed_20261129', 'clave');
t(SEED11.length === 34 && new Set(SEED11.map(x => x[0])).size === 34, '34 sin repetir');
const ids = new Set(old.map(x => x[0])); t(SEED11.every(x => !ids.has(x[0]) && !LEAD_DEL.includes(x[0])), 'ids nuevos');
const igs = new Set(old.map(x => norm(x[1].instagram))); const d1 = SEED11.filter(x => igs.has(norm(x[1].instagram))).map(x => x[0]); t(!d1.length, 'IG repetido ' + d1);
const phs = new Set(old.map(x => x[1].phone).filter(Boolean)); const d2 = SEED11.filter(x => x[1].phone && phs.has(x[1].phone)).map(x => x[0]); t(!d2.length, 'tel repetido ' + d2);
t(SEED11.every(x => x[1].pageUrl === `https://404growth.com/p/${x[1].slug}/`), 'todas con propuesta');
t(SEED11.every(x => ['2026-12-01','2026-12-02'].includes(x[1].lotDay)), 'días');
const env = { DB: makeD1(), SEED_LOCAL: 1 }; for (const s of DDL) env.DB._db.exec(s); const db = env.DB._db;
for (const k of keys) db.prepare("INSERT INTO meta (k, v) VALUES (?, '1')").run(k);
db.prepare("INSERT INTO meta (k, v) VALUES ('crm_rev', '9')").run();
await seedOnce(env); const n = db.prepare("SELECT COUNT(*) c FROM docs WHERE coll='leads'").get().c;
t(n === 34, 'entran las 34: ' + n); t(db.prepare("SELECT v FROM meta WHERE k='crm_rev'").get().v === '10', 'sube crm_rev');
await seedOnce(env); t(db.prepare("SELECT COUNT(*) c FROM docs WHERE coll='leads'").get().c === 34, 'una sola vez');
console.log(ok, 'bien,', ko, 'mal');
