"""Los 5 anuncios de Intenso, revisión del 6/12/2026 (comentarios de Juan y Raúl en el grupo de WhatsApp):
- los frascos de Intenso salen SIEMPRE de sus fotos reales o de su web (real/…, seq:…), nunca de la IA ni de Kling;
- nada de pulverizar con el tapón puesto ni de niebla que sale de la nada; nada de planos que no cuentan lo que dice la voz;
- movimiento suave en subpíxel (montaje2), clips de 24 fps pasados a 30 sin saltos;
- ganchos más fuertes: el primer plano entra con un golpe de zoom ('punch') y con movimiento real.
La voz, los subtítulos y los tiempos son los mismos que en la versión aprobada.
Uso: python3 ads_v2.py <carpeta de trabajo (img/ vid/ rec/ aud/ real/)> <carpeta ads/> <salida dir> [1 2 3 4 5]"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from montaje2 import render

R = lambda n: f'real/intenso-{n}.jpg'
# v3: la web se graba fluida (rec/rec_node.js en Chromium a 2,5x, 30 fps reales): rec:<lb|gg|sv>:<desde>:<hasta>, con marcas
# home, tap, type, typed, pick, product, size (lb = Libre → Nº 1031, gg = Good Girl → Nº 187, sv = Sauvage → Nº 222)
KT = {'kt': True}                                               # un tic por tecla, en su fotograma real
SPRAY = lambda a, b: (a, b, 'vid/K28b.mp4', 0.0, 1.0, 'in', {'z0': 1.15, 'fy': 0.62})   # su frasco de 100 ml real pulverizando
M = {'fy': 0.70, 'z0': 1.30}
DEC = {'path': ((1.0, 0.5, 0.5), (1.75, 0.58, 0.66))}        # de la caja entera a los dos decants de regalo
END_SHOT = lambda a, b: (a, b, R('xmas-1-suya-movil'), 0, 1, 'in', {'shade': True, 'amt': 0.05, 'fade': 0.25})
ADS = {
    '1': dict(t='Tenemos que hablar', end=30.40, endcard=26.66, vo='vo4/vo_final.wav', subs='ed/subs_full', shots=[
        (0.00, 0.94, 'vid/V1.mp4', 0.0, 1.0, 'punch'),                 # Tenemos que hablar
        (0.94, 1.74, 'vid/V3.mp4', 0.9, 1.0, 'in'),                    # Soy tu perfume
        (1.74, 2.50, 'vid/K19.mp4', 0.6, 1.0, 'in', {'fy': 0.62, 'z0': 1.12}),   # Sí, el caro (el Sauvage, el mismo de todo el anuncio)
        (2.50, 3.50, 'vid/K7.mp4', 0.4, 1.0, 'in'),                    # Llevamos años juntos
        (3.50, 3.81, 'img/C1.png', 0, 1, 'out'),                       # y te lo he puesto difícil (carrusel)
        (3.81, 4.12, 'img/C3.png', 0, 1, 'out'),
        (4.12, 4.43, 'img/C2.png', 0, 1, 'out'),
        (4.43, 4.74, 'img/C4.png', 0, 1, 'out'),
        (4.74, 5.38, 'vid/K8.mp4', 0.3, 1.0, 'in'),                    # Más de 100 euros
        (5.38, 6.44, 'vid/V4.mp4', 0.5, 1.0, 'in'),                    # cada vez que me acabo
        (6.44, 8.46, 'vid/K24.mp4', 1.6, 1.0, 'in'),                   # Me echas una sola pulverización para que no me vaya
        (8.46, 9.74, 'vid/K29.mp4', 0.6, 1.6, 'in'),                   # y me guardas para los sábados (lo deja en la balda del armario)
        (9.74, 13.30, 'rec:sv:home:tap+0.3', 0, 1, 'in', {'fade': 0.2}),   # Y ahora hay una web que me tiene muy nervioso: intensofragancias.com
        (13.30, 15.26, 'rec:sv:tap+0.3:typed+0.3', 0, 1, 'none', KT),  # Tocas la lupa, escribes mi nombre y…
        (15.26, 16.12, 'rec:sv:pick:product+0.9', 0, 1, 'in'),         # …me encuentras
        (16.12, 17.60, R('estudio-esenciales'), 0, 1, 'in', {'grade': False}),    # Pero desde 6,95 €
        SPRAY(17.60, 19.24),                                           # ¿Que dura? De 8 a 12 horas
        (19.24, 19.74, 'vid/V1.mp4', 3.0, 1.0, 'none', {'z0': 1.08}),  # Tanto como yo
        (19.74, 22.12, R('recibes-esenciales'), 0, 1, 'in', dict(DEC, grade=False)),   # Y encima, en cada pedido te regalan dos decants
        (22.12, 23.42, 'img/N3.png', 0, 1, 'in'),                      # Yo solo te regalaba la caja
        (23.42, 23.92, R('mano30-esenciales'), 0, 1, 'in', {'grade': False}),     # Haz la prueba
        (23.92, 25.10, f"split:img/I1.png:{R('estudio-esenciales')}", 0, 1, 'in', {'amt': 0.04}),   # Y si no notas la diferencia
        (25.10, 26.66, 'img/S1.png', 0, 1, 'in'),                      # es que me estabas pagando el nombre
        END_SHOT(26.66, 30.40),                                        # Intenso. Fragancias para cada día + cierre
    ], sfx=[
        ('aud/sfx_boom_0.wav', 0.0, 2.0, -17, 0.0),
        ('aud/sfx_boom_0.wav', 0.0, 2.0, -18, 1.95),
        ('aud/sfx_whoosh_0.wav', 0.15, 1.0, -21, 3.38),
        *[('aud/sfx_tick_0.wav', 0.0, 0.4, -25, t) for t in (3.81, 4.12, 4.43)],
        ('aud/sfx_shimmer_0.wav', 0.0, 1.2, -23, 4.95),
        ('aud/sfx_spray_1.wav', 0.0, 1.2, -18, 7.82),
        ('aud/sfx_glass_1.wav', 0.05, 0.8, -22, 9.42),
        ('aud/sfx_whoosh_0.wav', 0.15, 1.0, -22, 9.65),
        ('aud/sfx_shimmer_1.wav', 0.0, 1.2, -22, 16.10),
        ('aud/sfx_spray_0.wav', 0.0, 1.2, -19, 17.62),
        ('aud/sfx_glass_0.wav', 0.05, 0.8, -21, 22.15),
        ('aud/sfx_whoosh_1.wav', 0.10, 1.0, -22, 23.85),
        ('aud/sfx_boom_0.wav', 0.0, 2.4, -16, 26.62),
        ('aud/sfx_shimmer_0.wav', 0.0, 1.6, -22, 28.40),
    ]),
    '2': dict(t='Tu perfume en 3 segundos', end=31.40, endcard=27.60, shots=[
        (0.00, 1.48, 'vid/K27.mp4', 0.2, 1.0, 'punch'),                # Piensa en tu perfume favorito
        (1.48, 2.92, 'vid/V2.mp4', 0.0, 1.0, 'in'),                    # Ese de más de 200 €
        (2.92, 3.29, 'img/C2.png', 0, 1, 'out'),                       # ¿Ya lo tienes en mente?
        (3.29, 3.66, 'img/C4.png', 0, 1, 'out'),
        (3.66, 5.48, R('hero-movil'), 0, 1, 'in', {'grade': False}),   # Pues aquí lo encuentras por menos de 20
        (5.48, 6.94, 'rec:lb:home:1.0', 0, 1, 'out'),                  # Y es tan simple como esto
        (6.94, 9.22, 'rec:lb:1.0:tap-0.3', 0, 1, 'in'),                # Uno: entra en intensofragancias.com
        (9.22, 10.26, 'rec:lb:tap-0.3:type', 0, 1, 'none'),            # Dos: toca la lupa
        (10.26, 11.92, 'rec:lb:type:typed+0.6', 0, 1, 'none', KT),     # Tres: escribe el perfume que te encanta
        (11.92, 13.32, 'rec:lb:pick:product+1.1', 0, 1, 'in'),         # Ya está. Ahí lo tienes, en Intenso
        (13.32, 15.60, R('lineas-esenciales'), 0, 1, 'in', {'grade': False, 'fy': 0.55}),   # En 30, 50 o 100 ml
        (15.60, 17.30, R('mano30-esenciales'), 0, 1, 'in', {'grade': False}),    # desde 6,95 €
        SPRAY(17.30, 19.08),                                           # Y dura de 8 a 12 horas en la piel
        (19.08, 20.80, R('xmas-2-suya-movil'), 0, 1, 'in', {'grade': False}),    # ¿Es para regalar? Igual de fácil
        (20.80, 22.04, 'rec:gg:type-0.1:typed+0.1', 0, 1, 'none', KT),   # escribe el que usa esa persona
        (22.04, 24.16, R('xmas-3-suya-movil'), 0, 1, 'in', {'grade': False}),    # Te llega a casa en 2 o 3 días
        (24.16, 27.60, R('recibes-esenciales'), 0, 1, 'in', dict(DEC, grade=False)),   # con envío gratis desde 59 € · y dos decants de regalo
        END_SHOT(27.60, 31.40),
    ], sfx=[
        ('aud/sfx_boom_0.wav', 0.0, 2.0, -17, 0.0), ('aud/sfx_boom_0.wav', 0.0, 2.0, -18, 2.00),
        ('aud/sfx_tick_0.wav', 0.0, 0.4, -25, 3.29),
        ('aud/sfx_shimmer_0.wav', 0.0, 1.2, -22, 3.70), ('aud/sfx_whoosh_0.wav', 0.15, 1.0, -22, 5.40),
        ('aud/sfx_shimmer_1.wav', 0.0, 1.2, -22, 12.40), ('aud/sfx_boom_1.wav', 0.0, 2.0, -18, 15.55),
        ('aud/sfx_spray_0.wav', 0.0, 1.0, -19, 17.32), ('aud/sfx_glass_0.wav', 0.05, 0.8, -21, 22.10),
        ('aud/sfx_shimmer_0.wav', 0.0, 1.2, -22, 25.60), ('aud/sfx_boom_0.wav', 0.0, 2.4, -16, 27.56),
    ]),
    '3': dict(t='Desnudamos un Good Girl', end=31.40, endcard=27.54, shots=[
        (0.00, 2.54, 'vid/K26.mp4', 0.2, 1.0, 'punch'),                # Esto es un Good Girl de Carolina Herrera
        (2.54, 3.90, 'vid/K17.mp4', 0.2, 1.0, 'in'),                   # 148 € (la modelo de la campaña)
        (3.90, 5.06, 'img/G1.png', 0, 1, 'in'),                        # Vamos a desnudarlo
        (5.06, 6.64, 'xf:img/G1.png:img/G2.png', 0, 1, 'none'),       # Primero, fuera la modelo de la campaña
        (6.64, 8.08, 'xf:img/G2.png:img/G3.png', 0, 1, 'none'),       # Fuera la caja negra y dorada
        (8.08, 9.38, 'xf:img/G3.png:img/G4.png', 0, 1, 'none'),       # Fuera el azul del cristal
        (9.38, 10.66, 'xf:img/G4.png:img/G5.png', 0, 1, 'none'),      # Fuera el tacón de aguja
        (10.66, 11.20, 'img/G5.png', 0, 1, 'in'),                      # Fuera el nombre
        (11.20, 13.58, 'vid/K18.mp4', 0.2, 1.0, 'in'),                 # ¿Qué queda? Un frasco de cristal con perfume dentro
        SPRAY(13.58, 15.22),                                           # Lo único que de verdad te pones
        (15.22, 16.38, f"xf:img/G5.png:{R('estudio-esenciales')}", 0, 1, 'none', {'xf': (0.15, 0.55)}),   # Eso es Intenso
        (16.38, 17.84, 'rec:gg:product:size', 0, 1, 'in'),             # Nuestro número 187
        (17.84, 19.94, 'rec:gg:size-0.3:size+1.15', 0, 1, 'none'),     # 100 ml por 16,95
        (19.94, 21.04, 'img/G1.png', 0, 1, 'out'),                     # Todo lo demás era marca
        (21.04, 21.80, 'vid/K8.mp4', 0.3, 1.0, 'in'),                  # ¿Tu perfume es otro?
        (21.80, 24.16, 'rec:lb:home+0.4:typed+0.1', 0, 1, 'none', KT), # Toca la lupa en intensofragancias.com
        (24.16, 25.42, 'rec:lb:typed+0.4:product+0.6', 0, 1, 'none'),  # Escríbelo y encuentra el tuyo
        (25.42, 27.54, R('recibes-esenciales'), 0, 1, 'in', dict(DEC, grade=False)),   # Y en cada pedido, dos decants de regalo
        END_SHOT(27.54, 31.40),
    ], sfx=[
        ('aud/sfx_boom_0.wav', 0.0, 2.0, -17, 0.0), ('aud/sfx_boom_0.wav', 0.0, 2.0, -18, 2.50),
        ('aud/sfx_spray_0.wav', 0.0, 1.0, -19, 13.60), ('aud/sfx_shimmer_0.wav', 0.0, 1.4, -21, 15.30),
        ('aud/sfx_boom_1.wav', 0.0, 2.0, -18, 17.90),
        ('aud/sfx_shimmer_1.wav', 0.0, 1.2, -22, 26.30), ('aud/sfx_boom_0.wav', 0.0, 2.4, -16, 27.50),
    ]),
    '4': dict(t='Desnudamos un Sauvage', end=29.40, endcard=25.60, shots=[
        (0.00, 1.66, 'vid/K19.mp4', 0.2, 1.0, 'punch', {'fy': 0.62, 'z0': 1.12}),   # Esto es un Sauvage de Dior
        (1.66, 3.10, 'vid/V1.mp4', 1.0, 1.0, 'in'),                    # 148 €
        (3.10, 3.98, 'img/S1.png', 0, 1, 'in'),                        # Vamos a desnudarlo
        (3.98, 5.68, 'xf:img/M1.png:img/M2.png', 0, 1, 'none', {'fy': 0.62, 'z0': 1.12}),   # fuera el modelo
        (5.68, 6.40, 'xf:img/M2.png:img/M3.png', 0, 1, 'none', M),    # Fuera la caja
        (6.40, 7.62, 'xf:img/M3.png:img/M4.png', 0, 1, 'none', M),    # Fuera el tapón de diseño
        (7.62, 8.86, 'xf:img/M4.png:img/M5.png', 0, 1, 'none', M),    # Fuera el azul del cristal
        (8.86, 9.44, 'xf:img/M5.png:img/M6.png', 0, 1, 'none', M),    # Fuera el nombre
        (9.44, 11.80, 'img/M6.png', 0, 1, 'in', M),                    # ¿Qué queda? Un frasco de cristal con perfume dentro
        SPRAY(11.80, 13.36),                                           # Lo único que de verdad te pones
        (13.36, 14.48, f"xf:img/M6.png:{R('estudio-esenciales')}", 0, 1, 'none', {'xf': (0.15, 0.55), 'fy': 0.6, 'z0': 1.1}),  # Eso es Intenso
        (14.48, 15.98, 'rec:sv:product:size', 0, 1, 'in'),             # Nuestro número 222
        (15.98, 18.06, 'rec:sv:size-0.3:size+1.15', 0, 1, 'none'),     # 100 ml por 16,95
        (18.06, 19.22, 'img/M1.png', 0, 1, 'out', {'fy': 0.62, 'z0': 1.12}),   # Todo lo demás era marca
        (19.22, 19.98, 'vid/K8.mp4', 0.3, 1.0, 'in'),                  # ¿Tu perfume es otro?
        (19.98, 22.32, 'rec:gg:home+1.2:typed+0.1', 0, 1, 'none', KT), # Toca la lupa en intensofragancias.com
        (22.32, 23.58, 'rec:gg:typed+0.4:product+0.6', 0, 1, 'none'),  # Escríbelo y encuentra el tuyo
        (23.58, 25.60, R('recibes-esenciales'), 0, 1, 'in', dict(DEC, grade=False)),   # Y en cada pedido, dos decants de regalo
        END_SHOT(25.60, 29.40),
    ], sfx=[
        ('aud/sfx_boom_0.wav', 0.0, 2.0, -17, 0.0), ('aud/sfx_boom_0.wav', 0.0, 2.0, -18, 1.62),
        ('aud/sfx_spray_1.wav', 0.0, 1.0, -19, 11.82), ('aud/sfx_shimmer_0.wav', 0.0, 1.4, -21, 13.45),
        ('aud/sfx_boom_1.wav', 0.0, 2.0, -18, 16.00),
        ('aud/sfx_shimmer_1.wav', 0.0, 1.2, -22, 24.40), ('aud/sfx_boom_0.wav', 0.0, 2.4, -16, 25.56),
    ]),
    '5': dict(t='Desde el 19 de noviembre', end=31.30, endcard=27.64, shots=[
        (0.00, 3.40, 'vid/K21.mp4', 0.2, 1.0, 'punch'),                # Si alguien en tu casa lleva desde el 19 de noviembre sin soltar el mando
        (3.40, 4.52, R('xmas-2-suya-movil'), 0, 1, 'in', {'grade': False}),   # ya sabes qué regalarle
        (4.52, 5.82, 'img/P2b.png', 0, 1, 'in'),                       # para cuando vuelva a salir a la calle
        (5.82, 6.98, 'vid/K8.mp4', 0.3, 1.0, 'in'),                    # Su perfume favorito
        (6.98, 7.94, 'img/C1.png', 0, 1, 'out'),                       # Sí, ese de 100
        (7.94, 8.88, 'img/C3.png', 0, 1, 'out'),                       # 200
        (8.88, 9.92, 'vid/V2.mp4', 0.2, 1.0, 'in'),                    # o hasta 300 €
        (9.92, 12.88, R('hero-movil'), 0, 1, 'in', {'grade': False}),  # En Intenso tienes su equivalencia desde 6,95 €
        (12.88, 14.56, R('mano100-esenciales'), 0, 1, 'in', {'grade': False}),   # Y el frasco grande, de 100 ml
        (14.56, 16.26, 'rec:gg:size-0.3:size+1.15', 0, 1, 'none'),     # por 16,95
        (16.26, 18.10, 'rec:sv:home+0.5:tap-0.1', 0, 1, 'in'),         # Entra en intensofragancias.com
        (18.10, 19.88, 'rec:sv:tap-0.1:typed+0.2', 0, 1, 'none', KT),  # toca la lupa y escribe el perfume que usa
        (19.88, 21.62, 'rec:sv:pick-0.2:product+1.0', 0, 1, 'in'),     # En un segundo, ahí está el suyo
        SPRAY(21.62, 22.76),                                           # Dura de 8 a 12 horas
        (22.76, 23.92, 'vid/K21.mp4', 3.6, 1.0, 'in'),                 # Casi tanto como su partida
        (23.92, 25.94, R('recibes-esenciales'), 0, 1, 'in', dict(DEC, grade=False)),   # Y en cada pedido, dos decants de regalo
        (25.94, 27.64, R('recibes-extractos'), 0, 1, 'out', {'grade': False, 'z0': 1.5, 'fx': 0.58, 'fy': 0.64}),   # Uno es para ti, por aguantar
        END_SHOT(27.64, 31.30),
    ], sfx=[
        ('aud/sfx_boom_0.wav', 0.0, 2.0, -17, 0.0),
        ('aud/sfx_whoosh_0.wav', 0.15, 1.0, -22, 3.32), ('aud/sfx_tick_0.wav', 0.0, 0.4, -25, 7.94),
        ('aud/sfx_boom_0.wav', 0.0, 2.0, -17, 8.90), ('aud/sfx_shimmer_0.wav', 0.0, 1.2, -22, 10.10),
        ('aud/sfx_boom_1.wav', 0.0, 2.0, -18, 14.60), ('aud/sfx_spray_0.wav', 0.0, 1.0, -19, 21.64),
        ('aud/sfx_shimmer_1.wav', 0.0, 1.2, -22, 24.90), ('aud/sfx_boom_0.wav', 0.0, 2.4, -16, 27.60),
    ]),
}

QLEN = {'sv': 7, 'gg': 9, 'lb': 5}                               # letras escritas en cada grabación


def key_ticks(D, shots):
    """Un tic por tecla en los planos de la web con 'kt', en el momento en que sale la letra (ya con la velocidad del plano)."""
    out = []
    for s in shots:
        a, b, src = s[:3]; o = s[6] if len(s) > 6 else {}
        if not (src.startswith('rec:') and o.get('kt')):
            continue
        _, nm, x0, x1 = src.split(':'); M = json.load(open(f'{D}/rec3/{nm}.json'))
        T = lambda x: sum(M[t] if t in M else float(t) for t in re.findall(r'[a-z]+|[-+]?\d*\.?\d+', x))
        t0, t1 = T(x0), T(x1); sp = (t1 - t0) / (b - a); n = QLEN[nm]; d = (M['typed'] - M['type']) / n
        for k in range(n):
            tk = M['type'] + d * k + 0.02
            if t0 <= tk < t1:
                out.append(('aud/sfx_tick_1.wav', 0.0, 0.25, -28, round(a + (tk - t0) / sp, 3)))
    return out


if __name__ == '__main__':
    D, A, O = (os.path.abspath(x) for x in sys.argv[1:4]); ids = sys.argv[4:] or list(ADS)
    for i in ids:
        ad = dict(ADS[i], id=f'ad{i}'); ad['sfx'] = list(ad['sfx']) + key_ticks(D, ad['shots'])
        ad.setdefault('vo', f'{A}/ad{i}/vo/vo_final.wav'); ad.setdefault('subs', f'{A}/ad{i}/ed/subs')
        out = f'{O}/ad{i}.mp4'; render(D, ad, out); print('ok', i, out, flush=True)
