"""Revisión del 6/12/2026 (2): el frasco que pulveriza tiene que ser el de Intenso, el de 100 ml de verdad.
Se parte de su foto real de la tienda (intenso-mano100-esenciales: la mano con el frasco de 100 ml) y Nano Banana Pro
solo cambia el gesto (el índice aprieta el pulsador) y añade la bruma; el frasco se pide idéntico y se compara con el original.
Después vids_v3.py lo anima con Kling con la cámara fija y fija_frasco.py vuelve a pegar el frasco de la foto en cada fotograma.
Uso: AK=<clave> python3 spray_v3.py <carpeta real/> <carpeta img/>"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..'), H]
import am

P = ("Edit of the first reference photo, vertical 9:16: extend the same bathroom background a little above and below so it fills a "
     "tall frame. Keep the hand, the bottle and everything else exactly as in the photo, except: the index finger of the same hand "
     "now rests on top of the black spray pump and presses it down, and a fine, soft, golden-tinted perfume mist sprays out of the "
     "pump nozzle horizontally to the right, catching the light. The bottle is EXACTLY the Intenso 100 ml bottle of the references: "
     "tall rectangular clear glass with a perfectly square cross-section and thick glass base, light amber perfume inside, the black "
     "Intenso S-logo with the word INTENSO printed on the front, a black ribbed spray pump with no cap. Do not change its shape, "
     "proportions, logo, label position or liquid level. No other text, no other objects, no pink.")


if __name__ == '__main__':
    real, out = sys.argv[1], sys.argv[2]; b0 = am.balance()
    refs = [os.path.join(real, 'intenso-mano100-esenciales.jpg'), os.path.join(real, 'intenso-estudio-esenciales.jpg')]
    for i in ('Y1', 'Y2'):
        f = os.path.join(out, i + '.png')
        if not os.path.exists(f):
            print(i, am.run('gemini-3-pro-image-preview', P, refs, '9:16', '2K', f), flush=True)
    print('gastado %.3f $' % (b0 - am.balance()))
