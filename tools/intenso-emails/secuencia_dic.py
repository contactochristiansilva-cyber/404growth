# Secuencia de 3 campañas para suscriptores (diciembre de 2026), en este orden:
# 1 Novedades · 2 Tu perfume de siempre por menos de 20 € · 3 Los 5 más vendidos.
# Cada correo acaba con el bloque del buscador («Encuentra tu perfume favorito»).
# Escribe dos versiones de cada uno: <n>.html (vista previa) y <n>_shopify.html
# (para «Crear con código» de Shopify Email: enlace de baja y píxel de apertura).
import gen
gen.S = "https://intensofragancias.com"
from gen import *
S = gen.S
SEARCH = S + "/search"

LINE_C = {"Esenciales": GOLD, "Nicho": GOLD, "Extractos": GOLD}


def buscador():
    """Bloque final de cada correo: el buscador por nombre."""
    return row(
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{DARK};border-radius:26px">'
        f'<tr><td align="center" style="padding:34px 28px 30px;text-align:center">'
        f'{eyebrow("La lupa de Intenso", "#E9B872")}'
        f'<div style="margin-top:10px;font-size:26px;line-height:1.12;font-weight:800;letter-spacing:-.03em;color:#FFFFFF">¿Cuál es tu perfume favorito?</div>'
        f'<p style="margin:10px 0 18px;font-size:14px;line-height:1.55;color:#D9D2C7">Escribe el que usas y te decimos cuál es el nuestro.</p>'
        f'<table role="presentation" cellpadding="0" cellspacing="0" align="center"><tr><td style="background:#FFFFFF;border-radius:999px">'
        f'<a href="{SEARCH}" style="display:inline-block;padding:15px 28px;font-size:15px;font-weight:700;color:{INK};text-decoration:none;border-radius:999px">Encuentra tu perfume favorito</a>'
        f'</td></tr></table></td></tr></table>', pad="36px 24px 0")


def lupa_mock():
    """La barra de búsqueda de la web, dibujada (es un enlace)."""
    return (f'<a href="{SEARCH}" style="text-decoration:none;display:block">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FFFFFF;border-radius:999px">'
            f'<tr><td width="40" style="padding:6px 0 6px 18px;font-size:17px;color:{INK}">&#9906;</td>'
            f'<td style="padding:6px 8px;font-size:14px;color:#8C8378;white-space:nowrap">Tu perfume favorito…</td>'
            f'<td width="96" align="right" style="padding:6px 6px 6px 0"><span style="display:inline-block;background:{INK};color:#FFFFFF;font-size:13px;font-weight:700;padding:11px 18px;border-radius:999px">Buscar</span></td>'
            f'</tr></table></a>')


def prod_cell(hnd, num, line, who, notes, price, im, w=250):
    u = f"{S}/products/{hnd}"
    return (f'<td width="50%" valign="top" style="padding:0 7px 24px">'
            f'<a href="{u}" style="text-decoration:none;color:{INK}"><img src="{img(im, w)}" width="{w}" alt="Notas del {num}" '
            f'style="display:block;width:100%;max-width:{w}px;height:auto;border-radius:14px;border:0;background:{CREAM}"></a>'
            f'<div style="margin-top:10px;font-size:11px;font-weight:600;letter-spacing:.06em;color:{GOLD};text-transform:uppercase">{line} · {who}</div>'
            f'<div style="font-size:16px;font-weight:700;color:{INK}">{num}</div>'
            f'<div style="font-size:12px;line-height:1.45;color:{MUTED};margin-top:2px">{notes}</div>'
            f'<div style="font-size:13px;font-weight:600;color:{INK};margin:6px 0 10px">{price}</div>'
            f'<a href="{u}" style="display:block;background:{INK};color:#FFFFFF;text-align:center;text-decoration:none;font-size:13px;font-weight:600;padding:11px 0;border-radius:999px">Ver perfume</a></td>')


def grid(cells, per=2):
    rows = "".join("<tr>" + "".join(cells[i:i + per]) + "</tr>" for i in range(0, len(cells), per))
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{rows}</table>'


