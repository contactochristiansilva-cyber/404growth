"""Anuncios «Si usas este…» (11/12/2026). Planos con Nano Banana Pro (Apimart).
A<n>: el frasco original (IA) con una mano que va a cogerlo. B<n>: el original y un frasco de Intenso al lado (la IA lo pinta
solo para que la luz y la sombra encajen; después pega_intenso.py pone encima el frasco REAL de su foto). G: grupo.
Uso: AK=<clave> python3 shots.py <carpeta img> <h|m> [A|B|G] [ids]"""
import os, sys, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..')]
import am

SET = {
    'h': ("Vertical 9:16 photorealistic still from a premium fragrance social media ad. Warm natural daylight from a window on the left, "
          "soft realistic shadows, a warm walnut wooden sideboard top, softly blurred warm beige living-room background with a brass lamp "
          "and a green plant, shallow depth of field, rich warm tones, shot on 35mm, highly detailed, no text overlays, no watermark"),
    'm': ("Vertical 9:16 photorealistic still from a premium fragrance social media ad. Soft warm natural daylight from a window on the left, "
          "soft realistic shadows, a light cream travertine vanity top, softly blurred cream bedroom background with linen curtains and a vase "
          "of dried flowers, shallow depth of field, airy warm tones, shot on 35mm, highly detailed, no text overlays, no watermark"),
}
HAND = {'h': "a man's hand", 'm': "a woman's hand with a natural nude manicure"}
P = {
    'h': [
        ('TV', "a bottle of Tom Ford Tobacco Vanille Eau de Parfum (Private Blend): square bottle of thick dark brown tinted glass with dark amber "
               "liquid, a square dark brown cap, and a gold metal plaque label reading 'TOM FORD' and 'TOBACCO VANILLE'"),
        ('AT', "a bottle of Montale Arabians Tonka Eau de Parfum: rounded-shoulder flask in glossy black, decorated with an ornate gold floral "
               "filigree print and the word MONTALE in gold on the front, a gold metal spray neck with a small gold chain charm"),
        ('AL', "a bottle of Parfums de Marly Althair Eau de Parfum: opaque burnt-orange caramel lacquered glass with rounded shoulders, an embossed "
               "coat of arms with two rearing horses on the front, a tall polished silver cap"),
        ('AA', "a bottle of Creed Absolu Aventus Eau de Parfum: black glass bottle with rounded shoulders and a black cap, a dark silver CREED logo "
               "and the words ABSOLU AVENTUS with a small silver horseman emblem on the front"),
    ],
    'm': [
        ('BR', "a bottle of Maison Francis Kurkdjian Baccarat Rouge 540 Extrait de Parfum: square crystal bottle of deep red tinted glass, a gold "
               "square faceted cap, and a gold-framed label reading 'Maison Francis Kurkdjian Paris' and 'Baccarat Rouge 540' in script"),
        ('DE', "a bottle of Parfums de Marly Delina Eau de Parfum: curvy soft pink opaque bottle with fluted sides, an embossed coat of arms with "
               "two rearing horses, a small silver tassel charm at the neck and a polished silver cap"),
        ('YB', "a bottle of Kayali Yum Boujee Marshmallow 81: rectangular pastel pink glass bottle with rounded edges, KAYALI printed in large white "
               "letters on the front, a gold collar and a faceted clear crystal cap"),
        ('EP', "a bottle of Xerjoff Erba Pura: turquoise teal opaque bottle with a faceted rounded body, a small gold square plate with a stylised "
               "X on the front, and a tall ornate gold cap"),
    ],
}
INT = ("a tall slim rectangular clear glass perfume bottle with pale golden perfume, a black spray pump cap, and a black label with a gold "
       "S-shaped logo and the word INTENSO, exactly like the bottle in the last reference image")


def prompts(g):
    st, hand = SET[g], HAND[g]; out = {}
    for i, (k, d) in enumerate(P[g], 1):
        out[f'A{i}'] = (f"Close shot of {d}, standing alone on the table in the center of the frame, the bottle about 45% of the frame height, "
                        f"label facing the camera, the real product design reproduced faithfully. {hand} enters from the right side of the frame, "
                        f"fingers open, about to grasp the bottle but not touching it yet. Only the hand and wrist, no face. {st}", [])
        out[f'B{i}'] = (f"Same scene, table, background and light as the first reference image, but without the hand and with the camera a little "
                        f"farther back: on the left half stands {d}; on the right half, at the same distance from the camera and about the same "
                        f"height, stands {INT}. Both bottles side by side on the table, labels facing the camera, a natural gap between them, "
                        f"both fully visible, each about 40% of the frame height, the bottles in the middle of the frame. {st}",
                        [f'A{i}', 'REF_INT'])
    names = ', '.join(d.split(':')[0][2:] for _, d in P[g])
    out['G'] = (f"Same table, background and light as the first reference image. Back row on the table: four perfume bottles side by side: {names}"
                f" (reproduce each real design faithfully: they are the bottles shown in reference images 1 to 4). Front row, closer to the camera: four identical copies of "
                f"{INT}. There are exactly FOUR (4) of these identical bottles in the front row, one in front of each designer bottle, evenly spaced, "
                f"all labels facing the camera, all fully visible and not overlapping each other. Straight-on frontal view at table height, the "
                f"tabletop running horizontally across the frame, the whole group of eight bottles centred in the frame. {st}", ['A1', 'A2', 'A3', 'A4', 'REF_INT'])
    return out


def run(i, p, refs, imgd, ref_int):
    f = os.path.join(imgd, i + '.png')
    if os.path.exists(f): return i, 'ya estaba'
    rr = [ref_int if r == 'REF_INT' else os.path.join(imgd, r + '.png') for r in refs]
    return i, am.run('gemini-3-pro-image-preview', p, rr, '9:16', '2K', f)


if __name__ == '__main__':
    imgd, g = sys.argv[1], sys.argv[2]; kind = sys.argv[3] if len(sys.argv) > 3 else 'A'; ids = sys.argv[4:]
    ref_int = os.path.join(os.path.dirname(imgd.rstrip('/')), 'real', 'intenso-estudio-nicho.jpg')
    pr = {k: v for k, v in prompts(g).items() if k.startswith(kind) and (not ids or k in ids)}
    b0 = am.balance()
    with cf.ThreadPoolExecutor(4) as ex:
        for f in [ex.submit(run, i, *v, imgd, ref_int) for i, v in pr.items()]:
            try: print(*f.result(), flush=True)
            except Exception as e: print('ERROR', str(e)[:300], flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
