"""Revisión del 6/12/2026 (2), Kling v3 en Apimart:
- K28: el frasco de Intenso de 100 ml (Y2, editado de su foto real) pulveriza; cámara fija, solo se mueve la bruma.
  Después fija_frasco.py pega en cada fotograma el frasco de Y2, para que no cambie ni un píxel de su forma ni del logo.
- K29: «me guardas para los sábados» sin el cajón que no cierra: la mano deja el Sauvage (tapado) en la balda de un armario
  abierto con sitio de sobra y retira la mano. Nada se cierra delante del frasco.
Uso: AK=<clave> python3 vids_v3.py <img> <vid> [ids]"""
import os, sys, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..'), H]
import vids1, am
from shots1 import STYLE
from shots1b import SAU

W5 = ("A man's hand placing " + SAU + " (with its cap on) onto a wooden shelf inside an open dark walnut wardrobe at night, "
      "lots of free space around and above the bottle, folded dark sweaters on the shelf beside it, warm lamplight from the room, "
      "only the hand and forearm visible, the bottle in the upper half of the frame")
V = {
    'K28': ('Y2', "Locked-off static camera, the hand and the perfume bottle stay completely still. Only the fine golden perfume mist "
                  "keeps spraying out of the pump nozzle to the right in slow motion and drifts and glows in the light. "
                  "The bottle keeps its exact shape, logo and lettering; nothing else changes."),
    'K29': ('W5', "The hand gently sets the perfume bottle down on the shelf, lets go and slowly pulls back out of frame. "
                  "Static camera, warm lamplight. The bottle and its printed lettering stay unchanged; nothing closes."),
}
vids1.VIDS.clear(); vids1.VIDS.update(V)
if __name__ == '__main__':
    imgd, out = sys.argv[1], sys.argv[2]; ids = sys.argv[3:] or list(V); os.makedirs(out, exist_ok=True); b0 = am.balance()
    w5 = os.path.join(imgd, 'W5.png')
    if 'K29' in ids and not os.path.exists(w5):
        print('W5', am.run('gemini-3-pro-image-preview', W5 + '. ' + STYLE, [], '9:16', '2K', w5), flush=True)
    def one(i):
        f = os.path.join(out, i + '.mp4')
        if os.path.exists(f): return i, 'ya estaba'
        try: src, pr = V[i]; return i, vids1.wait(vids1.submit(os.path.join(imgd, src + '.png'), pr), f)
        except Exception as e: return i, 'ERROR ' + str(e)[:300]
    with cf.ThreadPoolExecutor(2) as ex:
        for r in ex.map(one, ids): print(*r, flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
