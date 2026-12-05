"""Anuncio 1 «Tenemos que hablar» · tramo 1 (0–9 s): imágenes de referencia con perfumes reales.
Uso: AK=<clave> python3 shots1.py <carpeta> [ids...]"""
import os, sys, concurrent.futures as cf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import am

STYLE = ("Vertical 9:16 photorealistic cinematic still from a high-end fragrance commercial. Low-key lighting, deep blacks, "
         "warm shadows, palette of black, espresso brown, cinnamon and burnished gold, soft golden rim light, subtle film grain, "
         "shallow depth of field, shot on 85mm. The perfume bottle is the real, exact retail product with its real shape, cap, "
         "colours and printed brand lettering, sharp and accurate. Main subject in the centre-upper part of the frame. "
         "No added text, no captions, no watermark, no price tags. No pink.")
SHOTS = {
    'I1': "A single bottle of Dior Sauvage Eau de Parfum (100 ml, thick rectangular glass fading from clear to deep blue-black, "
          "heavy black magnetic cap, 'SAUVAGE' and 'Dior' printed on the front) standing alone on a dark marble vanity, facing the camera "
          "like a person about to talk, one warm golden spotlight on it, a dark mirror behind, tense intimate mood",
    'C1': "A bottle of Chanel N°5 Eau de Parfum (the classic rectangular faceted glass bottle with the square cap and the white CHANEL N°5 label) "
          "on a black lacquer surface, golden light raking from the side, dark background",
    'C2': "A bottle of Carolina Herrera Good Girl Eau de Parfum (the deep midnight-blue stiletto-heel shaped bottle with a gold heel) "
          "standing on a dark velvet surface, golden backlight, dark background",
    'C3': "A bottle of Bleu de Chanel Eau de Parfum (dark blue rectangular glass bottle with the magnetic cap and BLEU DE CHANEL lettering) "
          "on wet black slate, warm golden reflections, dark background",
    'C4': "A bottle of Yves Saint Laurent Libre Eau de Parfum: the real squared frosted-glass bottle with orange-gold juice, "
          "the gold YSL cassandre logo fixed on top of the black cap, small white 'LIBRE' and 'YVES SAINT LAURENT' lettering, "
          "standing on black marble, soft golden light, dark background",
    'I2': "A bottle of Maison Francis Kurkdjian Baccarat Rouge 540 Extrait (the faceted crystal-like bottle with amber-red juice and the gold cap) "
          "displayed alone inside an illuminated glass vitrine of a dark luxury perfume boutique, brass details, golden spotlight from above, "
          "very exclusive and expensive atmosphere",
    'I3': "A man's hand with a dark watch and a black shirt cuff gently picking up a bottle of Dior Sauvage Eau de Parfum from a dark marble vanity, "
          "close-up, warm golden lamp light, intimate morning-routine feeling",
    'I4': "A bottle of Dior Sauvage Eau de Parfum almost empty, only a few last drops of perfume left at the bottom, lying flat on its side "
          "on top of a dark marble vanity top (resting on the surface, not floating), its black cap lying next to it on the marble, "
          "the last drops pooled at the low side of the glass, melancholic warm golden light from a window behind, close-up at table level",
}

if __name__ == '__main__':
    out = sys.argv[1]; ids = sys.argv[2:] or list(SHOTS)
    os.makedirs(out, exist_ok=True)
    b0 = am.balance()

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
