"""Anuncio 1 · resto del vídeo (de «Y ahora hay una web…» al final): planos nuevos con perfumes reales.
Uso: AK=<clave> python3 shots1r.py <carpeta> [ids...]"""
import os, sys, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..'), H]
import am
from shots1 import STYLE
from shots1b import SAU
from broll import R_ESTUDIO, KEEP_INTENSO
SHOTS = {
    'N1': (f"A bottle of {SAU} standing on a dark marble vanity at night next to a smartphone lying face-up whose screen glows with a soft white light "
           "that lights up the bottle from below, as if the bottle were nervously looking at the phone, tense intimate mood", []),
    'N2': (f"Side by side on a black marble surface, same size in frame and same golden spotlight: on the left a bottle of {SAU}; on the right "
           "the Intenso perfume bottle from the reference photo. Face-off composition, both bottles sharp, dark background, golden haze" + KEEP_INTENSO,
           [R_ESTUDIO]),
    'N3': ("The black retail box of Dior Sauvage Eau de Parfum standing open and completely empty on a dark marble vanity, its insert empty, "
           "no bottle anywhere, a single cold-warm spotlight, melancholic, dark background", []),
}
if __name__ == '__main__':
    out = sys.argv[1]; ids = sys.argv[2:] or list(SHOTS); os.makedirs(out, exist_ok=True); b0 = am.balance()
    def one(i):
        f = os.path.join(out, i + '.png')
        if os.path.exists(f): return i, 'ya estaba'
        p, refs = SHOTS[i]
        try: return i, am.run('gemini-3-pro-image-preview', p + '. ' + STYLE, refs, '9:16', '2K', f)
        except Exception as e: return i, 'ERROR ' + str(e)[:200]
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, ids): print(*r, flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
