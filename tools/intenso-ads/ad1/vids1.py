"""Anuncio 1 · tramo 1: B-rolls con Kling v3 (imagen → vídeo, 9:16, 1080p, 5 s).
Uso: AK=<clave> python3 vids1.py <carpeta imágenes> <carpeta vídeos> [ids...]"""
import os, sys, time, requests, concurrent.futures as cf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import am

NEG = ("changing text, distorted or morphing label, deformed bottle, extra bottles, hands appearing, flicker, "
       "cartoon, low quality, blurry product")
VIDS = {
    'V1': ('I1', "Very slow cinematic push-in toward the perfume bottle on the marble vanity. Warm golden light breathes softly, "
                 "fine dust particles float in the light beam. The bottle stays perfectly still and sharp, its printed label unchanged."),
    'V2': ('I2', "Slow dolly forward toward the glass vitrine. A soft golden light sweep glides across the glass, reflections shimmer. "
                 "The perfume bottle stays perfectly still and unchanged. Luxurious, exclusive mood."),
    'V3': ('I3', "The man's hand slowly lifts the perfume bottle off the marble and raises it a little toward the camera, in gentle slow motion. "
                 "Warm lamp light. The bottle and its label stay unchanged."),
    'V4': ('I4', "Slow push-in at table level. The last drops of perfume slowly slide inside the glass of the bottle lying on its side. "
                 "Light from the window flickers softly. Melancholic, cinematic. The bottle and its label stay unchanged."),
}


def upload(img):
    import io
    from PIL import Image
    im = Image.open(img).convert('RGB'); im.thumbnail((1080, 1920)); b = io.BytesIO(); im.save(b, 'JPEG', quality=92)
    r = requests.post(am.B + '/uploads/images', headers=am.H, files={'file': ('f.jpg', b.getvalue(), 'image/jpeg')}, timeout=120)
    return r.json()['url']


def submit(img, prompt):
    p = {'model': 'kling-v3', 'prompt': prompt, 'negative_prompt': NEG, 'mode': 'pro', 'duration': 5,
         'aspect_ratio': '9:16', 'image_urls': [upload(img)]}
    r = requests.post(am.B + '/videos/generations', json=p, headers=am.H, timeout=180); j = r.json()
    if r.status_code != 200:
        raise RuntimeError(str(j)[:400])
    d = j['data']; d = d[0] if isinstance(d, list) else d
    return d['task_id']


def wait(tid, out, limit=1800):
    t0 = time.time()
    while time.time() - t0 < limit:
        time.sleep(10)
        d = requests.get(am.B + '/tasks/' + tid, headers=am.H, timeout=60).json().get('data', {})
        if d.get('status') == 'completed':
            res = d.get('result', {}); v = res.get('videos') or res.get('video') or res
            u = v[0]['url'] if isinstance(v, list) else v.get('url')
            u = u[0] if isinstance(u, list) else u
            open(out, 'wb').write(requests.get(u, timeout=300).content)
            return round(time.time() - t0)
        if d.get('status') == 'failed':
            raise RuntimeError(str(d)[:400])
    raise RuntimeError('timeout')


if __name__ == '__main__':
    imgd, out = sys.argv[1], sys.argv[2]; ids = sys.argv[3:] or list(VIDS)
    os.makedirs(out, exist_ok=True); b0 = am.balance()

    def one(i):
        f = os.path.join(out, i + '.mp4')
        if os.path.exists(f):
            return i, 'ya estaba'
        try:
            src, pr = VIDS[i]
            return i, wait(submit(os.path.join(imgd, src + '.png'), pr), f)
        except Exception as e:
            return i, 'ERROR ' + str(e)[:300]

    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, ids):
            print(*r, flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
