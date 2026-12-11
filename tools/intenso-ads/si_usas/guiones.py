# Guiones «Si usas este…» (hombre y mujer), referencia: reel de Elexirium (DgAr9EFM3Ja).
# python3 guiones.py <salida.html>  → luego page.pdf en el Playwright del Mac (logo-k.svg al lado).
import html, sys
E = html.escape

def perf(orig, casa, num, first=False, last=False):
    a = 'Y si usas' if last else 'Si usas'
    if first:
        return [(f'«{a} este… {orig}.»', f'Mano que va a coger el {orig} ({casa}) sobre una mesa de madera, luz cálida. IA.'),
                (f'«Prueba este. El nuestro: el {num}.»', f'Corte: el {orig} y, a su lado, el frasco real de Intenso (Nicho). Rótulo bajo el frasco: Nº {num}.')]
    return [(f'«{a} {orig}… el {num}.»', f'{orig} con la mano (IA) → corte al {orig} junto al frasco real de Intenso. Nº {num}.')]

def body(perfs):
    rows = []
    for i, p in enumerate(perfs):
        rows += perf(*p, first=i == 0, last=i == len(perfs) - 1)
    rows += [
        ('«Mismo estilo. Cien mililitros, 22,95.»', 'Los cuatro originales al fondo y cuatro frascos reales de Intenso delante.'),
        ('«Más de doscientas reseñas en Google.»', 'Reseñas reales de su ficha de Google, una tras otra.'),
        ('«Y en tu primer pedido, te regalamos un perfume de 30 ml.»', 'Grabación real del pop-up de bienvenida en el móvil.'),
        ('«Toca la lupa en intensofragancias.com y escribe el tuyo.»', 'Grabación real del buscador de la web + cierre con el logo.'),
    ]
    return rows

ADS = [
    dict(t='Si usas este… · Hombre', voz='Voz: Martin Osborne (la de los otros anuncios), a 1,25x.',
         perfs=[('Tobacco Vanille', 'Tom Ford', '196'), ('Arabians Tonka', 'Montale', '8000'),
                ('Althaïr', 'Parfums de Marly', 'PDM9'), ('Absolu Aventus', 'Creed', '7001')]),
    dict(t='Si usas este… · Mujer', voz='Voz: mujer, comercial y espontánea (ElevenLabs).',
         perfs=[('Baccarat Rouge', 'Maison Francis Kurkdjian', '1035'), ('Delina', 'Parfums de Marly', '885'),
                ('Yum Boujee', 'Kayali', 'F338'), ('Erba Pura', 'Xerjoff', '1036')]),
]
css = """@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,'SF Pro Text',Inter,sans-serif;color:#141414;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;overflow:hidden;page-break-after:always;background:#fff;padding:15mm 15mm}
.top{display:flex;align-items:flex-start;gap:5mm;margin-bottom:5mm}
.num{font-size:42pt;font-weight:200;color:#9A7B45;line-height:.9}
.tag{display:inline-block;font-size:8.5pt;font-weight:700;letter-spacing:.12em;text-transform:uppercase;padding:1.4mm 3mm;border-radius:99px;margin-bottom:2mm;border:1.3px solid #141414}
h2{font-size:23pt;font-weight:800;letter-spacing:-.015em;line-height:1.1}
.d{font-size:9.5pt;color:#888;margin-top:1mm}
.logo{height:5.5mm;margin-left:auto;margin-top:1mm}
.ang{background:#F4F4F2;border-radius:3mm;padding:3.5mm 5mm;font-size:10pt;line-height:1.45;margin-bottom:5mm}
.ang b{color:#9A7B45;font-size:8pt;letter-spacing:.12em;text-transform:uppercase;display:block;margin-bottom:1mm}
table{width:100%;border-collapse:collapse}
th{text-align:left;font-size:8pt;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#888;padding:0 2.5mm 2mm;border-bottom:1.5px solid #141414}
td{padding:2.8mm 2.5mm;border-bottom:1px solid #eaeaea;vertical-align:top;font-size:10pt;line-height:1.4}
td.v{font-size:11.5pt;width:47%}td.p{color:#555}
.eq{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm;margin-top:5mm}
.eq div{border:1px solid #e3e3e3;border-radius:2.5mm;padding:2.5mm 3mm;font-size:9pt;line-height:1.35}
.eq b{display:block;font-size:13pt;font-weight:800}
.sub{font-size:8.5pt;color:#888;margin-top:4mm;line-height:1.45}
"""
pages = []
for i, a in enumerate(ADS, 1):
    rows = ''.join(f'<tr><td class="v">{E(v)}</td><td class="p">{E(p)}</td></tr>' for v, p in body(a['perfs']))
    eq = ''.join(f'<div><b>Nº {n}</b>{E(o)}<br><span style="color:#888">{E(c)}</span></div>' for o, c, n in a['perfs'])
    pages.append(f'''<section class="page"><div class="top"><span class="num">{i}</span><div>
<span class="tag">Con equivalencias</span><h2>{E(a["t"])}</h2><div class="d">Unos 25 s · 9:16 · {E(a["voz"])}</div></div>
<img class="logo" src="logo-k.svg" alt=""></div>
<div class="ang"><b>Cómo es la referencia (Elexirium, 21 s)</b>Cada perfume en dos golpes de 1,5 s: «Si usas este…» con una mano que va a coger el original, y «…prueba este, el nuestro» con los dos frascos juntos. Después, el grupo de frascos («mismo estilo»), las reseñas, la oferta y el cierre con la web. Aquí, igual: 4 perfumes, la oferta es el perfume de regalo del primer pedido y el cierre, la lupa.</div>
<table><tr><th>Voz en off</th><th>Plano</th></tr>{rows}</table>
<div class="eq">{eq}</div>
<div class="sub">Todos son de la línea Nicho: 30 ml 11,95 € · 100 ml 22,95 €. Los frascos de Intenso salen siempre de sus fotos reales; la IA solo hace los originales y la mano. Subtítulos: la locución completa, palabra por palabra (Inter Black, blancos).</div></section>''')
open(sys.argv[1], 'w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Intenso · Si usas este</title><style>{css}</style></head><body>{"".join(pages)}</body></html>')
