"""Música y efectos de sonido con Suno (Apimart). Uso: AK=<clave> python3 audio1.py <carpeta> [music|sfx]"""
import os, sys, time, requests, concurrent.futures as cf
K = open(os.environ['AK']).read().strip(); H = {'Authorization': 'Bearer ' + K}; B = 'https://api.apimart.ai/v1'

MUSIC = dict(model='suno', version='v6', custom=True, instrumental=True, title='Intenso noir', duration=60, audio_format='wav',
             style=("cinematic film score, luxury perfume commercial, dark and elegant, slow building tension, deep cello and low strings, "
                    "soft felt piano, subtle ticking pulse, warm analog synth pad, sparse, no drums at the start, gentle swell, "
                    "intimate and seductive, no vocals"),
             negative_tags='vocals, choir, edm, trap, rock, guitar solo, cheerful, cartoon')
SFX = {
    'whoosh': "soft elegant cinematic air whoosh transition, short, smooth, low volume, high-end commercial",
    'boom': "deep subtle cinematic sub boom hit with short tail, elegant, not aggressive, luxury trailer",
    'shimmer': "delicate glass shimmer sparkle, soft high crystal tinkle, luxury, short",
    'spray': "single perfume atomizer spray, close mic, clean, short",
    'glass': "a glass perfume bottle gently placed on a marble surface, soft clink, close, clean",
    'tick': "subtle clean clock tick, single, elegant, short",
}


def submit(url, body):
    r = requests.post(url, json=body, headers=H, timeout=120); j = r.json()
    if r.status_code != 200:
        raise RuntimeError(str(j)[:300])
    d = j.get('data'); d = d[0] if isinstance(d, list) else d
    return d['task_id']


def wait(tid, base, limit=600):
    t0 = time.time()
    while time.time() - t0 < limit:
        time.sleep(5)
        d = requests.get(B + '/music/tasks/' + tid, headers=H, timeout=60).json().get('data', {})
        if d.get('status') == 'completed':
            out = []
            for k, m in enumerate(d['result']['music']):
                u = m['audio_url']; ext = u.split('?')[0].rsplit('.', 1)[-1][:4]
                f = f'{base}_{k}.{ext}'; open(f, 'wb').write(requests.get(u, timeout=300).content); out.append(f)
            return out
        if d.get('status') == 'failed':
            raise RuntimeError(str(d.get('error'))[:300])
    raise RuntimeError('timeout')


if __name__ == '__main__':
    out = sys.argv[1]; what = sys.argv[2:] or ['music', 'sfx']; os.makedirs(out, exist_ok=True)
    jobs = []
    if 'music' in what:
        jobs.append(('music', B + '/music/generations', MUSIC))
    if 'sfx' in what:
        for k, p in SFX.items():
            jobs.append(('sfx_' + k, B + '/music/generations/sounds', dict(model='suno', prompt=p, type='one-shot', audio_format='wav')))

    def one(j):
        name, url, body = j
        try:
            return name, wait(submit(url, body), os.path.join(out, name))
        except Exception as e:
            return name, 'ERROR ' + str(e)

    with cf.ThreadPoolExecutor(8) as ex:
        for r in ex.map(one, jobs):
            print(*r, flush=True)
