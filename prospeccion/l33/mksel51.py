# Lote 51 (9/12/2026): sel51.json desde scrapeo-9dic/leads.json, en el orden del CRM (SEED12)
import json, sys
SL = {'anna_mandara_': 'anna-mandara', 'almamodas': 'alma-modas', 'gabanavigo': 'gabana-vigo', 'loscollaresdeamali': 'los-collares-de-amali',
      'odetsauc': 'odet-sauc', 'quirimba_': 'quirimba', 'agurcho': 'agurcho', 'nataliagomez_studio': 'natalia-gomez-studio',
      'estiloeencanto_oficial': 'estilo-e-encanto', 'condotti_santander': 'condotti', 'el_espaciodelanovia': 'el-espacio-de-la-novia',
      '_xmarcas': 'xmarcas', 'pepe_furnieles_valencia_': 'pepe-furnieles', 'mon_petitsecret': 'mon-petit-secret',
      'elarmariodepaula.cmb': 'el-armario-de-paula', 'glusshop': 'gluss', 'nok_clothing': 'nok-clothing', 'nonamesanjose': 'no-name-san-jose',
      'grisandgrey': 'gris-and-grey', 'asbertmoda': 'asbert', 'lapusagirona': 'la-puca', 'b_huno': 'b-huno', 'auramoda': 'boutique-aura',
      'reija.boutiques': 'reija', 'blancamiret': 'blanca-miret', 'aerostatoronda': 'aerostato', 'peleteria_carlospiel': 'carlos-piel',
      'rosscaballero_': 'ross', 'niebla_boutique': 'niebla', 'varonna_store': 'varonna', 'cocobiancoshop': 'coco-bianco',
      'moda_azaharaourense': 'azahara', 'sams_fashion_mallorca': 'sams-fashion', 'silvia_manzana': 'silvia-manzana'}
ZONE = {'Agurcho Iruretagoyena': 'Pamplona', 'Xmarcas Outlet': 'Torrellano', 'SAM\'S Fashion Mallorca': 'Palma',
        'Estilo e Encanto': 'Tui', 'Peletería Carlos Piel': 'Colmenar Viejo', 'Reija Boutiques': 'Zaragoza'}

# Lote 51b (las del 11/12). Pandita Desavío fuera: es una tienda de golosinas y pasteles (perecedero).
SL2 = {'lagarzastyle': 'la-garza', 'diecinueve_burgos': 'diecinueve', 'catarinetes_reus': 'catarinetes',
       'de_pedacitos_de_ti_3': 'de-pedacitos-de-ti', 'al_loro': 'al-loro', 'serraclaret': 'serra-claret',
       'brizna.store': 'brizna', 'treze_barcelona': 'treze', 'fugazbadalona': 'fugaz', 'italyqueensmoda': 'italy-queens',
       'cucumbcn': 'cucum', 'sohoandco_': 'soho', 'itmpremium': 'itm-shop', 'julietadelucas': 'julieta-de-lucas',
       'per_tu_torroella': 'per-tu', 'colonialmoda': 'colonial', 'arbelaitz.es': 'arbelaitz', 'bocomadrid': 'boco',
       'damiselaenapuros_': 'damisela', 'dyd_moda': 'dyd-moda', 'yoweworld': 'yowe', 'trendyshopsoficial': 'trendy-shop',
       'thalaiaboutique': 'thalaia', 'modas_mi_lola': 'mi-lola', 'seasons.moda.bcn': 'seasons', 'lagangamodas': 'la-ganga',
       'bauldeveva': 'veva', 'pacogalanflamenca': 'paco-galan', 'ambalibilbao': 'ambali', 'luppyboutique': 'luppy',
       'flamencasmarilo': 'flamencas-marilo', 'itgijon': 'it-gijon'}
ZONE.update({'Serra Claret': 'Barcelona', 'Soho & Co.': 'Oviedo', 'Colonial Moda': 'Sabadell', 'Arbelaitz': 'San Sebastián',
             'DyD Moda': 'Elche', 'YOWE': 'León', 'Thalaïa Boutique': 'Mollet del Vallès'})
if len(sys.argv) > 3 and sys.argv[3] == 'b':
    SL = SL2
L = json.load(open(sys.argv[1], encoding='utf-8'))
out = []
for l in L:
    s = SL.get(l['ig'])
    if not s:
        continue
    out.append(dict(niche=l['niche'], name=l['name'], ig=l['ig'], f=l['f'], wa=l.get('mobile') or l.get('fijo') or '',
                    zone=ZONE.get(l['name'], l['zone']), region=l['region'], address=l.get('address', ''),
                    what=l['sig'], slug=s, date='9/12/2026'))
order = list(SL)
out.sort(key=lambda x: order.index(x['ig']))
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out))