def hero_img(name, alt, eb, title, cta=None, href=None):
    c = f'<div style="margin-top:16px">{btn(cta, href, dark=False)}</div>' if cta else ""
    return (f'<tr><td style="padding:0 24px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-radius:26px;overflow:hidden;background:{DARK}">'
            f'<tr><td style="line-height:0"><a href="{href or S}"><img src="{img(name, 552)}" width="552" alt="{alt}" style="display:block;width:100%;height:auto;border:0"></a></td></tr>'
            f'<tr><td class="px" style="padding:26px 32px 30px">{eyebrow(eb, "#E9B872")}{h1(title, "#FFFFFF")}{c}</td></tr></table></td></tr>\n')


EXTRA_CSS = ""


def finish(name, title, body, pre):
    html = page(title, body, pre=pre).replace(" .nav{font-size:12px!important}\n", " .nav{font-size:12px!important}\n" + EXTRA_CSS)
    open(name + ".html", "w", encoding="utf-8").write(html)
    shop = html.replace(
        '>Privacidad</a></p>',
        '>Privacidad</a> &nbsp;·&nbsp; <a href="{{ unsubscribe_link }}" style="color:#D9D2C7;text-decoration:none">Darse de baja</a></p>', 1)
    shop = shop.replace("</table></td></tr></table></body></html>", "</table></td></tr></table>{{ open_tracking_block }}</body></html>")
    assert "{{ unsubscribe_link }}" in shop and "{{ open_tracking_block }}" in shop
    open(name + "_shopify.html", "w", encoding="utf-8").write(shop)
    return len(html)


# ---------- 1 · Novedades ----------
NOV = [("8001", "Nº 8001", "Nicho", "Unisex", "Pistacho, pera y nata", "Desde 11,95 €",
        "9998204977789286-f93b3912-93fb-4446-9972-98144339cc33-image_task_01M7QTJHKZAWHNY1WNW1ZCWF7C_0.png"),
       ("8002", "Nº 8002", "Nicho", "Unisex", "Cereza, praliné y palo santo", "Desde 11,95 €",
        "9998204977786700-896345c9-d9ea-4ae4-b5b6-8bfdc5641ff3-image_task_01M7QTJM4C6FQRE06RF274JM7W_0.png"),
       ("868", "Nº 868", "Nicho", "Unisex", "Lima, albahaca y vetiver", "Desde 11,95 €",
        "9998204977678545-01be1cc4-4a04-4dc3-ab9f-fe9012d77efc-image_task_01M7QTNXRJTBRDGHNTRSM1FJB4_0.png"),
       ("f313", "Nº F313", "Extractos", "Unisex", "Maracuyá, jengibre y vainilla", "Desde 14,95 €",
        "9998204976810739-36669cc4-cd94-445e-a204-5c8f8e14ad13-image_task_01M7QVGD7K2GQEHAHD75ZC8GZW_0.png"),
       ("1130", "Nº 1130", "Esenciales", "Para ella", "Naranja amarga, jazmín y benjuí", "Desde 6,95 €", "intenso-notas-1130.jpg"),
       ("2038", "Nº 2038", "Esenciales", "Para él", "Cardamomo, lavanda y cuero", "Desde 6,95 €", "intenso-notas-2038.jpg")]

amb_cells = "".join(
    f'<td width="33%" valign="top" style="padding:0 5px"><a href="{S}/products/ambientador-{h}" style="text-decoration:none;color:{INK}">'
    f'<img src="{img("ambientador-" + h + ".jpg", 160)}" width="160" alt="Ambientador {t}" style="display:block;width:100%;max-width:160px;height:auto;border-radius:14px;border:0">'
    f'<b style="display:block;margin-top:8px;font-size:14px">{t}</b></a></td>'
    for h, t in (("baccarat", "Baccarat"), ("blancolate", "Blancolate"), ("santal", "Santal")))

