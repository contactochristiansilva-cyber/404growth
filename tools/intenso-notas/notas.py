"""Infografías de notas olfativas con Seedream 5.5 (Apimart, 3:4, 2K). Clave: tools/intenso-ads/.ak
Uso: python3 notas.py <carpeta> [ids...] [--n 2]"""
import sys, os, time, requests, concurrent.futures as cf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'intenso-ads'))
import am
CDN = 'https://cdn.shopify.com/s/files/1/1026/0240/8263/files/'
REF = {'Extractos': [CDN + '9998204976806934-441d8ae5-6320-4534-9fdd-867eb512bd5c-image_task_01M7QVGGY7ZTQ8SPJXD135XH9Z_0.png', CDN + 'intenso-estudio-extractos.jpg']}
# (nombre, texto debajo, cómo se ve)
P = {
 'flamenco': ('Extractos', [
  ('FRAMBUESA', 'Jugosa y afrutada', 'a few whole fresh deep red raspberries'),
  ('AZAFRÁN', 'Especiado y cálido', 'deep red saffron threads in a small beige ceramic dish'),
  ('ROSA', 'Floral y elegante', 'one dark crimson red rose with green leaves'),
  ('IRIS', 'Atalcado y refinado', 'one deep violet-blue iris flower'),
  ('CEDRO', 'Amaderado y seco', 'light brown cedar wood sticks'),
  ('JAZMÍN', 'Floral y luminoso', 'small white jasmine flowers with green leaves'),
  ('AZAHAR', 'Floral y fresca', 'white orange blossom flowers with waxy petals, yellow stamens and green leaves'),
  ('OUD', 'Profundo y ahumado', 'dark brown agarwood chips'),
  ('CUERO', 'Suave y ahumado', 'a folded piece of brown leather'),
  ('ÁMBAR', 'Cálido y resinoso', 'translucent orange amber stones'),
  ('ALMIZCLE', 'Suave y envolvente', 'a small soft tuft of white cotton-like fibre')]),
 'babycat': ('Extractos', [
  ('PIMIENTA NEGRA', 'Picante y seca', 'a small pile of black peppercorns'),
  ('PIMIENTA ROSA', 'Especiada y chispeante', 'a small sprig with bright red peppercorn berries, red not pink'),
  ('ELEMÍ', 'Cítrico y resinoso', 'pale yellow-white translucent resin lumps'),
  ('INCIENSO', 'Ahumado y místico', 'golden beige frankincense resin tears'),
  ('AZAFRÁN', 'Cálido y especiado', 'deep red saffron threads in a small beige ceramic dish'),
  ('VAINILLA BOURBON', 'Cremosa y golosa', 'two dark vanilla pods with one cream-white vanilla orchid'),
  ('GAMUZA', 'Suave y aterciopelada', 'a folded piece of soft camel-tan suede'),
  ('CEDRO', 'Amaderado y seco', 'light brown cedar wood sticks')]),
 'cadenza': ('Extractos', [
  ('AZAFRÁN', 'Cálido y especiado', 'deep red saffron threads in a small beige ceramic dish'),
  ('CANELA', 'Dulce y picante', 'a few rolled cinnamon sticks'),
  ('CARDAMOMO', 'Fresco y aromático', 'a few green cardamom pods'),
  ('DÁTILES', 'Dulces y melosos', 'three glossy brown dates'),
  ('OUD', 'Profundo y ahumado', 'dark brown agarwood chips'),
  ('CARAMELO', 'Goloso y tostado', 'golden caramel cubes'),
  ('CAÑA DE AZÚCAR', 'Dulce y natural', 'short cut pieces of green and yellow sugar cane'),
  ('VAINILLA', 'Cremosa y dulce', 'two dark vanilla pods with one cream-white vanilla orchid'),
  ('MANTECA DE CACAO', 'Untuosa y suave', 'creamy ivory chunks of cocoa butter beside one brown cocoa bean'),
  ('HABA TONKA', 'Almendrada y cálida', 'wrinkled dark brown tonka beans')]),
}
def prompt(n):
    n = P[n][1]; half = (len(n) + 1) // 2
    s = ('Top-down flat lay product photograph, exactly the same style, warm beige paper background, soft light, camera, typography and layout as the first reference image. '
         'In the centre, the INTENSO perfume bottle exactly as in the references: tall square clear glass bottle with pale golden liquid, black sprayer top, white rectangular label with the gold looping logo and the word INTENSO, perfectly vertical and unchanged. No other bottle. '
         f'Around it exactly {len(n)} ingredients, evenly spaced, {half} on the left and {len(n) - half} on the right, each one appearing once and well separated, none touching the bottle or the edges. '
         'Each ingredient has a thin fine dark grey right-angle line to its own label: name in bold black uppercase sans-serif and, right below, a short description in thin regular sans-serif. '
         'The ingredients of the reference image must be replaced by these ones only: ')
    s += '; '.join(f'{c}, labelled "{a}" and below "{b}"' for a, b, c in n)
    return s + ('. Spell every Spanish label exactly as written, with its accents. No title, no numbers, no other text, no pink tones, nothing repeated. Photorealistic, sharp.')
def one(j):
    k, i, out = j; f = os.path.join(out, f'{k}_{i}.png')
    if os.path.exists(f): return k, i, 'ya estaba'
    p = {'model': 'seedream-5-5', 'prompt': prompt(k), 'size': '3:4', 'n': 1, 'resolution': '2K', 'image_urls': REF[P[k][0]]}
    r = requests.post(am.B + '/images/generations', json=p, headers=am.H, timeout=180); d = r.json()
    if r.status_code != 200: return k, i, 'ERROR ' + str(d)[:300]
    d = d['data']; d = d[0] if isinstance(d, list) else d
    t = time.time()
    while time.time() - t < 420:
        time.sleep(5); s = am.status(d['task_id'])
        if s.get('status') == 'completed': return k, i, am.fetch(s, f), round(time.time() - t)
        if s.get('status') == 'failed': return k, i, 'FALLO ' + str(s)[:300]
    return k, i, 'tiempo'
if __name__ == '__main__':
    a = sys.argv[1:]; n = 1
    if '--n' in a: i = a.index('--n'); n = int(a[i + 1]); del a[i:i + 2]
    out = a[0]; os.makedirs(out, exist_ok=True); ids = a[1:] or list(P)
    b = am.balance()
    with cf.ThreadPoolExecutor(6) as ex:
        for r in ex.map(one, [(k, i, out) for k in ids for i in range(n)]): print(*r, flush=True)
    e = am.balance(); print('saldo', b, '->', e)
