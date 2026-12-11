"""Página para que Intenso vea y revise los anuncios de vídeo: 404growth.com/brief/intenso-anuncios/ (noindex).
Uso: python3 build.py <carpeta de salida> <logo.svg>   (los vídeos van en <salida>/v/adN<VER>.mp4 y sus pósters en v/adN<VER>.jpg)"""
import html, os, sys
E = html.escape
WA = '34610594450'
VER = '-v3'   # nombre nuevo de los archivos en cada versión, para que nadie vea la anterior en caché
ADS = [
    dict(n=1, tag='Sin equivalencias', t='Tenemos que hablar', d='30 s',
         a='Habla tu perfume caro, celoso, como en una ruptura: es él quien te cuenta que existe Intenso.',
         g='Tenemos que hablar. Soy tu perfume. Sí, el caro. Llevamos años juntos, y te lo he puesto difícil: más de cien euros cada vez que me acabo. Me echas una sola pulverización para que no me vaya, y me guardas para los sábados. Y ahora hay una web que me tiene muy nervioso: intensofragancias.com. Tocas la lupa, escribes mi nombre y me encuentras. Pero desde 6,95 euros. ¿Que dura? De 8 a 12 horas. Tanto como yo. Y encima, en cada pedido te regalan dos decants. Yo solo te regalaba la caja. Haz la prueba. Y si no notas la diferencia, es que me estabas pagando el nombre. Intenso. Fragancias para cada día.'),
    dict(n=2, tag='Sin equivalencias', t='Tu perfume en 3 segundos', d='31 s',
         a='El precio y lo fácil que es, en tres pasos: entra, toca la lupa y escribe tu perfume.',
         g='Piensa en tu perfume favorito. Ese de más de 200 euros. ¿Ya lo tienes en mente? Pues aquí lo encuentras por menos de 20. Y es tan simple como esto. Uno: entra en intensofragancias.com. Dos: toca la lupa. Tres: escribe el perfume que te encanta. Ya está. Ahí lo tienes, en Intenso. En 30, 50 o 100 mililitros, desde 6,95 euros. Y dura de 8 a 12 horas en la piel. ¿Es para regalar? Igual de fácil: escribe el que usa esa persona. Te llega a casa en 2 o 3 días, con envío gratis desde 59 euros. Y en cada pedido, dos decants de regalo. Intenso. Fragancias para cada día.'),
    dict(n=3, tag='Con equivalencias', t='Desnudamos un Good Girl', d='31 s',
         a='Lo que pagas de más en un perfume de marca no es perfume: le quitamos la modelo, la caja, el color, el frasco y el nombre.',
         g='Esto es un Good Girl de Carolina Herrera. 148 euros. Vamos a desnudarlo. Primero, fuera la modelo de la campaña. Fuera la caja negra y dorada. Fuera el azul del cristal. Fuera el tacón de aguja. Fuera el nombre. ¿Qué queda? Un frasco de cristal con perfume dentro. Lo único que de verdad te pones. Eso es Intenso. Nuestro número 187: 100 mililitros por 16,95. Todo lo demás era marca. ¿Tu perfume es otro? Toca la lupa en intensofragancias.com, escríbelo y encuentra el tuyo. Y en cada pedido, dos decants de regalo. Intenso. Fragancias para cada día.'),
    dict(n=4, tag='Con equivalencias', t='Desnudamos un Sauvage', d='29 s',
         a='La misma idea para hombre: el modelo, la caja, el tapón, el color y el nombre fuera. Queda el perfume.',
         g='Esto es un Sauvage de Dior. 148 euros. Vamos a desnudarlo. Primero, fuera el modelo del anuncio. Fuera la caja. Fuera el tapón de diseño. Fuera el azul del cristal. Fuera el nombre. ¿Qué queda? Un frasco de cristal con perfume dentro. Lo único que de verdad te pones. Eso es Intenso. Nuestro número 222: 100 mililitros por 16,95. Todo lo demás era marca. ¿Tu perfume es otro? Toca la lupa en intensofragancias.com, escríbelo y encuentra el tuyo. Y en cada pedido, dos decants de regalo. Intenso. Fragancias para cada día.'),
    dict(n=5, tag='Actualidad · con equivalencias', t='Desde el 19 de noviembre', d='31 s',
         a='Gancho de actualidad: alguien en casa lleva desde el estreno sin soltar el mando. El juego no se nombra ni se enseña.',
         g='Si alguien en tu casa lleva desde el 19 de noviembre sin soltar el mando, ya sabes qué regalarle para cuando vuelva a salir a la calle. Su perfume favorito. Sí, ese de 100, 200 o hasta 300 euros. En Intenso tienes su equivalencia desde 6,95 euros. Y el frasco grande, de 100 mililitros, por 16,95. Entra en intensofragancias.com, toca la lupa y escribe el perfume que usa. En un segundo, ahí está el suyo. Dura de 8 a 12 horas. Casi tanto como su partida. Y en cada pedido, dos decants de regalo. Uno es para ti, por aguantar. Intenso. Fragancias para cada día.'),
    dict(n=6, v='-v1', tag='Con equivalencias · hombre', t='Si usas este… (hombre)', d='23 s',
         a='Como el reel de referencia: cuatro perfumes de hombre muy buscados y, al lado de cada uno, el vuestro. Los frascos de Intenso son vuestra foto real, sin tocar.',
         g='Si usas este, Tobacco Vanille, prueba este. El nuestro: el 196. Si usas Arabians Tonka, el 8000. Si usas Althaïr, el PDM9. Y si usas Absolu Aventus, el 7001. Mismo estilo. 100 mililitros, 22,95 €. Más de 200 reseñas en Google. Y en tu primer pedido, te regalamos un perfume de 30 mililitros. Toca la lupa en intensofragancias.com y escribe el tuyo.'),
    dict(n=7, v='-v1', tag='Con equivalencias · mujer', t='Si usas este… (mujer)', d='22 s',
         a='La misma idea para mujer, con otra voz: Baccarat Rouge, Delina, Yum Boujee y Erba Pura, cada uno con su número de Intenso al lado.',
         g='Si usas este, Baccarat Rouge, prueba este. El nuestro: el 1035. Si usas Delina, el 885. Si usas Yum Boujee, el F338. Y si usas Erba Pura, el 1036. Mismo estilo. 100 mililitros, 22,95 €. Más de 200 reseñas en Google. Y en tu primer pedido, te regalamos un perfume de 30 mililitros. Toca la lupa en intensofragancias.com y escribe el tuyo.'),
]
CSS =""":root{--bg:#F7F5F1;--card:#fff;--ink:#111;--mut:#6f6a62;--line:#E6E1D8;--gold:#7E6234;--gold2:#C9A86A}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-text-size-adjust:100%}
body{background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","SF Pro Display","Helvetica Neue",Inter,Arial,sans-serif;font-size:16px;line-height:1.5;-webkit-font-smoothing:antialiased}
.wrap{max-width:1180px;margin:0 auto;padding:0 18px 90px}
header{display:flex;align-items:center;gap:12px;padding:22px 0 8px}header svg{height:20px;width:auto}header .x{color:var(--mut);font-size:14px}header .g{font-weight:700;font-size:15px;letter-spacing:-.01em}
h1{font-size:clamp(30px,6vw,46px);line-height:1.05;letter-spacing:-.03em;font-weight:700;margin:26px 0 12px}h1 em{font-style:normal;font-weight:300;color:var(--gold)}
.lead{font-size:18px;color:#3b3833;max-width:680px}
.upd{margin-top:14px;max-width:680px;background:#fff;border:1px solid var(--line);border-left:3px solid var(--gold2);border-radius:12px;padding:12px 15px;font-size:15px;color:#3b3833}
.how{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}.how span{background:#fff;border:1px solid var(--line);border-radius:99px;padding:7px 13px;font-size:14px;color:#3b3833}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px;margin-top:30px}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column}
.vid{background:#000;aspect-ratio:9/16;width:100%}.vid video{width:100%;height:100%;display:block;object-fit:cover;background:#000}
.body{padding:18px 18px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.top{display:flex;align-items:center;gap:10px}.num{font-size:34px;font-weight:200;color:var(--gold);line-height:1}
.tag{font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;padding:5px 9px;border-radius:99px;background:#111;color:#fff}
.tag.si{background:transparent;border:1.3px solid #111;color:#111}.tag.act{background:var(--gold);color:#fff}
h2{font-size:22px;letter-spacing:-.02em;line-height:1.15;font-weight:700}.d{font-size:13px;color:var(--mut)}
.a{font-size:15px;color:#3b3833}
details{border-top:1px solid var(--line);padding-top:10px;margin-top:4px}summary{cursor:pointer;font-size:14px;font-weight:600;list-style:none}
summary::-webkit-details-marker{display:none}summary::after{content:' +';color:var(--gold)}details[open] summary::after{content:' −'}
details p{font-size:14px;color:#3b3833;margin-top:8px;line-height:1.55}
.dl{font-size:14px;color:var(--gold);font-weight:600;text-decoration:none;margin-top:auto;padding-top:8px}
.foot{margin-top:40px;background:#111;color:#fff;border-radius:20px;padding:24px;display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between}
.foot p{max-width:620px;color:#d8d2c6}.foot b{color:#fff}
.wa{background:#fff;color:#111;text-decoration:none;font-weight:700;border-radius:99px;padding:13px 20px;font-size:15px;white-space:nowrap}
.note{font-size:13px;color:var(--mut);margin-top:18px}"""