b1 = (hero_img("intenso-hero-hd.jpg", "Los frascos de Intenso", "Recién llegados", "10 perfumes nuevos en la tienda.",
               "Ver las novedades", S + "/collections/novedades")
      + row(p("Han entrado diez números nuevos: de Esenciales, de Nicho y un Extracto. Estos son seis de ellos.", size=16, mt=0))
      + row(grid([prod_cell(*x) for x in NOV]), pad="26px 34px 0")
      + row(f'<div style="text-align:center">{btn("Ver los 10 nuevos", S + "/collections/novedades")}</div>', pad="4px 40px 0")
      + row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{CREAM};border-radius:24px">'
            f'<tr><td style="padding:28px 24px 24px">{eyebrow("Para casa")}'
            f'<div style="margin-top:8px;font-size:24px;line-height:1.15;font-weight:800;letter-spacing:-.02em;color:{INK}">Y 7 ambientadores, desde 15,95 €.</div>'
            f'{p("Baccarat, Pure Erba, Nómada, Tonka, Pure Musk, Blancolate y Santal. Para el salón, el armario o la entrada.", size=14, mt=8)}'
            f'<div style="height:18px"></div><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>{amb_cells}</tr></table>'
            f'<div style="margin-top:18px;text-align:center">{btn("Ver los ambientadores", S + "/collections/ambientadores")}</div></td></tr></table>', pad="36px 24px 0")
      + row(regalo_box("2 decants de 3 ml de regalo", "De nuestros más vendidos, en cada pedido."), pad="24px 40px 0")
      + buscador())

# ---------- 2 · Tu perfume de siempre ----------
precio_rows = "".join(
    f'<tr><td style="padding:12px 0;border-top:1px solid {LINE};font-size:15px"><a href="{S}/collections/{h}" style="color:{INK};text-decoration:none"><b>{t}</b></a>'
    f'<br><span style="font-size:12px;color:{MUTED}">{d}</span></td>'
    f'<td align="right" style="padding:12px 0;border-top:1px solid {LINE};font-size:15px;font-weight:700;white-space:nowrap">{pr}</td></tr>'
    for t, h, d, pr in (("Esenciales", "esenciales", "De 8 a 10 horas", "16,95 €"),
                        ("Nicho", "nicho", "De 8 a 12 horas", "22,95 €"),
                        ("Extractos", "extractos", "Los más concentrados", "29,95 €")))

b2 = (row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{DARK};border-radius:26px">'
          f'<tr><td style="padding:34px 30px 32px">{eyebrow("Así de fácil", "#E9B872")}{h1("Tu perfume de siempre, por menos de 20 €.", "#FFFFFF")}'
          f'<p style="margin:12px 0 22px;font-size:15px;line-height:1.55;color:#D9D2C7">Escribe el nombre del perfume que usas y te decimos cuál es el nuestro.</p>'
          f'{lupa_mock()}</td></tr></table>', pad="0 24px")
      + row(h2("En tres pasos") + '<div style="height:14px"></div>'
            + card_link("Escribe su nombre", "El perfume que usas, aunque no sepas cómo se escribe.", SEARCH, num="01")
            + card_link("Te enseñamos el tuyo", "Su número de Intenso, con sus notas y para quién es.", SEARCH, num="02")
            + card_link("Elige el tamaño", "30, 50 o 100 ml, y la recarga de 500 ml.", SEARCH, num="03"), pad="36px 40px 0")
      + row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{CREAM};border-radius:24px;overflow:hidden"><tr>'
            f'<td width="220" class="stack" valign="top" style="line-height:0"><img src="{img("intenso-mano100-esenciales.jpg", 220)}" width="220" alt="Un frasco de 100 ml de Intenso en la mano" style="display:block;width:220px;height:auto;border:0"></td>'
            f'<td class="stack" valign="top" style="padding:24px 24px 18px">{eyebrow("El frasco de 100 ml")}'
            f'<div style="margin-top:6px;font-size:20px;line-height:1.2;font-weight:800;letter-spacing:-.02em;color:{INK}">Lo que cuesta en cada línea</div>'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:12px">{precio_rows}</table>'
            f'<p style="margin:8px 0 0;font-size:12px;color:{MUTED}">El de 30 ml, desde 6,95 €.</p></td></tr></table>', pad="28px 24px 0")
      + row(card_link("¿No sale el tuyo?", "Escríbenos por WhatsApp con su nombre y te decimos cuál es.", WA), pad="20px 40px 0")
      + row(regalo_box("2 decants de 3 ml de regalo", "De nuestros más vendidos, en cada pedido."), pad="14px 40px 0")
      + buscador())

