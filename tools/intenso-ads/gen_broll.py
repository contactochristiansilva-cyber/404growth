"""Genera las imágenes de referencia del B-roll con Seedream 5.5 en Apimart (9:16, 2K).
Uso: AK=<ruta de la clave> python3 gen_broll.py <carpeta de salida> [ids...] [--n 2]
Sin ids hace todos los planos. Cada imagen se guarda como <id>_<k>.png y no se rehace si ya existe."""
import sys, os, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import am
from broll import SHOTS, STYLE

args = sys.argv[1:]
n = 1
if '--n' in args:
    i = args.index('--n'); n = int(args[i + 1]); del args[i:i + 2]
out, ids = args[0], set(args[1:])
os.makedirs(out, exist_ok=True)
jobs = [(s, k) for s in SHOTS if not ids or s['id'] in ids for k in range(n)]


def one(job):
    s, k = job
    f = os.path.join(out, f"{s['id']}_{k}.png")
    if os.path.exists(f):
        return s['id'], k, 'ya estaba'
    try:
        return s['id'], k, am.run('seedream-5-5', s['p'] + '. ' + STYLE + '.', s.get('refs', []), '9:16', '2K', f)
    except Exception as e:
        return s['id'], k, 'ERROR ' + str(e)[:200]


b0 = am.balance()
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(one, jobs):
        print(*r, flush=True)
b1 = am.balance()
print(f'saldo {b0:.3f} -> {b1:.3f} $ (gastado {b0 - b1:.3f} $ en {len(jobs)} imágenes)')
