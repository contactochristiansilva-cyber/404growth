"""Anuncios «Si usas este…» (hombre y mujer, 11/12/2026). Referencia: reel de Elexirium (DgAr9EFM3Ja).
Misma edición que los anuncios aprobados (montaje2: un plano por frase, subtítulos palabra a palabra, música de cine, cierre),
con los subtítulos abajo (SUBY=1560) para no tapar los frascos.
Frascos de Intenso: siempre el REAL de su foto (pega_intenso.py) y nunca animados; la IA y Kling solo hacen los originales y la mano.
Uso: python3 ads_si.py <carpeta su/> <h|m> <salida.mp4>"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'ad1'))
from montaje2 import render

END_SHOT = lambda a, b: (a, b, 'real/intenso-xmas-1-suya-movil.jpg', 0, 1, 'in', {'shade': True, 'amt': 0.05, 'fade': 0.25})
A = lambda a, b, i, punch=False: (a, b, f'vid/A{i}.mp4', 0.15, 1.0, 'punch' if punch else 'in', {'fy': 0.55})
B = lambda a, b, i: (a, b, f'img/B{i}L.png', 0, 1, 'in', {'fy': 0.42, 'amt': 0.06})
G = lambda a, b: (a, b, 'img/Gx.png', 0, 1, 'in', {'fy': 0.55, 'amt': 0.05})
REV = lambda a, b: (a, b, 'rec:popP:rev:revend', 0, 1, 'none', {'grade': False})
POP = lambda a, b: (a, b, 'rec:popP:pop:end', 0, 1, 'none', {'grade': False})
WEB = lambda a, b, nm: (a, b, f'rec:{nm}P:type-0.25:product+0.6', 0, 1, 'none', {'grade': False})

ADS = {
    'h': dict(id='si_h', end=23.40, endcard=20.45, music_at=4, sub_band=(1480, 1640), rec='tv', q='tobacco vanille', shots=[
        A(0.00, 1.66, 1, True),      # Si usas este… Tobacco Vanille
        B(1.66, 3.95, 1),            # Prueba este. El nuestro: el 196
        A(3.95, 5.18, 2),            # Si usas Arabians Tonka…
        B(5.18, 5.92, 2),            # el 8000
        A(5.92, 6.86, 3),            # Si usas Althaïr…
        B(6.86, 7.88, 3),            # el PDM9
        A(7.88, 9.24, 4),            # Y si usas Absolu Aventus…
        B(9.24, 10.32, 4),           # el 7001
        G(10.32, 12.90),             # Mismo estilo. Cien mililitros, 22,95
        REV(12.90, 14.55),           # Más de doscientas reseñas en Google
        POP(14.55, 17.45),           # Y en tu primer pedido, te regalamos un perfume de 30 ml
        WEB(17.45, 20.45, 'tv'),     # Toca la lupa en intensofragancias.com y escribe el tuyo
        END_SHOT(20.45, 23.40),
    ]),
    'm': dict(id='si_m', end=21.80, endcard=18.85, music_at=4, sub_band=(1480, 1640), rec='br', q='baccarat rouge', shots=[
        A(0.00, 1.60, 1, True),      # Si usas este… Baccarat Rouge
        B(1.60, 3.34, 1),            # Prueba este. El nuestro: el 1035
        A(3.34, 4.10, 2),            # Si usas Delina…
        B(4.10, 5.40, 2),            # el 885
        A(5.40, 6.22, 3),            # Si usas Yum Boujee…
        B(6.22, 7.58, 3),            # el F338
        A(7.58, 8.62, 4),            # Y si usas Erba Pura…
        B(8.62, 9.74, 4),            # el 1036
        G(9.74, 12.14),              # Mismo estilo. Cien mililitros, 22,95
        REV(12.14, 13.62),           # Más de doscientas reseñas en Google
        POP(13.62, 16.30),           # Y en tu primer pedido…
        WEB(16.30, 18.85, 'br'),     # Toca la lupa… y escribe el tuyo
        END_SHOT(18.85, 21.80),
    ]),
}


def sfx(ad, D):
    sh = ad['shots']; out = [('aud/sfx_boom_0.wav', 0.0, 2.0, -18, 0.0)]
    for s in sh:
        if s[2].startswith('img/B'): out.append(('aud/sfx_glass_1.wav', 0.05, 0.6, -25, s[0]))
    g = [s for s in sh if s[2] == 'img/Gx.png'][0]; out.append(('aud/sfx_shimmer_0.wav', 0.0, 1.2, -23, g[0]))
    pop = [s for s in sh if s[2].startswith('rec:popP:pop')][0]; out.append(('aud/sfx_shimmer_1.wav', 0.0, 1.2, -24, pop[0] + 0.1))
    out.append(('aud/sfx_boom_0.wav', 0.0, 2.4, -17, ad['endcard'] - 0.04))
    # un tic por tecla en la búsqueda, en el momento real de cada letra (ya con la velocidad del plano)
    w = [s for s in sh if s[2].startswith('rec:' + ad['rec'] + 'P')][0]; a, b = w[0], w[1]
    M = json.load(open(os.path.join(D, 'rec3', ad['rec'] + '.json'))); t0 = M['type'] - 0.25; t1 = M['product'] + 0.6
    sp = (t1 - t0) / (b - a); n = len(ad['q']); d = (M['typed'] - M['type']) / n
    out += [('aud/sfx_tick_1.wav', 0.0, 0.25, -28, round(a + (M['type'] + d * k + 0.02 - t0) / sp, 3)) for k in range(n)]
    return out


if __name__ == '__main__':
    SU, g, out = os.path.abspath(sys.argv[1]), sys.argv[2], os.path.abspath(sys.argv[3])
    D = os.path.join(SU, g); ad = dict(ADS[g]); ad['vo'] = os.path.join(SU, 'vo', g + '1f.wav'); ad['subs'] = os.path.join(D, 'subs')
    ad['sfx'] = sfx(ad, D); render(D, ad, out); print('ok', out)
