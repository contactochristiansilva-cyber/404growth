# 11/12/2026: filas del CRM (SEED15) para las tiendas de leads.json (scrapeo del 10-11/12, WhatsApp comprobado, más nichos y ciudades).
# Orden: el de leads.json (las de interacción muy baja, al final). Sin propuesta todavía.
# uso: python3 mkrows.py leads.json <día AAAA-MM-DD> <por día> rows.js [sel.json …]
import datetime, json, re, sys, unicodedata
src, day0, per, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
SEL = {x['ig']: x['slug'] for f in sys.argv[5:] for x in json.load(open(f, encoding='utf-8'))}
PFX = {'moda': 'mod', 'joya': 'joy', 'sneakers': 'snk', 'cosmetica': 'cos', 'suplementos': 'sup', 'deporte': 'dep'}
NAMES = {'moda': 'moda', 'joya': 'joyería', 'sneakers': 'calzado', 'cosmetica': 'cosmética', 'suplementos': 'suplementos', 'deporte': 'deporte'}
leads = json.load(open(src, encoding='utf-8'))


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


fmt = lambda n: f"{n:,}".replace(',', '.')
tel = lambda n: f"{n[:3]} {n[3:5]} {n[5:7]} {n[7:]}"
d0 = datetime.date.fromisoformat(day0)
days, towns = {}, {}
for k, x in enumerate(leads):
    town = slug(x['zone'].split(' y ')[0].split(',')[0].split('(')[0]) or x['ig']
    d = k // per
    while town in towns.get(d, set()):
        d += 1
    dd = d0
    for _ in range(d):
        dd += datetime.timedelta(days=1)
        while dd.weekday() >= 5:
            dd += datetime.timedelta(days=1)
    days[x['ig']] = dd.isoformat()
    towns.setdefault(d, set()).add(town)

rows, seen = [], set()
for i, x in enumerate(leads):
    ni = x['niche']
    lid = f"{PFX[ni]}-{slug(x['name'])}-{slug(x['zone'].split(' y ')[0].split(',')[0].split('(')[0])}"[:60].rstrip('-')
    assert lid not in seen, lid
    seen.add(lid)
    mob = x['mobile']
    notes = [f"IG @{x['ig']}: {fmt(x['f'])} seguidores; {x['n30']} publicaciones en 30 días, la última hace {x['lastDays']} días; "
             f"mediana de {fmt(x['med'])} «me gusta» ({str(x['eng']).replace('.', ',')} % de los seguidores)"
             + (' — interacción muy baja para sus seguidores' if x['eng'] < 0.05 else ''),
             'Tienda online: ' + x['web'],
             'Cómo vende: ' + x['sig'],
             f"Contacto: móvil {tel(mob)} — WhatsApp comprobado en WhatsApp Web el 11/12/2026"
             + (' (también lo publican como WhatsApp)' if x['waPub'] else ''),
             f"Scrapeo del 10-11/12 (WhatsApp comprobado; desde 5.000 seguidores, 2.000 en suplementos y cosmética; más nichos y ciudades). Orden {i + 1} de {len(leads)}. "
             + (f"Propuesta: 404growth.com/p/{SEL[x['ig']]}/" if x['ig'] in SEL else "Falta su propuesta.")]
    if x['aviso']:
        notes.append('AVISO: ' + x['aviso'])
    centers = 1 + x['address'].count(' y ') + x['address'].count('), ') if x['address'] else 1
    if x['address'].startswith(('dos ', 'tres ')):
        centers = 2 if x['address'].startswith('dos ') else 3
    d = {"niche": ni, "name": x['name'], "phone": '+34' + mob, "phoneType": 'móvil', "whatsapp": '+34' + mob, "waOk": True, "email": "",
         "website": "", "zone": x['zone'], "address": x['address'], "store": 'none', "notes": "\n".join(notes),
         "instagram": f"https://www.instagram.com/{x['ig']}/", "igFollowers": x['f'], "centers": centers, "stage": "new",
         "flags": [], "source": "Scrapeo 10-11/12: WhatsApp comprobado, más nichos y ciudades",
         "priority": 70 if x['aviso'] or x['eng'] < 0.05 else 85, "region": x['region'], "lotDay": days[x['ig']], "order": 8001 + i}
    if x['ig'] in SEL:
        d['slug'] = SEL[x['ig']]; d['pageUrl'] = f"https://404growth.com/p/{SEL[x['ig']]}/"
    rows.append([lid, d])

cnt = {}
for _, d in rows:
    cnt[d['niche']] = cnt.get(d['niche'], 0) + 1
desc = ", ".join(f"{v} de {NAMES[k]}" for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]))
js = (f'const SEED15_KEY = "seed_20261218";   // 10-11/12: {len(rows)} tiendas con WhatsApp comprobado ({desc}); {sum(1 for _, d in rows if "slug" in d)} con propuesta\n'
      'const SEED15 = ' + json.dumps(rows, ensure_ascii=False) + ';\n')
open(out, 'w', encoding='utf-8').write(js)
print(len(rows), desc, sorted(set(days.values())))
