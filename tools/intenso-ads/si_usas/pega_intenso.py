"""Pone el frasco REAL de Intenso (recortado de su foto de estudio) encima del que pintó la IA en un plano.
Así la luz, la sombra y el sitio los decide la escena, pero la forma, el tapón y el logo son los de la foto real, sin tocar.
Busca cada frasco por correlación (varias escalas) dentro de las zonas dadas, lo tapa con el real a esa escala y ajusta
solo un poco el brillo y el color global del recorte (sin deformar nada).
Uso: pega_intenso.py <recorte.png> <plano.png> <salida.png> <zona x0,y0,x1,y1 en fracciones> [<zona> …]"""
import sys
import numpy as np, cv2

import json
cut_p, src_p, out_p = sys.argv[1:4]; boxes = []; zones = [tuple(map(float, z.split(','))) for z in sys.argv[4:]] or [(0.45, 0.2, 1, 1)]
cut = cv2.imread(cut_p, cv2.IMREAD_UNCHANGED); a = cut[..., 3]
ys, xs = np.where(a > 128); cut = cut[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
img = cv2.imread(src_p); H, W = img.shape[:2]; out = img.copy()
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
ct = cv2.cvtColor(cut[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32); cm = (cut[..., 3] > 128).astype(np.float32)
for (x0, y0, x1, y1) in zones:
    X0, Y0, X1, Y1 = int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H); R = g[Y0:Y1, X0:X1]
    best = (-1, None)
    import os
    for s in np.linspace(float(os.environ.get("S0", 0.12)), float(os.environ.get("S1", 0.85)), 60):
        th, tw = int(ct.shape[0] * s), int(ct.shape[1] * s)
        if th >= R.shape[0] or tw >= R.shape[1] or th < 40: continue
        t = cv2.resize(ct, (tw, th), interpolation=cv2.INTER_AREA); m = cv2.resize(cm, (tw, th), interpolation=cv2.INTER_AREA)
        r = cv2.matchTemplate(R, t, cv2.TM_CCOEFF_NORMED, mask=m)
        r[~np.isfinite(r)] = -1; _, v, _, loc = cv2.minMaxLoc(r)
        if v > best[0]: best = (v, (s, loc[0] + X0, loc[1] + Y0, tw, th))
    v, (s, x, y, tw, th) = best
    c = cv2.resize(cut, (tw, th), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    al = (c[..., 3:4].astype(np.float32) / 255.0)
    # ajuste suave de brillo y color: medias de la escena en el frasco pintado frente a las del recorte (solo el 60 %)
    bg = out[y:y + th, x:x + tw].astype(np.float32); m3 = al[..., 0] > 0.5
    lab_c = cv2.cvtColor(c[..., :3], cv2.COLOR_BGR2LAB).astype(np.float32); lab_b = cv2.cvtColor(bg.astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)
    d = (lab_b[m3].mean(0) - lab_c[m3].mean(0)) * 0.6; d[0] = np.clip(d[0], -25, 25)
    lab_c = np.clip(lab_c + d, 0, 255).astype(np.uint8); cc = cv2.cvtColor(lab_c, cv2.COLOR_LAB2BGR).astype(np.float32)
    out[y:y + th, x:x + tw] = (cc * al + bg * (1 - al)).astype(np.uint8)
    boxes.append([x, y, tw, th])
    print(f'zona {x0},{y0}: corr {v:.3f} escala {s:.3f} caja {x},{y},{tw}x{th}')
cv2.imwrite(out_p, out); json.dump(boxes, open(out_p.rsplit('.', 1)[0] + '.json', 'w'))
