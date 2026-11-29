# 29/11/2026 (lote 49): SEED11 (seed_20261129) con las 35 tiendas del scrapeo del 29/11 (perfil de las que más respondieron:
# moda o calzado, sin web, ya venden a distancia, 1.500–12.000 seguidores, activas, ciudad media o pueblo).
# uso: python3 mkrows49.py leads.json ../l33/sel49.json <publicadas.txt> <día> <día2> rows49.js
#   <día>  = lotDay de casi todas; <día2> = el de la segunda tienda de un mismo pueblo (Ferrol, Ontinyent), para no repetir pueblo.
import json, re, sys, unicodedata
src, self, pubf, day, day2, out = sys.argv[1:7]
L = json.load(open(src, encoding='utf-8'))
SEL = {s['ig']: s for s in json.load(open(self, encoding='utf-8'))}
pub = {l.strip() for l in open(pubf, encoding='utf-8') if l.strip()}
SECOND = {'sistercinas', 'tintarella'}   # Morriña (Ferrol) y Valeria (Ontinyent) van el primer día


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


fmt = lambda n: f"{n:,}".replace(',', '.')
tel = lambda n: f"{n[:3]} {n[3:5]} {n[5:7]} {n[7:]}"
pts = lambda x: round(min(100, 40 + 20 * min(x['eng'], 2) / 2 + 10 * min(x['posts30'], 15) / 15 + (10 if x['followers'] < 3000 else 6 if x['followers'] < 6000 else 3) + (10 if 'WhatsApp' in x['phoneNote'] else 5 if x['phone'] else 0) + (10 if x['lastDays'] <= 3 else 5)))
rows = []
order = sorted(L, key=lambda x: (0 if x['niche'] == 'moda' else 1, -pts(x)))
for k, x in enumerate(order):
    s = SEL[x['ig']]; sl = s['slug']
    ni, pfx = ('moda', 'mod') if x['niche'] == 'moda' else ('sneakers', 'snk')
    city = re.sub(r'\s*\(.*\)$', '', x['city'])
    lid = f"{pfx}-{slug(x['name'])}-{slug(city)}"[:60].rstrip('-')
    num = x['phone']
    mob = num if num[:1] in '67' else ''
    has = sl in pub
    m = re.search(r'📍\s*([^\n]+)', x.get('bio') or '')
    addr = m.group(1).strip() if m else ''
    notes = [f"IG @{x['ig']}: {fmt(x['followers'])} seguidores, {str(x['eng']).replace('.', ',')} % de interacción, {x['posts30']} publicaciones en 30 días (la última hace {x['lastDays']} días)",
             'Web: ' + x['web'],
             (f"Contacto: {tel(num)} ({x['phoneNote']})" if num else f"Contacto: {x['phoneNote']}"),
             x['note'],
             f"Puntuación {pts(x)}/100. Scrapeo del 29/11 con el perfil de las que más respondieron (moda o calzado, sin web, ya venden a distancia, 1.500–12.000 seguidores, activas, ciudad media o pueblo). "
             + (f"Propuesta (lote 49, v42b con «Los números»): 404growth.com/p/{sl}/" if has else 'Sin propuesta todavía.')]
    if not num:
        notes.append('AVISO: no publican el número; solo un enlace de WhatsApp en la bio')
    elif not mob:
        notes.append('AVISO: es un fijo' + (' (con WhatsApp Business)' if 'WhatsApp' in x['phoneNote'] else '; solo publican fijo'))
    d = {"niche": ni, "name": x['name'], "phone": ('+34' + num) if num else '', "phoneType": 'móvil' if mob else 'fijo' if num else '',
         "whatsapp": ('+34' + num) if (mob or 'WhatsApp' in x['phoneNote']) and num else '', "email": "", "website": "", "zone": city, "address": addr,
         "store": 'none', "notes": "\n".join(notes), "instagram": f"https://www.instagram.com/{x['ig']}/", "igFollowers": x['followers'],
         "centers": 2 if ' y ' in x['city'] and 'Puertollano' in x['city'] else 1, "stage": "new", "flags": [],
         "source": "Scrapeo 29/11: perfil de las que más respondieron",
         "priority": 50 if not mob else 90, "region": s['region'], "lotDay": day2 if sl in SECOND else day,
         "order": 4001 + k}
    if has:
        d['slug'] = sl; d['pageUrl'] = f"https://404growth.com/p/{sl}/"
    if mob and 'WhatsApp' not in x['phoneNote']:
        d['waOk'] = False
    rows.append([lid, d])
ids = [r[0] for r in rows]
assert len(set(ids)) == len(ids), [i for i in ids if ids.count(i) > 1]
js = (f'const SEED11_KEY = "seed_20261129";   // 29/11 (lote 49): {len(rows)} tiendas con el perfil de las que más respondieron; {sum(1 for r in rows if "slug" in r[1])} con propuesta\n'
      'const SEED11 = ' + json.dumps(rows, ensure_ascii=False) + ';\n')
open(out, 'w', encoding='utf-8').write(js)
for r in rows:
    print(r[0], r[1]['order'], r[1]['lotDay'], r[1].get('slug', '-'), r[1].get('waOk', ''), r[1]['priority'])
