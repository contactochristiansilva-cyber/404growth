"""Montador v2 de los anuncios de Intenso (revisión del 6/12/2026, tras los comentarios de Intenso).
Mismo estilo aprobado (un plano por frase, voz de Martin Osborne, subtítulos blancos, música de cine, cierre),
pero el movimiento se dibuja en Python con precisión de subpíxel (el zoompan de ffmpeg redondea a píxeles y «tiembla"),
los clips de Kling (24 fps) se pasan a 30 fps mezclando fotogramas (sin fotogramas repetidos) y se puede fundir un plano con el anterior.

Plano: (inicio, fin, fuente, desde, velocidad, mov[, opciones])
  fuente: 'vid/X.mp4' · 'img/X.png' o 'real/X.jpg' (foto real de Intenso) · 'seq:<carpeta>:<de>:<a>' (grabación de la web)
          · 'xf:A:B' (fundido de la foto A a la B) · 'split:A:B' (A a la izquierda, B a la derecha)
  mov: 'in' (acerca despacio) · 'out' (se abre) · 'none' · 'punch' (entra con un golpe de zoom y se asienta: para los ganchos)
       · 'up' / 'down' (desliza en vertical, para fotos altas)
  opciones: fx, fy (centro del encuadre, 0–1), z0 (zoom de partida), amt (cuánto se mueve, 0.07 por defecto),
            fade (segundos de fundido con el plano anterior), grade (False para no tocar el color), shade (oscurece arriba y abajo)
Uso: from montaje2 import render; render(carpeta, AD, salida)"""
import os, subprocess, glob, json, re
import numpy as np, cv2

FPS, W, H = 30, 1080, 1920


def ease(p):
    p = min(max(p, 0.0), 1.0)
    return p * p * (3 - 2 * p)


def ease_out(p):
    p = min(max(p, 0.0), 1.0)
    return 1 - (1 - p) ** 3


def load(path):
    im = cv2.imread(path, cv2.IMREAD_COLOR)
    if im is None:
        raise FileNotFoundError(path)
    return im


def prep(im):
    """Reescala la fuente para que cubra 1,35x el lienzo (margen para mover), con INTER_AREA."""
    h, w = im.shape[:2]; k = max(W / w, H / h) * 1.35
    if k < 1:
        im = cv2.resize(im, (round(w * k), round(h * k)), interpolation=cv2.INTER_AREA)
    elif k > 1:
        im = cv2.resize(im, (round(w * k), round(h * k)), interpolation=cv2.INTER_CUBIC)
    return im


def cam(o, kind, p):
    """Zoom y centro (fracciones de la fuente) en el progreso p (0–1) del plano."""
    if 'path' in o:   # ((z, fx, fy) al empezar, (z, fx, fy) al acabar): viaje suave de un encuadre a otro
        (za, xa, ya), (zb, xb, yb) = o['path']; e = ease(p)
        return za + (zb - za) * e, xa + (xb - xa) * e, ya + (yb - ya) * e
    z0, amt = o.get('z0', 1.0), o.get('amt', 0.07)
    fx, fy = o.get('fx', 0.5), o.get('fy', 0.5)
    if kind == 'in':
        z = z0 * (1 + amt * ease(p) * 0.5 + amt * 0.5 * p)
    elif kind == 'out':
        z = z0 * (1 + amt * 1.6 * (1 - ease_out(p)))
    elif kind == 'punch':
        z = z0 * (1 + 0.16 * (1 - ease_out(min(p * 4.0, 1))) + amt * 0.5 * p)
    elif kind in ('up', 'down'):
        z = z0 * (1 + amt * 0.3 * p)
        d = o.get('pan', 0.18) * (ease(p) - 0.5)
        fy = fy - d if kind == 'up' else fy + d
    else:
        z = z0
    return z, fx, fy


def frame_at(src, z, fx, fy):
    """Recorte de la fuente con zoom z centrado en (fx, fy), en subpíxel, a W×H."""
    h, w = src.shape[:2]; base = max(W / w, H / h); s = base * z
    cw, ch = W / s, H / s
    cx = min(max(fx * w, cw / 2), w - cw / 2); cy = min(max(fy * h, ch / 2), h - ch / 2)
    M = np.float32([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]])
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


