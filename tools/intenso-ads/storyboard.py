"""PDF «Intenso · Guiones con su B-roll»: cada frase del guion con lo que se ve y su imagen de referencia.
Uso: python3 storyboard.py <carpeta de imágenes (id_0.png)> <salida.html>  (luego se imprime a PDF con Chromium)."""
import sys, os, io, base64, html
from PIL import Image
E = html.escape
IMG, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))

# estado de cada imagen: h = hecha, p = por hacer, r = repetir
ST = {'C01': 'r', 'C08': 'r', 'A2-3': 'p', 'A3-6': 'p', 'A3-7': 'p', 'A4-1': 'p', 'A4-2': 'p', 'A4-3': 'p',
      'A4-4': 'p', 'A4-5': 'p', 'A4-6': 'p', 'A5-2': 'p', 'A5-3': 'p'}
WEB = 'WEB'
DEC = ("«Y en cada pedido, dos decants de regalo.»", "La caja del pedido abierta, con el frasco y los dos decants atados con un lazo.", ['C05'])
FIN = ("«Intenso. Fragancias para cada día.»", "Los tres frascos de Intenso con luz dorada. Encima, el logo y la web.", ['C09'])

ADS = [
 dict(t="Tenemos que hablar", tag="Sin equivalencias", d="Unos 32 s · habla el frasco caro, celoso, como en una ruptura", rows=[
  ("«Tenemos que hablar.»", "El frasco caro, solo en un tocador de mármol oscuro, de frente. La cámara se acerca muy despacio.", ['A1-1']),
  ("«Soy tu perfume. Sí, el caro.»", "Macro del cristal tallado y el tapón dorado. La luz recorre las facetas.", ['A1-2']),
  ("«Llevamos años juntos, y te lo he puesto difícil: más de cien euros cada vez que me acabo.»", "El mismo frasco casi vacío, tumbado junto a su caja negra. Caen las últimas gotas.", ['A1-3']),
  ("«Me echas una sola pulverización para que no me vaya…»", "Una pulverización en la muñeca. La bruma brilla dorada a contraluz.", ['C06']),
  ("«…y me guardas para los sábados.»", "El frasco dentro de un cajón de terciopelo. El cajón se cierra y todo queda a oscuras.", ['A1-4']),
  ("«Y ahora hay una web que me tiene muy nervioso: intensofragancias.com.»", "Una mano de mujer en la cama, de noche. Se enciende el móvil con la web de Intenso.", ['C01']),
  ("«Tocas la lupa, escribes mi nombre… y me encuentras.»", "Grabación real del buscador: se toca la lupa, se escribe y sale el resultado.", [WEB]),
  ("«Pero desde 6,95 euros.»", "El frasco de Intenso con humo dorado. Canela y ámbar al fondo.", ['C03']),
  ("«¿Que dura? De 8 a 12 horas. Tanto como yo.»", "Cuello y clavícula con luz cálida. La luz va bajando, como si pasaran las horas.", ['C07']),
  ("«Y encima, en cada pedido te regalan dos decants.»", "La caja del pedido abierta, con el frasco y los dos decants atados con un lazo.", ['C05']),
  ("«Yo solo te regalaba la caja.»", "Vuelta a la caja negra, vacía, del frasco caro.", ['A1-3']),
  ("«Haz la prueba. Y si no notas la diferencia… es que me estabas pagando el nombre.»", "Los dos frascos juntos. El caro se apaga en sombra y el de Intenso se queda iluminado.", ['A1-5']),
  FIN],
  note="Por decidir: es un anuncio sin equivalencias. Si en la grabación se lee el nombre de un perfume de marca, deja de serlo. Se puede desenfocar lo que se escribe y dejar ver solo el resultado."),
 dict(t="Tu perfume en 3 segundos", tag="Sin equivalencias", d="Unos 33 s · el precio y lo fácil que es", rows=[
  ("«Piensa en tu perfume favorito. Ese de más de 200 euros.»", "Una mujer con los ojos cerrados, recordando su perfume. Delante, un frasco de lujo desenfocado.", ['A2-1']),
  ("«¿Ya lo tienes en mente?»", "Estantería de una perfumería de lujo. La cámara pasa de lado, despacio.", ['A2-2']),
  ("«Pues aquí lo encuentras por menos de 20.»", "El frasco de Intenso con humo dorado.", ['C03']),
  ("«Y es tan simple como esto.»", "La mano coge el móvil en la cama y lo enciende.", ['C01']),
  ("«Uno: entra en intensofragancias.com.»", "Grabación real: se escribe la web en el navegador.", [WEB]),
  ("«Dos: toca la lupa.»", "Grabación real: se toca la lupa.", [WEB]),
  ("«Tres: escribe el perfume que te encanta.»", "Grabación real: se escribe y salen las sugerencias.", [WEB]),
  ("«Ya está. Ahí lo tienes, en Intenso.»", "Una mano de mujer coge el frasco de Intenso de una superficie oscura.", ['A2-3']),
  ("«En 30, 50 o 100 mililitros, desde 6,95 euros.»", "Los tres tamaños en fila, con polvo dorado en el aire.", ['C04']),
  ("«Y dura de 8 a 12 horas en la piel.»", "Cuello con luz cálida que va bajando.", ['C07']),
  ("«¿Es para regalar? Igual de fácil: escribe el que usa esa persona.»", "El frasco con un lazo dorado, junto al árbol de Navidad.", ['C10']),
  ("«Te llega a casa en 2 o 3 días, con envío gratis desde 59 euros.»", "Unas manos reciben la caja de Intenso en la puerta de casa.", ['C08']),
  DEC, FIN],
  note="Por decidir: igual que en el 1, lo que se escribe en el buscador no debería ser el nombre de un perfume de marca."),
 dict(t="Desnudamos un Good Girl", tag="Con equivalencias", d="Mujer · unos 30 s · el frasco caro se queda en nada", rows=[
  ("«Esto es un Good Girl de Carolina Herrera. 148 euros.»", "Una modelo de negro posa con el frasco azul cerca de la cara, como en una campaña.", ['A3-1']),
  ("«Vamos a desnudarlo.»", "La cámara se acerca rápido al frasco en su mano.", ['A3-1']),
  ("«Primero, fuera la modelo de la campaña.»", "La modelo se desvanece. Quedan el frasco y su caja en un pedestal.", ['A3-1', 'A3-2']),
  ("«Fuera la caja negra y dorada.»", "La caja desaparece.", ['A3-2', 'A3-3']),
  ("«Fuera el azul del cristal.»", "El azul se va y el cristal se queda transparente.", ['A3-3', 'A3-4']),
  ("«Fuera el tacón de aguja.»", "La forma tallada se convierte en un frasco liso con una plaquita dorada, sin nada escrito.", ['A3-4', 'A3-7']),
  ("«Fuera el nombre.»", "La plaquita desaparece. Queda un frasco liso de cristal.", ['A3-7', 'A3-5']),
  ("«¿Qué queda? Un frasco de cristal con perfume dentro. Lo único que de verdad te pones.»", "El frasco liso en el pedestal. La cámara lo rodea despacio.", ['A3-5']),
  ("«Eso es Intenso. Nuestro número 187: 100 mililitros por 16,95 euros.»", "El frasco liso se convierte en el de Intenso, en el mismo pedestal.", ['A3-5', 'A3-6']),
  ("«Todo lo demás era marca.»", "La cámara se aleja y el Intenso se queda solo en la luz.", ['A3-6']),
  ("«¿Tu perfume es otro? Toca la lupa en intensofragancias.com, escríbelo y encuentra el tuyo.»", "Móvil en mano y la grabación: se escribe «Good Girl» y sale el Nº 187.", ['C01', WEB]),
  DEC, FIN],
  note="Por decidir: el frasco es inventado (no copiamos el real), así que no tiene forma de zapato. Propuesta: cambiar «Fuera el tacón de aguja» por «Fuera el frasco de diseño»."),
 dict(t="Desnudamos un Sauvage", tag="Con equivalencias", d="Hombre · unos 30 s · el mismo juego que el 3", rows=[
  ("«Esto es un Sauvage de Dior. 148 euros.»", "Un modelo con camisa oscura posa con el frasco, con luz dorada de atardecer.", ['A4-1']),
  ("«Vamos a desnudarlo.»", "La cámara se acerca rápido al frasco.", ['A4-1']),
  ("«Primero, fuera el modelo del anuncio.»", "El modelo se desvanece. Quedan el frasco y su caja en el pedestal.", ['A4-1', 'A4-2']),
  ("«Fuera la caja.»", "La caja desaparece.", ['A4-2', 'A4-3']),
  ("«Fuera el tapón de diseño.»", "El tapón esculpido cambia por uno negro sencillo.", ['A4-3', 'A4-4']),
  ("«Fuera el azul del cristal.»", "El cristal azul ahumado se vuelve transparente, con una plaquita dorada sin nada escrito.", ['A4-4', 'A4-5']),
  ("«Fuera el nombre.»", "La plaquita desaparece. Queda un frasco liso.", ['A4-5', 'A4-6']),
  ("«¿Qué queda? Un frasco de cristal con perfume dentro. Lo único que de verdad te pones.»", "El frasco liso en el pedestal. La cámara lo rodea despacio.", ['A4-6']),
  ("«Eso es Intenso. Nuestro número 222: 100 mililitros por 16,95 euros.»", "El frasco liso se convierte en el de Intenso, en el mismo pedestal.", ['A4-6', 'A3-6']),
  ("«Todo lo demás era marca.»", "La cámara se aleja y el Intenso se queda solo en la luz.", ['A3-6']),
  ("«¿Tu perfume es otro? Toca la lupa en intensofragancias.com, escríbelo y encuentra el tuyo.»", "Móvil en mano de hombre y la grabación: se escribe «Sauvage» y sale el Nº 222.", ['C02', WEB]),
  DEC, FIN],
  note="El frasco caro es inventado: rectangular, de cristal azul ahumado y con un tapón dorado esculpido, para que «fuera el azul» y «fuera el tapón» se vean."),
 dict(t="Desde el 19 de noviembre", tag="Actualidad · con equivalencias", d="Unos 25 s · alguien de casa no suelta el mando", rows=[
  ("«Si alguien en tu casa lleva desde el 19 de noviembre sin soltar el mando…»", "Salón a oscuras con la luz de la tele. Alguien de espaldas, en el sofá, con el mando.", ['A5-1']),
  ("«…ya sabes qué regalarle para cuando vuelva a salir a la calle.»", "Primer plano de las manos en el mando, con la luz de la tele parpadeando.", ['A5-2']),
  ("«Su perfume favorito. Sí, ese de 100, 200 o hasta 300 euros.»", "Estantería de una perfumería de lujo.", ['A2-2']),
  ("«En Intenso tienes su equivalencia desde 6,95 euros.»", "El frasco de Intenso con humo dorado.", ['C03']),
  ("«Y el frasco grande, de 100 mililitros, por 16,95.»", "Los tres tamaños. La cámara se acerca al de 100 ml.", ['C04']),
  ("«Entra en intensofragancias.com, toca la lupa y escribe el perfume que usa.»", "Móvil en mano y la grabación del buscador.", ['C01', WEB]),
  ("«En un segundo, ahí está el suyo.»", "Una mano coge el frasco de Intenso.", ['A2-3']),
  ("«Dura de 8 a 12 horas. Casi tanto como su partida.»", "En la mesa baja, el mando apagado junto al frasco de Intenso con un lazo dorado.", ['A5-3']),
  ("«Y en cada pedido, dos decants de regalo. Uno es para ti, por aguantar.»", DEC[1], ['C05']),
  FIN],
  note="La tele nunca enseña el juego y el mando es genérico, sin marca."),
]