def card(a):
    cls = 'act' if a['tag'].startswith('Actualidad') else ('si' if a['tag'].startswith('Con') else '')
    f = f"v/ad{a['n']}{a.get('v', VER)}"
    return f'''<article class="card" id="anuncio-{a['n']}"><div class="vid"><video controls playsinline preload="metadata" poster="{f}.jpg" src="{f}.mp4"></video></div>
<div class="body"><div class="top"><span class="num">{a['n']}</span><span class="tag {cls}">{E(a['tag'])}</span></div>
<h2>{E(a['t'])}</h2><div class="d">{E(a['d'])} · vertical 9:16 · con subtítulos</div><p class="a">{E(a['a'])}</p>
<details><summary>Guion completo</summary><p>{E(a['g'])}</p></details>
<a class="dl" href="{f}.mp4" download="Intenso · Anuncio {a['n']} · {E(a['t'])}.mp4">Descargar el vídeo</a></div></article>'''


def main(out, logo):
    os.makedirs(os.path.join(out, 'v'), exist_ok=True)
    svg = open(logo).read().replace('fill="#111111"', 'fill="#111"')
    msg = 'Hola Christian, he visto los anuncios de Intenso. Mis comentarios: '
    page = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow"><title>Intenso · Anuncios de vídeo</title>