class Vid:
    """Solo guarda en memoria los fotogramas que usa el plano (un clip entero de Kling ocupa ~750 MB)."""
    def __init__(self, path, ss, sp, dur):
        cap = cv2.VideoCapture(path); self.fps = cap.get(cv2.CAP_PROP_FPS) or 24
        self.i0 = max(int(ss * self.fps) - 1, 0); i1 = int((ss + (dur + 0.5) * sp) * self.fps) + 2
        cap.set(cv2.CAP_PROP_POS_FRAMES, self.i0); self.fr = []
        for _ in range(i1 - self.i0):
            ok, f = cap.read()
            if not ok: break
            self.fr.append(f)
        cap.release(); self.ss, self.sp = ss, sp; self.cache = {}

    def _p(self, k):
        if k not in self.cache:
            if len(self.cache) > 3: self.cache.clear()
            self.cache[k] = prep(self.fr[k])
        return self.cache[k]

    def get(self, t):
        p = (self.ss + t * self.sp) * self.fps - self.i0; i = int(np.floor(p)); a = p - i
        n = len(self.fr); i = min(max(i, 0), n - 1); j = min(i + 1, n - 1)
        A = self._p(i)
        if a < 0.02 or j == i: return A
        return cv2.addWeighted(A, 1 - a, self._p(j), a, 0)


