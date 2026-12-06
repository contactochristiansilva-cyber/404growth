"""El frasco de Intenso pulverizando (K28b), sin animar el frasco con IA: el frasco y la mano son la foto fija Y2p
(su foto real de la tienda con el dedo en el pulsador, editada con Nano Banana Pro y comparada con la original) y la bruma
se dibuja encima con partículas: sale de la boquilla en un golpe de ~0,35 s, se abre en cono, frena y queda flotando.
La boquilla (697, 887) se midió en Y2 (la versión con bruma).
Uso: python3 spray_anim.py <img/> <salida.mp4> [segundos]"""
import os, subprocess, sys
import numpy as np, cv2

d, out = sys.argv[1], sys.argv[2]; T = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
FPS = 30
A = cv2.imread(os.path.join(d, 'Y2.png')).astype(np.float32)
B = cv2.imread(os.path.join(d, 'Y2p.png')).astype(np.float32)
h, w = A.shape[:2]
N = np.array([697.0, 887.0])                               # la boquilla del pulsador (medida en Y2: 1536×2752)
print('boquilla', N)

rng = np.random.default_rng(7)
n = 16000
born = rng.uniform(0, 0.45, n) ** 1.3                      # casi todo sale al principio del golpe
ang = rng.normal(-0.20, 0.15, n)                           # cono hacia la derecha, un poco hacia arriba
spd = rng.uniform(1200, 3200, n)
vx, vy = np.cos(ang) * spd, np.sin(ang) * spd
size = rng.uniform(0.6, 2.2, n)
lum = rng.uniform(0.35, 1.0, n)
drag = 3.2
HK, DK = float(os.environ.get('HK', 40)), float(os.environ.get('DK', 1.2))
ONLY = [int(x) for x in os.environ.get('ONLY', '').split(',') if x]   # solo estos fotogramas (prueba)
COL = np.array([236, 242, 250], np.float32) / 255          # BGR: blanco apenas cálido


def pos(t):
    a = np.clip(t - born, 0, None)
    f = (1 - np.exp(-drag * a)) / drag
    x = N[0] + vx * f + 18 * a; y = N[1] + vy * f - 25 * a     # al final flota y sube un poco
    return x, y, a


p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-',
                      '-vf', 'scale=1080:-2', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for i in (ONLY or range(int(T * FPS))):
    t = i / FPS
    x, y, a = pos(t)
    alive = (t >= born) & (x >= 0) & (x < w) & (y >= 0) & (y < h)
    life = np.clip(1 - a / 3.2, 0, 1) * np.clip(a / 0.03, 0, 1)
    acc = np.zeros((h, w), np.float32)
    xi, yi = x[alive].astype(int), y[alive].astype(int)
    np.add.at(acc, (yi, xi), (lum * life * size)[alive])
    dots = cv2.GaussianBlur(acc, (0, 0), 1.2)
    haze = cv2.GaussianBlur(acc, (0, 0), 10)
    hz = 1 - np.exp(-haze * HK)                               # bruma: satura suave, nunca una mancha plana
    glow = np.clip(0.42 * hz + DK * dots, 0, 0.85)
    o = B + (255 - B) * (glow[..., None] * COL)               # pantalla: aclara sin quemar
    p.stdin.write(o.clip(0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print(out)
