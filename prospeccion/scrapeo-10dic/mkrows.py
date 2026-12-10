# 10/12/2026: filas del CRM (SEED13) para las tiendas de leads.json (scrapeo del 10/12), en el orden que pidió Chris:
#   1) las que han tenido anuncios en Meta, de más a menos seguidores; 2) las que no, de más a menos seguidores.
# Sin propuesta todavía. Reparto: las primeras PER_DAY al primer día, las siguientes al segundo… sin dos del mismo pueblo el mismo día.
# uso: python3 mkrows.py leads.json <primer día AAAA-MM-DD> <por día> rows.js [sel51.json …]  (con sel: las que ya tienen propuesta llevan slug y pageUrl)
import datetime, json, re, sys, unicodedata
src, day0, per, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
SEL = {x['ig']: x['slug'] for f in sys.argv[5:] for x in json.load(open(f, encoding='utf-8'))}
PFX = {'moda': 'mod', 'joya': 'joy', 'sneakers': 'snk'}
NAMES = {'moda': 'moda', 'joya': 'joyería', 'sneakers': 'zapatería'}
# Fuera del lote (sin propuesta, sin día, prioridad 20): no encajan al revisar sus fotos
OUT = {}
MES = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
leads = json.load(open(src, encoding='utf-8'))


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


fmt = lambda n: f"{n:,}".replace(',', '.')
tel = lambda n: f"{n[:3]} {n[3:5]} {n[5:7]} {n[7:]}" if n.startswith(('6', '7')) else f"{n[:3]} {n[3:5]} {n[5:7]} {n[7:]}"


def mes(ym):
    y, m = ym[:7].split('-')
    return f"{MES[int(m) - 1]} de {y}"


def ads_txt(a):
    if not a:
        return 'no salen anuncios en la Biblioteca de anuncios de Meta (últimos 12 meses más o menos)'
    n, first, last = a
    act = last >= '2026-12'
    cnt = '30 o más anuncios' if n >= 30 else ('1 anuncio' if n == 1 else f'{n} anuncios')
    if mes(first) == mes(last):
        when = f"en {mes(first)}"
    else:
        when = f"de {mes(first)} a {mes(last)}"
    return f"{cnt} {when}" + (' (siguen activos en diciembre)' if act else '')


ads = sorted([x for x in leads if x['ads']], key=lambda x: -x['f'])
noads = sorted([x for x in leads if not x['ads']], key=lambda x: -x['f'])
order = ads + noads

# reparto por días sin repetir pueblo el mismo día (en las ciudades grandes sí se puede)
BIG = {'barcelona', 'madrid', 'valencia', 'zaragoza', 'malaga', 'sevilla', 'bilbao', 'murcia', 'vigo', 'gijon', 'lleida', 'burgos', 'pamplona', 'jerez-de-la-frontera', 'granada', 'cordoba'}
d0 = datetime.date.fromisoformat(day0)
days, towns = {}, {}
k = 0
for x in order:
    town = slug(x['zone'].split(' y ')[0].split(',')[0])
    d = k // per
    while town and town not in BIG and town in towns.get(d, set()):
        d += 1
    dd = d0
    for _ in range(d):
        dd += datetime.timedelta(days=1)
        while dd.weekday() >= 5:
            dd += datetime.timedelta(days=1)
    days[x['ig']] = dd.isoformat()
    towns.setdefault(d, set()).add(town)
    k += 1

