"""Revisión del 6/12/2026: B-rolls nuevos con Kling v3, solo de perfumes de marca o frascos lisos (nunca de Intenso).
Uso: AK=<clave> python3 vids_v2.py <img> <vid> [ids]"""
import os, sys, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vids1, am
V = {
    'K23': ('W1', "Her index finger presses the spray pump once and a fine golden mist sprays onto her wrist in slow motion; the mist drifts "
                  "and glows in the warm light. The plain glass bottle keeps its exact shape, it has no cap and no label."),
    'K24': ('W2', "His index finger presses the black spray pump once and a fine mist sprays out toward his neck in slow motion. "
                  "The cap stays lying on the table. The bottle and its printed lettering stay unchanged."),
    'K25': ('W3', "The hand gently sets the perfume bottle down inside the drawer, lets go and slowly pushes the drawer closed. "
                  "Warm lamplight. The bottle and its printed lettering stay unchanged."),
    'K26': ('C2', "Slow cinematic orbit around the stiletto-shaped perfume bottle, a soft golden light glint slides along the glass "
                  "and the gold heel. The bottle keeps its exact shape and stays perfectly unchanged."),
    'K27': ('W4', "She slowly breathes in the scent of her wrist with her eyes closed, a gentle smile appears; warm golden light, "
                  "very slow push-in. Natural, subtle movement."),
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