TODO = [
 ('C01', 'Repetir', 'Móvil en mano de mujer, con la pantalla de frente (salió de lado).', '1, 2, 3, 5'),
 ('C08', 'Repetir', 'Las manos reciben la caja en la puerta (salió con letras sin sentido).', '2'),
 ('A2-3', 'Por hacer', 'Una mano de mujer coge el frasco de Intenso de una superficie oscura.', '2, 5'),
 ('A3-6', 'Por hacer', 'El frasco de Intenso en el pedestal de mármol negro.', '3, 4'),
 ('A3-7', 'Por hacer', 'El frasco liso con una plaquita dorada sin nada escrito.', '3'),
 ('A4-1', 'Por hacer', 'El modelo con el frasco azul ahumado.', '4'),
 ('A4-2', 'Por hacer', 'El frasco y su caja negra en el pedestal.', '4'),
 ('A4-3', 'Por hacer', 'El frasco solo, con su tapón dorado esculpido.', '4'),
 ('A4-4', 'Por hacer', 'El mismo frasco con un tapón negro sencillo.', '4'),
 ('A4-5', 'Por hacer', 'En cristal transparente, con la plaquita dorada.', '4'),
 ('A4-6', 'Por hacer', 'El frasco liso, sin plaquita.', '4'),
 ('A5-2', 'Por hacer', 'Las manos en el mando, con la luz de la tele.', '5'),
 ('A5-3', 'Por hacer', 'El mando apagado junto al frasco de Intenso con lazo.', '5'),
]

