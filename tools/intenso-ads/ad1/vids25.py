"""Anuncios 2–5: B-rolls con Kling v3. Uso: AK=<clave> python3 vids1r.py <img> <vid> [ids]"""
import os, sys, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vids1, am
V = {
    'K14': ('C04', "Very slow push-in on the three perfume bottles, gold dust drifts in the warm side light. Bottles and labels stay perfectly unchanged."),
    'K15': ('C10', "Very slow push-in, the golden Christmas bokeh lights twinkle softly behind the perfume bottle with its gold ribbon. Bottle and label unchanged."),
    'K16': ('N4b', "The hands gently bring the open box a little closer to the camera, warm hallway light. The box, bottles, decants and card stay unchanged."),
    'K17': ('G1', "The model slowly turns her head toward the camera with a confident look, her hand stays on the pedestal; golden light breathes. "
                  "The perfume bottle and its box stay perfectly unchanged."),
    'K18': ('G5', "A soft golden light sweep glides across the plain glass bottle from left to right, very slow push-in. The bottle stays unchanged."),
    'K19': ('M1', "The man slowly raises his chin and looks into the camera, golden haze drifts; his hand stays on the pedestal. "
                  "The perfume bottle and its box stay perfectly unchanged."),
    'K20': ('M6', "A soft golden light sweep glides across the plain glass bottle from left to right, very slow push-in toward the bottle. The bottle stays unchanged."),
    'K21': ('A5-1', "The man on the sofa plays intensely with the game controller, the TV light flickers in cold blue and warm tones on him; "
                    "the TV screen shows only abstract blurred light, no recognisable game."),
    'K22': ('P1', "The hands press the controller buttons quickly and intensely, the cold blue TV glow flickers. The controller stays plain with no logos."),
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
