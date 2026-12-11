"""Hoja de contacto: sheet.py <salida.jpg> <ancho> <img…>"""
import sys, os
from PIL import Image, ImageDraw
out, w = sys.argv[1], int(sys.argv[2]); fs = [f for f in sys.argv[3:] if os.path.exists(f)]
ims = []
for f in fs:
    im = Image.open(f).convert('RGB'); h = round(im.height * w / im.width); im = im.resize((w, h))
    ImageDraw.Draw(im).text((8, 8), os.path.basename(f), fill=(255, 0, 0)); ims.append(im)
H = max(i.height for i in ims); c = Image.new('RGB', ((w + 8) * len(ims), H), 'white')
for k, im in enumerate(ims): c.paste(im, ((w + 8) * k, 0))
c.save(out, quality=86); print(out, c.size)
