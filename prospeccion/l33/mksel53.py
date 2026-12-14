# Lote 53 (14/12/2026): sel53.json (16 y 17/12) y sel53b.json (18, 21 y 22/12) desde los scrapeos del 10 y el 11/12 (SEED14 y SEED15).
# python3 mksel53.py   (lee ../scrapeo-10dic-b y ../scrapeo-10dic-c; solo las que tienen ficha en specs53.py)
import json, re
SL = {'muliermodajaen': 'mulier-moda', 'la_tienda_amarilla_benidorm': 'la-tienda-amarilla', 'tacchizapateria': 'tacchi-zapateria',
      'deportevip': 'deporte-vip', 'ashabarcelona': 'asha-argentona', 'modes_serrano': 'modes-serrano', 'moda_zapatos_juani': 'moda-zapatos-juani',
      'lenceriamaribel_ana_belen': 'lenceria-maribel', 'glusport': 'glu-sport', 'calzados_lola': 'calzados-lola', 'yeito_nativo': 'yeito-nativo',
      'maldita_rita': 'maldita-rita', 'joyerias.s.seijas': 'joyerias-seijas', 'charlottecloset.es': 'charlotte-closet',
      'detallescongusto': 'detalles-con-gusto', 'maria_peinetas': 'maria-peinetas', 'amazonia_cronos': 'deportes-amazonia',
      'maza_calzado_moda_complementos': 'maza-calzado', 'samantaecollado': 'samanta', 'modaselarenal': 'modas-el-arenal',
      'usafitness_c.c.nevadashopping': 'usa-fitness-nevada', 'lenceriacarmendiaz': 'lenceria-carmen-diaz', 'impar_asturias': 'impar',
      'andarcofrade.shop': 'andar-cofrade', 'invictus_sport_by_oqc': 'invictus-sport', 'lavitrinamurcia': 'la-vitrina-murcia',
      'cuirgranollers': 'cuir-granollers', 'lainquietashop': 'la-inquieta', 'novomolinos': 'novo-molinos', 'ortukirolak': 'ortu-kirolak',
      'cgcristigonz': 'cristina-gonzalez', 'duly_complementos': 'duly-complementos', 'mariquillalamoderna': 'mariquilla-la-moderna',
      'yllanycomplementos_': 'yllany-complementos', 'albiesbypatriciamtero': 'al-bies', 'lacasadelaabuela': 'la-casa-de-la-abuela',
      'milenceriar': 'mi-lenceria', 'calzadosduna': 'calzados-duna', 'allflowers_shop': 'allflowers', 'belenangulo_brand': 'belen-angulo',
      'lula_moda_complementos': 'lula-moda', 'nutricionactivamallorca': 'nutricion-activa', 'golden_and_company': 'golden-and-co'}
# fuera (no se hace propuesta): ver CLAUDE.md «Lote 53»
OUT = {'sutilcalzadoycomplementos': 'vende online (Wix con carrito, botines desde 29 €)',
       'manuelaleon_calzados': 'vende online (WooCommerce con 1.868 productos)',
       'lakamodaspain': 'vende online (lakamoda.com/tienda con precios y «Añadir»)',
       'dulijoyas': 'vende online (dulifurs.com, con cesta) y vende piel de visón',
       'noraaceibo': 'no tiene tienda física: vende en mercados medievales y casetas',
       'catir_joyasycomplementos': 'no publica tienda física (ni en Instagram ni en Google Maps)',
       'ellamismashop': 'está liquidando («todo al 60 % hasta final de existencias»)',
       'dindiabarcelona': 'es mayorista para tiendas, con su propia web'}
ZONE = {'Cristina González': 'Utrera', 'Murcia (Puente Tocinos)': 'Murcia', 'Alcázar de San Juan y Tomelloso': 'Alcázar de San Juan',
        'Maliaño y Renedo': 'Maliaño', 'Beas de Segura, Arroyo del Ojanco y Santisteban del Puerto': 'Beas de Segura', 'Los Rosales (Tocina)': 'Los Rosales',
        'Armilla (Granada)': 'Armilla', 'Oviedo y Mieres': 'Oviedo', 'Villabona y Tolosa': 'Tolosa'}
S = {}
exec(open('specs53.py', encoding='utf-8').read())
out = {'a': [], 'b': []}
for src, rows, k in (('../scrapeo-10dic-b/leads.json', '../scrapeo-10dic-b/rows14.js', 'a'), ('../scrapeo-10dic-c/leads.json', '../scrapeo-10dic-c/rows15.js', 'b')):
    R = open(rows, encoding='utf-8').read()
    for l in json.load(open(src, encoding='utf-8')):
        if l['ig'] in OUT:
            continue
        s = SL[l['ig']]; assert s in S, s
        ch = [c for c in R.split('], ["') if 'IG @' + l['ig'] + ':' in c]
        m = ch and re.search(r'([a-z]{2,4}-[a-z0-9-]+)", \{"niche"', ch[0]) and re.search(r'"lotDay": "([0-9-]+)"', ch[0])
        m = m and (re.search(r'([a-z]{2,4}-[a-z0-9-]+)", \{"niche"', ch[0]).group(1), m.group(1))
        assert m, l['ig']
        z = ZONE.get(l['name'], ZONE.get(l['zone'], l['zone'])) or l['zone']
        out[k].append(dict(niche=l['niche'], name=l['name'].strip(), ig=l['ig'], f=l['f'], wa=l.get('mobile') or '', zone=z, region=l['region'],
                           address=l.get('address', ''), what=l['sig'], slug=s, date='10/12/2026' if k == 'a' else '11/12/2026', id=m[0], day=m[1]))
json.dump(out['a'], open('sel53.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(out['b'], open('sel53b.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out['a']), len(out['b']), 'fuera:', len(OUT))