rows, seen = [], set()
for i, x in enumerate(order):
    ni = x['niche']
    lid = f"{PFX[ni]}-{slug(x['name'])}-{slug(x['zone'].split(' y ')[0].split(',')[0].split('(')[0])}"[:60].rstrip('-')
    assert lid not in seen, lid
    seen.add(lid)
    mob, fijo, wa_pub = x['mobile'], x['fijo'], x['waPub']
    if mob:
        phone, ptype, wa = '+34' + mob, 'móvil', '+34' + mob
    elif fijo and wa_pub:
        phone, ptype, wa = '+34' + fijo, 'fijo con WhatsApp', '+34' + fijo
    elif fijo:
        phone, ptype, wa = '+34' + fijo, 'fijo', ''
    else:
        phone, ptype, wa = '', '', ''
    notes = [f"IG @{x['ig']}: {fmt(x['f'])} seguidores; {x['n30']} publicaciones en 30 días, la última hace {x['lastDays']} días; "
             f"mediana de {fmt(x['med'])} «me gusta» ({str(x['eng']).replace('.', ',')} % de los seguidores)"
             + (' — interacción muy baja para sus seguidores' if x['eng'] < 0.05 else ''),
             'Anuncios en Meta: ' + ads_txt(x['ads']),
             'Tienda online: ' + x['web'],
             'Ya vende a distancia o cómo vende: ' + x['sig']]
    c = []
    if mob:
        c.append(f"móvil {tel(mob)}" + (' (lo publican como WhatsApp)' if wa_pub else ' (WhatsApp sin comprobar)'))
    if fijo:
        c.append(f"fijo {tel(fijo)}" + (' (lo publican como WhatsApp)' if wa_pub and not mob else ''))
    notes.append('Contacto: ' + (' · '.join(c) if c else 'ninguno publicado: escribir por Instagram'))
    notes.append(f"Scrapeo del 10/12 (más de 10.000 seguidores; primero las que han anunciado en Meta). Orden {i + 1} de {len(order)}. " + (f"Propuesta (lote 51, v42b con «Resultados reales en Shopify»): 404growth.com/p/{SEL[x['ig']]}/" if x['ig'] in SEL else "Falta su propuesta."))
    if x['aviso']:
        notes.append('AVISO: ' + x['aviso'])
    pr = 95 if x['ads'] else 85
    if not mob and not (fijo and wa_pub):
        pr = 50
    d = {"niche": ni, "name": x['name'], "phone": phone, "phoneType": ptype, "whatsapp": wa, "email": "",
         "website": "", "zone": x['zone'], "address": x['address'], "store": 'none', "notes": "\n".join(notes),
         "instagram": f"https://www.instagram.com/{x['ig']}/", "igFollowers": x['f'],
         "centers": 1 + x['address'].count(' y ') + x['address'].count(';'), "stage": "new", "flags": ['meta-ads'] if x['ads'] else [],
         "source": "Scrapeo 10/12: más de 10.000 seguidores, primero las que han anunciado en Meta",
         "priority": pr, "region": x['region'], "lotDay": days[x['ig']], "order": 6001 + i}
    if mob and not wa_pub:
        d['waOk'] = False   # el negocio no dice que ese móvil tenga WhatsApp: «Instagram» sale primero
    if x['ig'] in SEL:
        d['slug'] = SEL[x['ig']]; d['pageUrl'] = f"https://404growth.com/p/{SEL[x['ig']]}/"
    if x['ig'] in OUT:
        d['notes'] = d['notes'].replace('Falta su propuesta.', 'Sin propuesta.') + '\n' + OUT[x['ig']]
        d['priority'] = 20; d.pop('lotDay')
    rows.append([lid, d])

cnt = {}
for _, d in rows:
    cnt[d['niche']] = cnt.get(d['niche'], 0) + 1
desc = ", ".join(f"{v} de {NAMES[k]}" for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]))
js = (f'const SEED13_KEY = "seed_20261214";   // 10/12: {len(rows)} tiendas con más de 10.000 seguidores ({desc}); primero las {len(ads)} que han anunciado en Meta, de más a menos seguidores; {sum(1 for _, d in rows if "slug" in d)} con propuesta\n'
      'const SEED13 = ' + json.dumps(rows, ensure_ascii=False) + ';\n')
open(out, 'w', encoding='utf-8').write(js)
for _, d in rows:
    print(d['order'], d.get('lotDay', '-'), d['priority'], d.get('waOk', ''), d['igFollowers'], 'ADS' if 'meta-ads' in d['flags'] else '-', d['name'], '|', d['zone'])
print(len(rows), cnt, 'con anuncios:', len(ads), 'waOk false:', sum(1 for _, d in rows if d.get('waOk') is False), 'sin teléfono:', sum(1 for _, d in rows if not d['phone']))
