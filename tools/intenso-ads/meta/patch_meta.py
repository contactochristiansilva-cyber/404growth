#!/usr/bin/env python3
"""Admin · brief «intenso-meta» (5/12/2026): la landing de acceso a Meta de Intenso (404growth.com/brief/intenso-meta/?k=…).
Uso: patch_meta.py <worker.js> <brief_q.json> <salida>
- Añade sus preguntas a BRIEF_Q y su fila a BRIEF_SEED, con la clave fija de pasos.json (así el enlace se conoce antes de subir).
- Briefs con "live": avisos al móvil en directo: al abrir la guía (como mucho cada 20 min), al entrar en cada paso
  (primera vez, {a:'open', s}) y al completar cada paso. Cada aviso con su propia etiqueta, para que no se pisen."""
import json, os, sys
src, qf, out = sys.argv[1:4]
s = open(src, encoding='utf-8').read()
H = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(H, 'pasos.json'), encoding='utf-8'))
Q = json.load(open(qf, encoding='utf-8'))
assert '"intenso-meta"' not in s, 'ya está'


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


# 1 · las preguntas
i = s.index('const BRIEF_Q = '); j = s.index('\n', i); line = s[i:j]
body = line[len('const BRIEF_Q = '):].rstrip(';')
q = json.loads(body); q[Q['id']] = Q
s = s[:i] + 'const BRIEF_Q = ' + json.dumps(q, ensure_ascii=False, separators=(',', ':')) + ';' + s[j:]
# 2 · la fila, con su clave
rep('{ id: "fap-miami", name: "EFAP Miami · Preguntas del Open Day" }];',
    '{ id: "fap-miami", name: "EFAP Miami · Preguntas del Open Day" }, { id: "intenso-meta", name: "Intenso · Acceso a Meta Business", k: "%s" }];' % P['k'])
rep('.bind(b.id, b.name, (rid("") + rid("")).slice(0, 24), now)', '.bind(b.id, b.name, b.k || (rid("") + rid("")).slice(0, 24), now)')
# 3 · avisos con etiqueta propia
rep('async function briefPush(env, r, title, body) { try { await pushAll(env, { title, body, tag: "brief-" + r.id, url: "/admin#briefs" }); } catch (e) {} }',
    'async function briefPush(env, r, title, body, tag) { try { await pushAll(env, { title, body, tag: tag || ("brief-" + r.id), url: "/admin#briefs" }); } catch (e) {} }')
# 4 · abrir la guía o un paso
rep('  if (b.a === "rmfile") {',
    '''  if (b.a === "open") {   // briefs en directo: abre la guía o entra en un paso
    const L = BRIEF_Q[r.id]; if (!L || !L.live) return json({ ok: true }, 200, H);
    const d = parse(r.data, {}) || {}, sid = String(b.s || ""), who = d.quien ? " (" + str(d.quien, 60) + ")" : "";
    if (sid === "page") {
      if (!d._page || now - d._page > 20 * 60000) {
        await DBq.prepare("UPDATE brief SET data = json_patch(data, ?2) WHERE id = ?1").bind(r.id, JSON.stringify({ _page: now })).run();
        later(briefPush(env, r, r.name, "Han abierto la guía" + who + ". Lo ves en directo en Briefs.", "brief-" + r.id + "-page-" + now));
      }
      return json({ ok: true }, 200, H);
    }
    const sec = (L.sections || []).find((x) => x.id === sid); if (!sec) return bad("body");
    if (!d["o_" + sid]) {
      await DBq.prepare("UPDATE brief SET data = json_patch(data, ?2), upd = ?3 WHERE id = ?1").bind(r.id, JSON.stringify({ ["o_" + sid]: now }), now).run();
      later(briefPush(env, r, r.name, "Ha entrado en el paso " + sec.t + who + ".", "brief-" + r.id + "-o-" + sid));
    }
    return json({ ok: true }, 200, H);
  }
  if (b.a === "rmfile") {''')
# 5 · un paso completo
rep('  if (n) later(started(r));',
    '''  if (n) later(started(r));
  if (n && BRIEF_Q[r.id] && BRIEF_Q[r.id].live) {   // briefs en directo: aviso por cada paso que se completa
    const d0 = parse(r.data, {}) || {}, d1 = Object.assign({}, d0);
    for (const [key, v] of Object.entries(patch)) { if (v === null) delete d1[key]; else d1[key] = v; }
    const full = (d, sec) => (sec.q || []).every((x) => d[x.id] !== undefined && d[x.id] !== null && String(d[x.id]).trim() !== "");
    for (const sec of BRIEF_Q[r.id].sections || []) {
      if (!/^p\\d/.test(sec.id) || full(d0, sec) || !full(d1, sec)) continue;
      later(briefPush(env, r, r.name, "Paso hecho: " + sec.t + (d1.quien ? " (" + str(d1.quien, 60) + ")" : "") + ".", "brief-" + r.id + "-d-" + sec.id));
    }
  }''')
# 6 · el aviso final, más claro en los briefs en directo
rep('    later(briefPush(env, r, "Brief enviado · " + r.name, c.n + " de " + c.tot',
    '    if (BRIEF_Q[r.id] && BRIEF_Q[r.id].live) later(briefPush(env, r, "¡Terminado! · " + r.name, c.n + " de " + c.tot + " comprobaciones hechas. Te escriben por WhatsApp: ya puedes aceptar el acceso.", "brief-" + r.id + "-fin"));\n    else later(briefPush(env, r, "Brief enviado · " + r.name, c.n + " de " + c.tot')
open(out, 'w', encoding='utf-8').write(s)
print('ok', len(s))
