"""Revisión del 6/12/2026 (comentarios de Intenso): planos nuevos SIN frascos de Intenso.
Los frascos de Intenso salen solo de sus fotos reales (Archivos de Shopify); la IA solo hace perfumes de marca o frascos lisos.
- W1: frasco liso sin tapón que pulveriza en la muñeca (sustituye a la «niebla» sin frasco y al pulverizado con tapón).
- W2: un Sauvage SIN tapón (el tapón, en la mesa) que pulveriza.
- W3: la mano guarda el Sauvage (tapado) en un cajón («me guardas para los sábados»).
- W4: mujer con los ojos cerrados oliendo su muñeca («piensa en tu perfume favorito»).
- P2b: P2 sin el frasco inventado de la mesa.
Uso: AK=<clave> python3 shots_v2.py <carpeta img>"""
import os, sys, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..'), H]
import am
from shots1 import STYLE
from shots1b import SAU

PLAIN = ("a plain simple rectangular clear glass perfume bottle with light amber perfume inside, no label, no text, no logo, "
         "its cap is OFF (no cap anywhere on it), only a small black spray pump on top")
S = {
    'W1': ("Close-up of a woman's hands: one hand holds " + PLAIN + ", her index finger pressing the pump, a fine golden mist sprays "
           "onto the inner wrist of her other hand; dark warm studio, the bottle and wrist in the upper half of the frame, face not visible", []),
    'W2': ("Close-up of a man's hand holding " + SAU + " with its heavy black cap REMOVED and lying on the dark marble table next to it, "
           "so the small black spray pump is visible on top of the bottle; his index finger rests on the pump about to spray toward his neck; "
           "only his jaw and neck visible, face out of frame; the bottle in the upper half of the frame", []),
    'W3': ("A man's hand placing " + SAU + " (cap on) into an open dark wooden dresser drawer lined with black velvet, warm lamplight "
           "in a dark bedroom at night, the drawer and bottle in the upper half of the frame, only the hand and forearm visible", []),
    'W4': ("Close-up of an elegant woman (a generic model, not any real person) with her eyes closed, softly smelling the inside of her "
           "wrist, a dreamy blissful expression, warm golden light on her face, dark background; no bottle in the frame", []),
}
EDIT = {
    'P2b': ("Edit of the reference image: remove the perfume bottle from the small table on the left, leaving the table empty; "
            "keep everything else exactly the same", ['P2']),
}


def run(i, p, refs, out):
    f = os.path.join(out, i + '.png')
    if not os.path.exists(f):
        am.run('gemini-3-pro-image-preview', p + ('' if i in EDIT else '. ' + STYLE), [os.path.join(out, r + '.png') for r in refs],
               '9:16', '2K', f)
    return i, f


if __name__ == '__main__':
    out = sys.argv[1]; b0 = am.balance()
    with cf.ThreadPoolExecutor(5) as ex:
        fs = [ex.submit(run, i, *v, out) for i, v in {**S, **EDIT}.items()]
        for f in fs:
            try: print(*f.result(), flush=True)
            except Exception as e: print('ERROR', str(e)[:200])
    print('gastado %.3f $' % (b0 - am.balance()))
