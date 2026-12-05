"""Anuncios 2–5 de Intenso: planos nuevos.
- Cadenas «desnudamos» (anuncio 3, Good Girl: G1→G6; anuncio 4, Sauvage: M1→M7): cada paso edita la imagen anterior
  (misma cámara, luz y pedestal) quitando una cosa, para encadenarlas con fundidos.
- Sueltos: N4 (el pedido llega a casa), P1 (mando de consola), P2 (sale a la calle).
Uso: AK=<clave> python3 shots25.py <carpeta img>"""
import os, sys, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..'), H]
import am
from shots1 import STYLE
from shots1b import SAU
from broll import R_ESTUDIO, R_RECIBES, KEEP_INTENSO

GG = ("a bottle of Carolina Herrera Good Girl Eau de Parfum (the real deep midnight-blue glass bottle shaped like a stiletto high heel, "
      "with the gold metallic heel)")
SAME = "Edit of the reference image: keep exactly the same camera angle, framing, lighting, pedestal, background and everything else, "
PED = ("standing on a black marble pedestal in an empty dark studio, the pedestal top at about 40% of the frame height, "
       "warm golden spotlight from above, golden haze")
CHAINS = {
    'G': [
        ('G1', f"An elegant female fashion model in a black satin evening dress (a generic model, not any real person or celebrity) posing "
               f"next to {GG} and its black and gold retail box, both {PED}; her hand rests on the pedestal, luxury perfume campaign look"),
        ('G2', SAME + "but the model is completely removed: nobody in the frame, the bottle and its box remain on the pedestal"),
        ('G3', SAME + "but the retail box is removed: only the bottle remains on the pedestal"),
        ('G4', SAME + "but the bottle glass is completely clear and colourless instead of midnight blue, same stiletto shape and gold heel, "
                      "light amber perfume visible inside"),
        ('G5', SAME + "but the stiletto-shaped bottle is replaced by a plain simple rectangular clear glass bottle with a plain black spray cap, "
                      "the same light amber perfume inside, no label, no text, no logo"),
        ('G6', SAME + "but the plain bottle is replaced by the Intenso perfume bottle from the second reference photo." + KEEP_INTENSO),
    ],
    'M': [
        ('M1', f"A handsome male model in an open black shirt (a generic model, not any real person or celebrity; his face partly in shadow) "
               f"posing next to {SAU} and its black retail box, both {PED}; his hand rests on the pedestal, luxury perfume campaign look"),
        ('M2', SAME + "but the man is completely removed: nobody in the frame, the bottle and its box remain on the pedestal"),
        ('M3', SAME + "but the retail box is removed: only the bottle remains on the pedestal"),
        ('M4', SAME + "but the heavy black cap is removed: the bottle stands uncapped, showing its small black spray pump"),
        ('M5', SAME + "but the glass is completely clear and colourless instead of the blue-black gradient, light amber perfume visible inside; "
                      "same shape and the same printed lettering"),
        ('M6', SAME + "but all printed lettering is removed from the bottle: a plain clear glass bottle with no text, no logo"),
        ('M7', SAME + "but the plain bottle is replaced by the Intenso perfume bottle from the second reference photo." + KEEP_INTENSO),
    ],
}
SINGLES = {
    'N4': ("Hands receiving an Intenso shipping box at the front door of a warm, dimly lit home at dusk, golden hallway light behind, "
           "the box in the upper half of the frame, dark tones. The box is exactly like the reference; no other text anywhere" + KEEP_INTENSO,
           [R_RECIBES]),
    'P1': ("Close-up of a young man's hands tightly gripping a plain black game controller with no logos, lit only by the cold blue glow "
           "of a TV screen off-frame in a dark living room at night, intense, the controller in the upper half of the frame", []),
    'P2': ("A young man seen from behind opening his front door and stepping out into a warm golden evening street, light flooding in, "
           "a fresh new start feeling, cinematic, his face not visible", []),
}


def run(i, p, refs, out):
    f = os.path.join(out, i + '.png')
    if not os.path.exists(f):
        am.run('gemini-3-pro-image-preview', p + '. ' + STYLE, refs, '9:16', '2K', f)
    return f


def chain(name, out):
    prev, log = None, []
    for i, p in CHAINS[name]:
        refs = [prev] if prev else []
        if i in ('G6', 'M7'):
            refs.append(R_ESTUDIO)
        try:
            prev = run(i, p, refs, out); log.append(i)
        except Exception as e:
            log.append(f'{i} ERROR {str(e)[:150]}'); break
    return name, log


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); b0 = am.balance()
    with cf.ThreadPoolExecutor(6) as ex:
        fs = [ex.submit(chain, c, out) for c in CHAINS]
        fs += [ex.submit(lambda i=i: (i, run(i, *SINGLES[i], out))) for i in SINGLES]
        for f in fs:
            print(*f.result(), flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
