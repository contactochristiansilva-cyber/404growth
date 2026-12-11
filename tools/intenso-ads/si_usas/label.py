"""Rótulo «Nº 196» encima del frasco de Intenso de un plano B (caja de pega_intenso.py, <plano>.json).
Letra Inter SemiBold; blanca con sombra suave si el fondo es oscuro, casi negra si es claro.
Uso: label.py <plano.png> <texto> <salida.png>"""
import sys, json
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageStat
src, txt, out = sys.argv[1:4]
x, y, w, h = json.load(open(src.rsplit('.', 1)[0] + '.json'))[0]
im = Image.open(src).convert('RGB'); W, H = im.size
f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 84)
d = ImageDraw.Draw(im); bb = d.textbbox((0, 0), txt, font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
cx = x + w / 2; ty = y - 70 - th; tx = int(min(max(cx - tw / 2, 30), W - tw - 30))
lum = ImageStat.Stat(im.crop((tx - 20, int(ty) - 20, tx + tw + 20, int(ty) + th + 30)).convert('L')).mean[0]
dark = False  # siempre blanco, igual en todo el anuncio
col = (24, 22, 20) if dark else (255, 255, 255)
sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).text((tx, ty - bb[1] + 3), txt, font=f, fill=150 if not dark else 60)
sh = sh.filter(ImageFilter.GaussianBlur(6)); shadow_col = (0, 0, 0) if not dark else (255, 255, 255)
im.paste(Image.new('RGB', im.size, shadow_col), (0, 0), sh)
ImageDraw.Draw(im).text((tx, ty - bb[1]), txt, font=f, fill=col)
im.save(out); print(out, 'fondo', round(lum), 'oscuro' if dark else 'claro')