def split(a, b):
    A, B = prep(load(a)), prep(load(b))
    def half(im):
        h, w = im.shape[:2]; s = max((W // 2) / w, H / h)
        r = cv2.resize(im, (round(w * s) + 1, round(h * s) + 1), interpolation=cv2.INTER_AREA)
        y0 = (r.shape[0] - H) // 2; x0 = (r.shape[1] - W // 2) // 2
        return r[y0:y0 + H, x0:x0 + W // 2]
    im = np.concatenate([half(A), half(B)], axis=1)
    im[:, W // 2 - 2:W // 2 + 2] = (230, 230, 230)
    return im


_VIG = None


def grade(f, o):
    global _VIG
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / np.sqrt(2)
        _VIG = (1 - 0.28 * np.clip(r - 0.35, 0, 1) ** 1.5 * 2.2).clip(0.6, 1)[..., None]
    x = f.astype(np.float32)
    if o.get('grade', True):
        x = (x - 128) * 1.05 + 128; x *= _VIG
    if o.get('shade'):
        yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
        sh = 1 - 0.55 * np.clip(1 - yy / 0.22, 0, 1) - 0.6 * np.clip((yy - 0.62) / 0.38, 0, 1)
        x *= sh
    if o.get('grade', True):
        x += np.random.normal(0, 2.2, (H, W, 1)).astype(np.float32)
    return x.clip(0, 255).astype(np.uint8)


def shot_gen(s, D):
    """Devuelve una función i → fotograma (i puede pasar del final, para los fundidos)."""
    a, b, src, ss, sp, kind = s[:6]; o = s[6] if len(s) > 6 else {}
    n = round(b * FPS) - round(a * FPS)
    P = lambda x: os.path.join(D, x)
    if src.startswith('vid/'):
        v = Vid(P(src), ss, sp, (b - a) + 0.5)
        return n, o, lambda i: frame_at(v.get(i / FPS), *cam(o, kind, i / max(n - 1, 1)))
    if src.startswith('rec:'):   # rec:<nombre>:<desde>:<hasta> → grabación fluida de la web (rec3/<nombre>.mp4 + .json)
        _, nm, x0, x1 = src.split(':'); M = json.load(open(P(f'rec3/{nm}.json')))
        T = lambda x: sum(M[t] if t in M else float(t) for t in re.findall(r'[a-z]+|[-+]?\d*\.?\d+', x))
        t0, t1 = T(x0), T(x1); v = Vid(P(f'rec3/{nm}.mp4'), t0, (t1 - t0) / (n / FPS), (b - a) + 0.5)
        return n, o, lambda i: frame_at(v.get(i / FPS), *cam(o, kind, i / max(n - 1, 1)))
    if src.startswith('seq:'):
        _, dd, i0, i1 = src.split(':'); fr = [P(f'{dd}/{k:04d}.jpg') for k in range(int(i0), int(i1) + 1)]
        ims = [prep(load(f)) for f in fr]
        return n, o, lambda i: frame_at(ims[min(int(i / n * len(ims)), len(ims) - 1)], *cam(o, kind, i / max(n - 1, 1)))
    if src.startswith('xf:'):
        _, A, B = src.split(':'); A, B = prep(load(P(A))), prep(load(P(B)))
        c0, c1 = o.get('xf', (0.30, 0.62))
        def g(i):
            p = i / max(n - 1, 1); c = cam(o, kind, p); m = ease((p - c0) / (c1 - c0))
            fa = frame_at(A, *c)
            return fa if m <= 0 else (frame_at(B, *c) if m >= 1 else cv2.addWeighted(fa, 1 - m, frame_at(B, *c), m, 0))
        return n, o, g
    if src.startswith('split:'):
        _, A, B = src.split(':'); im = split(P(A), P(B))
        return n, o, lambda i: frame_at(im, *cam(o, kind, i / max(n - 1, 1)))
    im = prep(load(P(src)))
    return n, o, lambda i: frame_at(im, *cam(o, kind, i / max(n - 1, 1)))


def render_base(D, shots, out, band=(880, 1030)):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    prev = None; total = 0; lum = []
    for s in shots:
        n, o, g = shot_gen(s, D); fd = round(o.get('fade', 0) * FPS)
        for i in range(n):
            f = g(i)
            if prev and i < fd:
                pn, pg = prev; m = ease((i + 1) / (fd + 1))
                f = cv2.addWeighted(pg(pn + i), 1 - m, f, m, 0)
            f = grade(f, o); p.stdin.write(f.tobytes()); total += 1
            lum.append(float(cv2.cvtColor(f[band[0]:band[1]:4, 150:930:4], cv2.COLOR_BGR2GRAY).mean()))
        prev = (n, g)
    p.stdin.close(); p.wait()
    return lum


def bright_ranges(lum, thr=150, k=9):
    """Tramos (s) en que la franja de los subtítulos es clara: ahí el subtítulo va en negro para que se lea."""
    L = np.convolve(np.array(lum), np.ones(k) / k, mode='same'); b = L > thr; out = []; i = 0
    while i < len(b):
        if b[i]:
            j = i
            while j < len(b) and b[j]: j += 1
            if j - i >= 6: out.append((i / FPS, j / FPS))
            i = j
        else: i += 1
    return out


def auto_sfx(shots):
    sx = []
    for s in shots:
        a, b, src = s[:3]; o = s[6] if len(s) > 6 else {}
        if src.startswith('xf:'):
            sx.append(('aud/sfx_whoosh_1.wav', 0.10, 0.9, -24, a + (b - a) * 0.3))
        if src.startswith(('seq:', 'rec:')) and o.get('keys'):
            k0, nk = o['keys']
            sx += [('aud/sfx_tick_1.wav', 0.0, 0.25, -28, a + k0 + 0.16 * i) for i in range(nk)]
    return sx


def render(D, AD, OUT):
    os.chdir(D); tmp = os.path.join(D, 'ed', 'v2_' + AD['id']); os.makedirs(tmp, exist_ok=True)
    shots, END = AD['shots'], AD['end']
    base = os.path.join(tmp, 'base.mp4'); lum = render_base(D, shots, base, AD.get('sub_band', (880, 1030)))
    br = bright_ranges(lum); en = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in br) or '0'
    et = AD['endcard']
    ins = ['-i', base, '-framerate', '30', '-i', AD['subs'] + '/%05d.png', '-loop', '1', '-framerate', str(FPS), '-i', 'img/END.png',
           '-i', AD['vo'], '-i', 'aud/music_1.wav']
    fc = [f"[2:v]format=rgba,fade=t=in:st={et}:d=0.5:alpha=1,trim=0:{END}[ec]",
          f"[0:v][ec]overlay=0:0:enable='gte(t,{et})'[v1]",
          "[1:v]format=rgba,split=2[sw][sk0]",
          "[sk0]lutrgb=r='negval':g='negval':b='negval'[sk]",
          f"[v1][sw]overlay=0:0:eof_action=pass:enable='not({en})'[v2]",
          f"[v2][sk]overlay=0:0:eof_action=pass:enable='{en}',trim=0:{END},setpts=PTS-STARTPTS,format=yuv420p[vout]",
          f"[3:a]apad=whole_dur={END},atrim=0:{END},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[vo][vok]",
          f"[4:a]atrim={AD.get('music_at', 4)}:{AD.get('music_at', 4) + END},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
          f"volume=-10dB,afade=t=in:d=0.3,afade=t=out:st={END - 1.2}:d=1.2[mu]",
          "[mu][vok]sidechaincompress=threshold=0.04:ratio=4:attack=15:release=300[mud]"]
    labs = ['[vo]', '[mud]']
    for i, (f, fr, du, vol, at) in enumerate(AD['sfx'] + auto_sfx(shots)):
        ins += ['-i', f]; j = 5 + i; ms = int(at * 1000)
        fc.append(f"[{j}:a]atrim={fr}:{fr + du},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                  f"volume={vol}dB,afade=t=out:st={max(du - 0.2, 0)}:d=0.2,adelay={ms}|{ms}[s{i}]")
        labs.append(f'[s{i}]')
    fc.append(''.join(labs) + f"amix=inputs={len(labs)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,"
              "aresample=48000,asetpts=N/SR/TB[aout]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(END), '-movflags', '+faststart', OUT], check=True)
