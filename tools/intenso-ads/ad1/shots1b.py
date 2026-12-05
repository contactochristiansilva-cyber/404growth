"""Anuncio 1 · tramo 1, versión rápida: planos extra para cortar cada 0,4–0,7 s.
Uso: AK=<clave> python3 shots1b.py <carpeta> [ids...]"""
import os, sys, concurrent.futures as cf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import am
from shots1 import STYLE

SAU = ("Dior Sauvage Eau de Parfum (thick rectangular glass fading from clear to deep blue-black, heavy black magnetic cap, "
       "'SAUVAGE' and 'Dior' printed on the front)")
MAN = ("The man's face is cropped out of frame or turned away (we only see jaw, neck, shoulder, hands); no recognisable person.")
SHOTS = {
    'S1': f"Extreme macro close-up of the top edge of a bottle of {SAU}: the heavy black cap and the thick glass shoulder, "
          "a single golden highlight sliding along the glass edge, abstract and luxurious",
    'S2': f"Macro close-up of the atomizer of a bottle of {SAU} releasing a fine cloud of perfume mist, the mist backlit by warm golden light, "
          "droplets glittering in the air, black background, high-speed photography",
    'S3': f"Inside a dark luxury perfume boutique, on a black lacquer counter: a bottle of {SAU} next to its black box, "
          "a man's hand sliding a plain matte black payment card (no logos, no numbers) across the counter, golden spotlights, expensive moment",
    'S4': f"A man in an open black shirt in a dark bathroom spraying a bottle of {SAU} onto his neck, seen from the side, close-up of neck, "
          f"jaw and hand, warm golden lamp light, mirror reflections. {MAN}",
    'S5': f"A bottle of {SAU} on a dark wooden nightstand next to a steel wristwatch, keys and a folded leather wallet, early morning golden light "
          "through blinds drawing stripes across the scene, lived-in intimate mood",
    'S6': "A long illuminated shelf in a dark luxury perfume boutique lined with the world's best-selling designer perfumes, real exact retail bottles: "
          "Dior Sauvage, Chanel N°5, Bleu de Chanel, Carolina Herrera Good Girl, YSL Libre, Paco Rabanne 1 Million, Lancôme La Vie Est Belle, "
          "golden spotlights from above, shallow depth of field, rows receding into the dark",
    'S8': f"Extreme close-up of a man's index finger pressing the top of a bottle of {SAU} just once, the first burst of mist leaving the nozzle, "
          "golden rim light, black background, tension",
    'S9': f"A man's hands carefully putting a bottle of {SAU} back into its black box inside an open dark wooden wardrobe drawer, "
          f"as if saving it for a special occasion, warm golden light from the side, a folded white shirt nearby. {MAN}",
}

if __name__ == '__main__':
    out = sys.argv[1]; ids = sys.argv[2:] or list(SHOTS)
    os.makedirs(out, exist_ok=True); b0 = am.balance()

    def one(i):
        f = os.path.join(out, i + '.png')
        if os.path.exists(f):
            return i, 'ya estaba'
        try:
            return i, am.run('gemini-3-pro-image-preview', SHOTS[i] + '. ' + STYLE, [], '9:16', '2K', f)
        except Exception as e:
            return i, 'ERROR ' + str(e)[:200]

    with cf.ThreadPoolExecutor(8) as ex:
        for r in ex.map(one, ids):
            print(*r, flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
