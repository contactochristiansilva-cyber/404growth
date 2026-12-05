"""Anuncio 1 · resto: B-rolls con Kling v3 desde N*/C*. Uso: AK=<clave> python3 vids1r.py <img> <vid> [ids]"""
import os, sys, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vids1, am
V = {
    'K9': ('N1', "The smartphone screen under the perfume bottle lights up brighter and pulses softly as notifications arrive, its glow flickering on the glass. "
                 "Very slow push-in. The bottle and its label stay perfectly unchanged."),
    'K10': ('C03', "The trail of golden smoke curls slowly upward behind the perfume bottle, warm light breathes, very slow push-in. "
                   "The bottle and its label stay perfectly unchanged."),
    'K11': ('C05', "Very slow push-in into the open box, warm candle light flickers gently over the bottle and the two small gift vials. "
                   "Everything stays unchanged, no hands."),
    'K12': ('C06', "The fine perfume mist drifts and sparkles in the golden backlight in slow motion over the open hand, the hand relaxes slightly."),
    'K13': ('N2', "Slow push-in between the two perfume bottles, a soft golden light sweep passes across both glasses from left to right. "
                  "Both bottles and labels stay perfectly unchanged."),
}
vids1.VIDS.clear(); vids1.VIDS.update(V)
if __name__ == '__main__':
    imgd, out = sys.argv[1], sys.argv[2]; ids = sys.argv[3:] or list(V); os.makedirs(out, exist_ok=True); b0 = am.balance()
    def one(i):
        f = os.path.join(out, i + '.mp4')
        if os.path.exists(f): return i, 'ya estaba'
        try: src, pr = V[i]; return i, vids1.wait(vids1.submit(os.path.join(imgd, src + '.png'), pr), f)
        except Exception as e: return i, 'ERROR ' + str(e)[:300]
    with cf.ThreadPoolExecutor(5) as ex:
        for r in ex.map(one, ids): print(*r, flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