# ---------- 3 · Los 5 más vendidos ----------
TOP = [("f338", "Nº F338", "Nicho", "Unisex", "Fresia, malvavisco y nata", "Tarde y noche", "Desde 11,95 €",
        "9998204977647816-9a662b61-676f-45e5-8708-1c1909880b83-image_task_01M7QTPVRMJ93SFHG3R8GZB8WK_0.png"),
       ("1126", "Nº 1126", "Esenciales", "Para ella", "Flor de peral, peonía y vainilla", "Tarde y noche", "Desde 6,95 €",
        "9998204977118106-cecbe165-2c9c-4a9c-a134-5149799a9268-image_task_01M7QV711K1F0BC4R2WDZY6MZ1_0.png"),
       ("8004", "Nº 8004", "Nicho", "Unisex", "Orquídea de vainilla, azúcar moreno y ámbar", "Tarde y noche", "Desde 11,95 €",
        "9998204977717638-2ec9218d-8680-4825-903a-9c10ee00ac22-image_task_01M7QTMQJJBGK1PEV1GJKVW9V4_0.png"),
       ("590", "Nº 590", "Nicho", "Unisex", "Caramelo, miel y vainilla", "Tarde y noche", "Desde 11,95 €",
        "9998204977863698-108bcaf1-8514-43c6-951e-68b903bec3de-image_task_01M7QTG8YK6GRYM4D58T2W1J9Z_0.png"),
       ("h162", "Nº H162", "Esenciales", "Para él", "Piña, vainilla y haba tonka", "Tarde y noche", "Desde 6,95 €", "intenso-notas-h162.jpg")]


def top_row(i, hnd, num, line, who, notes, when, price, im):
    u = f"{S}/products/{hnd}"
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 14px;background:{CREAM2};border-radius:22px;overflow:hidden"><tr>'
            f'<td width="150" valign="top" style="line-height:0"><a href="{u}"><img src="{img(im, 150)}" width="150" alt="Notas del {num}" style="display:block;width:150px;height:auto;border:0"></a></td>'
            f'<td valign="middle" style="padding:16px 18px">'
            f'<div style="font-size:40px;line-height:1;font-weight:300;color:{GOLD}">{i}</div>'
            f'<div style="margin-top:8px;font-size:11px;font-weight:600;letter-spacing:.06em;color:{GOLD};text-transform:uppercase">{line} · {who}</div>'
            f'<div style="font-size:20px;font-weight:800;letter-spacing:-.02em;color:{INK}">{num}</div>'
            f'<div style="font-size:13px;line-height:1.45;color:{BODY};margin-top:4px">{notes}</div>'
            f'<div style="font-size:12px;color:{MUTED};margin-top:4px">{when} · <span style="white-space:nowrap">{price}</span></div>'
            f'<table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:14px"><tr><td style="background:{INK};border-radius:999px">'
            f'<a href="{u}" style="display:inline-block;padding:11px 20px;font-size:13px;font-weight:600;color:#FFFFFF;text-decoration:none">Ver perfume</a></td></tr></table>'
            f'</td></tr></table>')


b3 = (row(f'<div style="text-align:center">{eyebrow("Lo que más se llevan")}'
          f'<h1 class="h1" style="margin:10px 0 0;font-size:36px;line-height:1.06;font-weight:800;letter-spacing:-.03em;color:{INK}">Los 5 más vendidos.</h1>'
          f'{p("Los que más se repiten en los pedidos de la web. Si dudas, empieza por uno de estos.", size=15)}</div>', pad="4px 40px 0")
      + row("".join(top_row(i + 1, *x) for i, x in enumerate(TOP)), pad="28px 24px 0")
      + row(card_link("¿Quieres probar varios?", "Llévate tres de la misma línea en un Trío, por un euro menos.", S + "/pages/packs"), pad="10px 40px 0")
      + row(regalo_box("2 decants de 3 ml de regalo", "De nuestros más vendidos, en cada pedido."), pad="14px 40px 0")
      + buscador())

if __name__ == "__main__":
    print(finish("dic1_novedades", "10 perfumes nuevos en la tienda", b1, "Diez números nuevos y siete ambientadores para casa."))
    print(finish("dic2_tu_perfume", "Tu perfume de siempre, por menos de 20 €", b2, "Escribe su nombre en la lupa y te decimos cuál es el tuyo."))
    print(finish("dic3_mas_vendidos", "Los 5 más vendidos", b3, "Los perfumes que más se repiten en los pedidos de la web."))