<meta name="description" content="Los 7 anuncios de vídeo de Intenso para Meta, para revisarlos."><style>{CSS}</style></head><body><div class="wrap">
<header>{svg}<span class="x">×</span><span class="g">404 Growth</span></header>
<h1>Vuestros anuncios, <em>listos para revisar.</em></h1>
<p class="lead">Siete vídeos para Instagram y Facebook. Miradlos con sonido y decidnos qué os parece: si algo no os encaja, lo cambiamos antes de lanzarlos.</p>
<p class="upd"><b>Nuevos (11 de diciembre): anuncios 6 y 7, «Si usas este…».</b> Uno de hombre y otro de mujer, con cuatro perfumes cada uno y vuestro número al lado. Vuestros frascos salen siempre con su foto real, sin cambiar la forma ni la etiqueta.</p>
<p class="upd"><b>Versión del 6 de diciembre (anuncios 1 a 5).</b> El frasco que pulveriza es ya vuestro frasco de 100 ml, el de vuestras fotos. La búsqueda en la web se ha grabado de nuevo y ahora va fluida, y hemos revisado cada plano para que todo lo que pasa tenga sentido (por ejemplo, el perfume ya no se guarda en un cajón que no cierra).</p>
<div class="how"><span>Vertical 9:16 · Stories y Reels</span><span>De 22 a 31 segundos</span><span>Voz en castellano</span><span>Subtítulos en pantalla</span></div>
<div class="grid">{''.join(card(a) for a in ADS[5:] + ADS[:5])}</div>
<div class="foot"><p><b>¿Todo bien o cambiamos algo?</b> Decidnos qué anuncio y qué parte (el texto, una imagen, el ritmo…). Con vuestro visto bueno, los montamos en Meta.</p>
<a class="wa" href="https://wa.me/{WA}?text={html.escape(msg).replace(' ', '%20')}">Escribir a Christian</a></div>
<p class="note">Los perfumes de marca salen solo para explicar la equivalencia. Intenso no tiene relación con esas marcas.</p>
</div></body></html>'''
    open(os.path.join(out, 'index.html'), 'w').write(page)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
