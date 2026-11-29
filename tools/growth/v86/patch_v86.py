#!/usr/bin/env python3
"""v86 · Growth: la plataforma de vídeos de 404growth.com/growth.
Uso: patch_v86.py <worker.js> <salida> [wrangler.jsonc]
Mete growth_server.js (rutas /growth y /admin/api/growth*), la página PAGES.growth (growth.html), la sección «Growth» del admin
(grupo Clientes, vista vGrowth de growth_client.js), blob: en media-src (para sacar la portada del vídeo al subirlo) y, si se pasa
el wrangler.jsonc, las rutas 404growth.com/growth*."""
import json, os, re, sys
src, out = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
assert 'async function growthApi(' not in s, 'ya tiene la v86'
rd = lambda n: open(os.path.join(here, n), encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:90])
    s = s.replace(old, new)


# servidor
rep('async function quotesApi(req, env, p) {', rd('growth_server.js') + '\nasync function quotesApi(req, env, p) {')
rep('  if (p === "brief" || p.startsWith("brief/")) return briefApi(req, env, p);   // v78 · briefs',
    '  if (p === "brief" || p.startsWith("brief/")) return briefApi(req, env, p);   // v78 · briefs\n'
    '  if (p === "growth" || p.startsWith("growth/")) return growthApi(req, env, p);   // v86 · growth')
rep('  /* /admin */\n  if (path === "/admin" || path.startsWith("/admin/")) {',
    '  if (path === "/growth" || path.startsWith("/growth/")) return growthPublic(req, env, ctx, path === "/growth" ? "" : path.slice(8));   // v86: la plataforma de vídeos\n'
    '  /* /admin */\n  if (path === "/admin" || path.startsWith("/admin/")) {')
rep("media-src 'self' https://media.404growth.com", "media-src 'self' blob: https://media.404growth.com")

# la barra lateral y el menú de secciones (SHELL_JS)
lines = s.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith('const SHELL_JS = '))
L = lines[i]


def lrep(old, new):
    global L
    assert L.count(old) == 1, (L.count(old), old[:80])
    L = L.replace(old, new)


lrep("['accesos','Accesos','key','/admin#accesos']]],",
     "['accesos','Accesos','key','/admin#accesos'],['growth','Growth','play','/admin#growth']]],")
lrep("['accesos','Accesos','Contratos, enlaces y contraseñas','/admin#accesos','key','#FFFFFF','#ECE8DD','#3B3A2C']]],",
     "['accesos','Accesos','Contratos, enlaces y contraseñas','/admin#accesos','key','#FFFFFF','#ECE8DD','#3B3A2C'],['growth','Growth','Los vídeos para clientes','/admin#growth','play','#1F2B1C','#0B120A','#D4F27A']]],")
lrep("clock:'<circle cx=\\\"12\\\"",
     "play:'<rect x=\\\"3.5\\\" y=\\\"5\\\" width=\\\"17\\\" height=\\\"14\\\" rx=\\\"3\\\"/><path d=\\\"M10.5 9.5v5l4-2.5z\\\"/>',clock:'<circle cx=\\\"12\\\"")
lines[i] = L; s = '\n'.join(lines)

# las páginas: la de Growth y la sección del admin
i = s.index('const PAGES = '); j = s.index('\n', i); line = s[i:j]; pre = 'const PAGES = '; body = line[len(pre):]; semi = body.endswith(';')
pages = json.loads(body[:-1] if semi else body); a = pages['admin']


def arep(old, new, count=1):
    global a
    assert a.count(old) == count, (a.count(old), old[:90])
    a = a.replace(old, new)


arep("['accesos','Accesos'],", "['accesos','Accesos'],['growth','Growth'],")
arep("accesos:vKit,", "accesos:vKit,growth:vGrowth,")
arep("  function vPres(){", rd('growth_client.js') + "  function vPres(){")
pages['admin'] = a
pages['growth'] = rd('growth.html')
s = s[:i] + pre + json.dumps(pages, ensure_ascii=False) + (';' if semi else '') + s[j:]
open(out, 'w', encoding='utf-8').write(s)
print('ok', out, len(s))

if len(sys.argv) > 3:
    w = sys.argv[3]; t = open(w, encoding='utf-8').read()
    if '404growth.com/growth*' not in t:
        old = '    { "pattern": "www.404growth.com/blog*", "zone_name": "404growth.com" }\n'
        assert t.count(old) == 1
        t = t.replace(old, old.rstrip('\n') + ',\n    { "pattern": "404growth.com/growth*", "zone_name": "404growth.com" },\n    { "pattern": "www.404growth.com/growth*", "zone_name": "404growth.com" }\n')
        open(w, 'w', encoding='utf-8').write(t)
        print('ok', w)
