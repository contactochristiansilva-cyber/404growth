# (16/12/2026) Chris: «elimina la sección garantías» y, en la sección del vídeo VSL, este vídeo:
# «Lo que facturan nuestros clientes por las noches» (~/Contenidos/video blurreado.mov, 1:02, con el nombre de las
# tiendas difuminado). Publicado en HLS en /v/noches/ como el de /v/propuesta/.
# También fuera «Resultados reales en Shopify» (#numeros), el mismo día.
# apply(h) cambia una propuesta v42 ya hecha (la usan gen42.py y noches_patch.py). Se puede pasar dos veces.
import re

SRC = '/v/noches/index.m3u8'
POSTER = '/v/noches/poster.jpg'

OLD_HEAD = re.compile(r'<div class="chap"><span class="num">02</span><span class="lb">[^<]*</span></div>\s*'
                      r'<div class="z4-h"><h2>.*?</h2><p>.*?</p></div>', re.S)
NEW_HEAD = ('<div class="chap"><span class="num">02</span><span class="lb">Mientras duermen</span></div>\n'
            '<div class="z4-h"><h2>Lo que facturan nuestros clientes por las noches.</h2>'
            '<p>1 minuto. <b>Ponedlo con sonido.</b></p></div>')


def sin_numeros(h):
    # (16/12/2026) Chris: «elimina la sección» de «Resultados reales en Shopify» (#numeros, numeros42.py)
    i = h.find('<section id="numeros">')
    if i >= 0:
        j = h.index('</section>', i) + len('</section>')
        if h[j:j + 1] == '\n': j += 1
        h = h[:i] + h[j:]
    h = re.sub(r'<style id="z4n">.*?</style>', '', h, count=1, flags=re.S)
    h = h.replace(', ["numeros", 3]', '').replace('["numeros", 3], ', '')
    assert 'id="numeros"' not in h
    return h


def sin_precio(h):
    # (16/12/2026, 13:10) Chris: «quita la sección precios de todas las propuestas» (#precio, precio42.py)
    i = h.find('<div id="precio">')
    if i >= 0:
        j = h.index('<!--ag-->', i)
        h = h[:i] + h[j:]
    h = re.sub(r'<style id="z4p">.*?</style>', '', h, count=1, flags=re.S)
    h = h.replace('<a href="#precio">Precio</a>', '')
    assert 'id="precio"' not in h
    return h


TOP_CSS = ('<style id="z4t">section#tienda.z4top{padding-top:120px!important}'
           'section#tienda.z4top .head{margin-bottom:36px}'
           '@media (max-width:760px){section#tienda.z4top{padding-top:88px!important}'
           'section#tienda.z4top .head{margin-bottom:22px}}</style>')


def sin_portada(h):
    # (16/12/2026, 18:13) Chris: «elimina la portada, quiero que se vea directamente la web completa la cual hay que
    # scrollear para ir descubriéndola». Fuera <header class="hero" id="inicio"> (portátil y móvil con el recorrido);
    # la página empieza en #tienda, con el chip de Christian en lugar de «01 La tienda».
    i = h.find('<header class="hero" id="inicio">')
    if i < 0:
        return h
    j = h.index('</header>', i) + len('</header>')
    m = re.search(r'<div class="hi">.*?</div>', h[i:j], re.S)
    chip = m.group(0) if m else ''
    if h[j:j + 1] == '\n': j += 1
    h = h[:i] + h[j:]
    h, k = re.subn(r'<section class="sec shopsec" id="tienda"><div class="wrap"><div class="chap">.*?</div>',
                   lambda _m: '<section class="sec shopsec z4top" id="tienda"><div class="wrap">' + chip, h, count=1, flags=re.S)
    assert k == 1, 'tienda'
    h = h.replace('</head>', TOP_CSS + '</head>', 1)
    h = h.replace('PARTS=[["inicio", 0], ', 'PARTS=[')
    assert 'id="inicio"' not in h
    return h


def apply(h):
    h = sin_numeros(h)
    h = sin_precio(h)
    h = sin_portada(h)
    if SRC in h and 'id="garantia"' not in h:
        return h  # ya está
    h, k = OLD_HEAD.subn(NEW_HEAD, h, count=1); assert k == 1, 'cabecera del vídeo'
    h, k = re.subn(r"(<div class=\"z4-scn\" id=\"z4scn\" style=\"background-image:url\(')[^']*('\)\">)",
                   lambda m: m.group(1) + POSTER + m.group(2), h, count=1); assert k == 1, 'póster'
    h, k = re.subn(r'(<video id="z4v"[^>]*aria-label=")[^"]*"', r'\1Vídeo · lo que facturan nuestros clientes por las noches"', h, count=1); assert k == 1, 'aria-label'
    h, k = re.subn(r"var VSL=\{src:'[^']*'", "var VSL={src:'" + SRC + "'", h, count=1); assert k == 1, 'src'
    h = h.replace('Ver el vídeo · 3 min', 'Ver el vídeo · 1 min')
    # fuera la garantía (sección, menú y contador) y se renumeran los capítulos de detrás
    i = h.find('<section class="sec" id="garantia">')
    if i >= 0:
        j = h.index('</section>', i) + len('</section>')
        if h[j:j + 1] == '\n': j += 1
        h = h[:i] + h[j:]
    h = h.replace('<a href="#garantia">Garantía</a>', '')
    h = h.replace(', ["garantia", 7]', '')
    h = h.replace('<span class="num">04</span><span class="lb">Ideas de campaña</span>', '<span class="num">03</span><span class="lb">Ideas de campaña</span>')
    h = h.replace('<span class="num">05</span><span class="lb">Plan</span>', '<span class="num">04</span><span class="lb">Plan</span>')
    assert 'id="garantia"' not in h
    return h
