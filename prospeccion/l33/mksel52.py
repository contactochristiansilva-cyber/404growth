# Lote 52 (10/12/2026): sel52.json (las del 14/12) y sel52b.json (las del 15/12) desde scrapeo-10dic/leads.json, en el orden del CRM (SEED13).
# python3 mksel52.py ../scrapeo-10dic/leads.json ../scrapeo-10dic/rows13.js
import json, re, sys
SL = {'tacatucazaragoza': 'tacatuca', 'mis_enriquetas': 'mis-enriquetas', 'elarmariodenadiaa': 'el-armario-de-nadia',
      'nurimoda': 'nurimoda', 'belusel_boutique': 'belusel', 'benu_shop__': 'benu-moda', 'empoderate.boutique_': 'empoderate',
      'vestidoytaconbylauraportal': 'vestido-y-tacon', 'bels_moda': 'bels-moda', 'viudasanchezpuertollano': 'viuda-de-sanchez',
      'pilarrojasjoyas': 'pilar-rojas-joyas', 'moguez_': 'moguez', 'gina.sallent': 'gina-sallent', 'cadizforniachic': 'cadizforniachic',
      'calcatsbusquetscastaner': 'calcats-busquets', 'miansi_moda': 'miansi', 'defloresyflorerossantander': 'ale-santander',
      'veronicaromero_moda.jerez': 'veronica-romero-moda', 'auroragavinooficial': 'aurora-gavino', 'divasfashion677': 'divas-fashion',
      'mdmortegaflamenca': 'mdm-ortega-flamenca', 'mariaelenaropaycomplements8580': 'maria-elena-ropa', 'eljopodemaria': 'el-jopo-de-maria',
      'vestidos.bodas.espanya': 'vestidos-bodas-espana', 'calabylula': 'cala-by-lula', 'charroqubero_nuevo': 'charroqubero',
      'elarmariodepaolasevilla': 'el-armario-de-paola', 'kapricho_moda': 'kapricho-moda', 'de_perlas_itziar': 'de-perlas',
      'malloboutiquetienda': 'moda-mallo', 'alalba_myc': 'al-alba', 'natashashop.es': 'natasha-shop',
      'elarmariodemisamigasdemadrid': 'el-armario-de-mis-amigas', 'tujuru': 'tujuru', 'tutallazaragoza': 'tu-talla-zaragoza',
      'noedrian_': 'noedrian', 'raffaellofiesta': 'raffaello-fiesta', 'aliceangelsspain': 'angels-jaen',
      'vichusindumentariavalenciana': 'vichus', 'tictak_shop': 'tic-tak', 'eltrasterodelasflamencas': 'el-trastero-de-las-flamencas',
      'moda_rocio_': 'moda-rocio-cordoba', '04_parlament': 'parlament-4', 'adncucart': 'adn-cucart', 'marengo_moda': 'marengo-moda',
      'todo_bellezza': 'todo-belleza-shop', 'eurofamiliamoda': 'moda-eurofamilia', 'el_vestidor_de_piruleta': 'el-vestidor-de-piruleta',
      'reinas_boutique_mollina': 'reinas-mollina', 'riccy_maho': 'riccy', 'pvidamodas': 'pura-vida-modas', 'puntto_shop': 'puntto-shop',
      'kositasmonas': 'kositasmonas', 'cloezaragoza': 'cloe-zaragoza', 'mas_moda_bk': 'mas-moda', 'lasmorenoshop': 'lasmoreno'}
ZONE = {'Cala by Lula': 'Barcelona', 'Charroqubero': 'El Rocío', 'Kapricho Moda': 'Málaga', 'Kositasmonas': 'Pola de Laviana'}
L = json.load(open(sys.argv[1], encoding='utf-8'))
rows = open(sys.argv[2], encoding='utf-8').read()
day = {}
for m in re.finditer(r'"instagram": "https://www.instagram.com/([^/"]+)/?".*?"lotDay": "([0-9-]+)"', rows):
    day[m.group(1).lower()] = m.group(2)
out = {'2026-12-14': [], '2026-12-15': []}
for l in L:
    s = SL[l['ig']]
    d = day.get(l['ig'].lower())
    out[d].append(dict(niche=l['niche'], name=l['name'], ig=l['ig'], f=l['f'], wa=l.get('mobile') or l.get('fijo') or '',
                       zone=ZONE.get(l['name'], l['zone']), region=l['region'], address=l.get('address', ''),
                       what=l['sig'], slug=s, date='10/12/2026'))
json.dump(out['2026-12-14'], open('sel52.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(out['2026-12-15'], open('sel52b.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out['2026-12-14']), len(out['2026-12-15']))
