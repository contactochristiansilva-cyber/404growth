"""Anuncio 1 · tramo 1 rápido: B-rolls extra con Kling v3 desde los planos S*. Uso: AK=<clave> python3 vids1b.py <img> <vid> [ids]"""
import os, sys, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vids1, am
vids1.VIDS.clear()
vids1.VIDS.update({
    'K5': ('S8', "The finger presses the atomizer once: a burst of fine perfume mist shoots out and spreads in the golden backlight in slow motion. "
                 "The bottle stays perfectly still and its label unchanged."),
    'K6': ('S9', "The man slowly lowers the perfume bottle into its black box inside the drawer, then the drawer starts to slide closed. "
                 "Warm side light. The bottle and its label stay unchanged."),
    'K7': ('S4', "The man sprays the perfume onto his neck once, a soft mist catches the warm light, he slightly turns his head away. "
                 "The bottle and its label stay unchanged. His face stays out of frame."),
    'K8': ('S6', "Slow lateral dolly along the illuminated boutique shelf, golden light glints move across the glass bottles. "
                 "All bottles and labels stay perfectly unchanged."),
})
if __name__ == '__main__':
    imgd, out = sys.argv[1], sys.argv[2]; ids = sys.argv[3:] or list(vids1.VIDS)
    os.makedirs(out, exist_ok=True); b0 = am.balance()
    def one(i):
        f = os.path.join(out, i + '.mp4')
        if os.path.exists(f): return i, 'ya estaba'
        try:
            src, pr = vids1.VIDS[i]; return i, vids1.wait(vids1.submit(os.path.join(imgd, src + '.png'), pr), f)
        except Exception as e: return i, 'ERROR ' + str(e)[:300]
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, ids): print(*r, flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