_cache = {}
def thumb(i):
    if i in _cache: return _cache[i]
    f = os.path.join(IMG, f'{i}_0.png')
    if i == WEB or ST.get(i) == 'p' or not os.path.exists(f):
        r = None
    else:
        im = Image.open(f).convert('RGB'); im.thumbnail((180, 320))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=80)
        r = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    _cache[i] = r
    return r

def cell(ids):
    out = []
    for k, i in enumerate(ids):
        if k: out.append('<span class="ar">→</span>')
        if i == WEB:
            out.append('<div class="im"><div class="ph web">WEB<br><small>grabación real</small></div><div class="id">Web</div></div>')
            continue
        st = ST.get(i, 'h'); t = thumb(i)
        lab = {'h': '', 'p': '<b class="st p">Por hacer</b>', 'r': '<b class="st r">Repetir</b>'}[st]
        pic = f'<img src="{t}">' if t else '<div class="ph">Por hacer</div>'
        out.append(f'<div class="im">{pic}<div class="id">{E(i)}</div>{lab}</div>')
    return '<div class="ims">' + ''.join(out) + '</div>'

css = """@page{size:A4;margin:14mm 13mm}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,sans-serif;color:#141414;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-size:9.5pt}
.ad{page-break-before:always}.ad:first-of-type{page-break-before:auto}
.top{display:flex;align-items:flex-start;gap:5mm;margin-bottom:5mm}
.num{font-size:40pt;font-weight:200;color:#9A7B45;line-height:.9}
.tag{display:inline-block;font-size:8pt;font-weight:700;letter-spacing:.12em;text-transform:uppercase;padding:1.2mm 3mm;border-radius:99px;margin-bottom:2mm}
.tag.no{background:#141414;color:#fff}.tag.act{background:#9A7B45;color:#fff}.tag.si{border:1.3px solid #141414}
h2{font-size:21pt;font-weight:800;letter-spacing:-.015em;line-height:1.1}
.d{font-size:9pt;color:#888;margin-top:1mm}.logo{height:5mm;margin-left:auto;margin-top:1mm}
table{width:100%;border-collapse:collapse}thead{display:table-header-group}
th{text-align:left;font-size:7.5pt;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#888;padding:0 2.5mm 2mm;border-bottom:1.5px solid #141414}
tr{page-break-inside:avoid}td{padding:2.4mm 2.5mm;border-bottom:1px solid #eaeaea;vertical-align:middle}
td.n{color:#9A7B45;font-weight:300;font-size:12pt;width:7mm}td.v{font-style:italic;width:37%;font-size:10pt;line-height:1.38}
td.s{color:#444;line-height:1.38}td.i{width:42mm}
.ims{display:flex;align-items:center;gap:1.5mm}.im{position:relative;width:12.5mm}
.im img,.ph{width:12.5mm;height:22.2mm;border-radius:1.2mm;object-fit:cover;display:block}
.ph{background:#EFEBE4;border:1px dashed #B9A27A;color:#9A7B45;font-size:6pt;font-weight:700;text-align:center;display:flex;align-items:center;justify-content:center;line-height:1.2;text-transform:uppercase}
.ph.web{background:#141414;border:0;color:#fff;font-size:7pt;letter-spacing:.06em}.ph.web small{font-size:5pt;font-weight:400;text-transform:none;letter-spacing:0;color:#bbb}
.id{font-size:6.5pt;font-weight:700;text-align:center;margin-top:.6mm}
.st{position:absolute;top:-1.4mm;left:50%;transform:translateX(-50%);white-space:nowrap;font-size:5pt;letter-spacing:.06em;text-transform:uppercase;padding:.4mm 1.2mm;border-radius:99px}
.st.p{background:#141414;color:#fff}.st.r{background:#9A7B45;color:#fff}
.ar{color:#9A7B45;font-size:10pt}
.note{margin-top:4mm;background:#F4F1EB;border-radius:2.5mm;padding:3mm 4mm;font-size:9pt;line-height:1.45}
.note b{color:#9A7B45;font-size:7.5pt;letter-spacing:.1em;text-transform:uppercase;display:block;margin-bottom:.8mm}
.cover h1{font-size:28pt;font-weight:800;letter-spacing:-.02em;line-height:1.05;margin:6mm 0 3mm}
.cover p{font-size:10.5pt;line-height:1.5;color:#333;max-width:150mm;margin-bottom:3mm}
.kpis{display:flex;gap:4mm;margin:7mm 0}.k{flex:1;border:1px solid #e3ddd2;border-radius:3mm;padding:4mm}
.k .v{font-size:24pt;font-weight:200;color:#9A7B45;line-height:1}.k .l{font-size:8.5pt;color:#666;margin-top:1.5mm;line-height:1.35}
h3{font-size:8pt;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#888;margin:6mm 0 2mm}
.todo td{padding:2mm 2.5mm;font-size:9pt}.todo td.c{font-weight:700;width:14mm}.todo td.e{width:20mm}
.leg{display:flex;gap:6mm;font-size:8.5pt;color:#555;align-items:center;margin-top:2mm}.leg span{display:flex;align-items:center;gap:1.5mm}
"""
logo = 'file://' + os.path.join(HERE, 'logo-k.svg')
cover = f'''<section class="cover"><img class="logo" style="height:6mm" src="{logo}" alt="">
<h1>Guiones con su B-roll</h1>
<p>Cada frase de los 5 guiones aprobados, con lo que se ve mientras suena y la imagen de referencia de la que sale ese vídeo.</p>
<p>Todas en vertical 9:16, oscuras, con dorado y canela. El sujeto va arriba y la franja central queda en sombra para los subtítulos en negativo. Los frascos «caros» son inventados: la marca solo la dicen la voz y los subtítulos.</p>
<div class="kpis"><div class="k"><div class="v">34</div><div class="l">imágenes de referencia para los 5 anuncios</div></div>
<div class="k"><div class="v">21</div><div class="l">ya hechas y válidas</div></div>
<div class="k"><div class="v">13</div><div class="l">por hacer (11) o por repetir (2)</div></div>
<div class="k"><div class="v">0,67 $</div><div class="l">saldo en Apimart: unas 22 imágenes a 0,03 $</div></div></div>
<div class="leg"><span><b class="st r" style="position:static;transform:none">Repetir</b> existe pero hay que rehacerla</span>
<span><b class="st p" style="position:static;transform:none">Por hacer</b> falta</span>
<span><b class="st p" style="position:static;transform:none;background:#141414">WEB</b> grabación real del buscador, sin IA</span>
<span><b style="color:#9A7B45">A → B</b> vídeo que va de una imagen a la otra</span></div>
<h3>Lo que falta</h3><table class="todo"><thead><tr><th>Imagen</th><th>Estado</th><th>Qué es</th><th>Anuncios</th></tr></thead><tbody>
{"".join(f'<tr><td class="c">{E(c)}</td><td class="e">{E(s)}</td><td>{E(q)}</td><td>{E(a)}</td></tr>' for c,s,q,a in TODO)}
</tbody></table></section>'''

pages = [cover]
for n, a in enumerate(ADS, 1):
    cls = 'act' if a['tag'].startswith('Actualidad') else ('no' if a['tag'].startswith('Sin') else 'si')
    rows = ''.join(f'<tr><td class="n">{k}</td><td class="v">{E(v)}</td><td class="s">{E(s)}</td><td class="i">{cell(ids)}</td></tr>'
                   for k, (v, s, ids) in enumerate(a['rows'], 1))
    pages.append(f'''<section class="ad"><div class="top"><span class="num">{n}</span><div>
<span class="tag {cls}">{E(a["tag"])}</span><h2>{E(a["t"])}</h2><div class="d">{E(a["d"])}</div></div>
<img class="logo" src="{logo}" alt=""></div>
<table><thead><tr><th>#</th><th>Voz en off</th><th>Lo que se ve</th><th>Imagen</th></tr></thead><tbody>{rows}</tbody></table>
<div class="note"><b>Ojo</b>{E(a["note"])}</div></section>''')
open(OUT, 'w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Intenso · Guiones con su B-roll</title><style>{css}</style></head><body>{"".join(pages)}</body></html>')
print('ok')
