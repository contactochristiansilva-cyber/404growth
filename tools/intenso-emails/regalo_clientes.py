# Correo del 11/12/2026: regalo (Esenciales 30 ml) en el segundo pedido para los que ya habían comprado. Para «Crear con código» de Shopify Email y para Gmail.
import gen
gen.S = "https://intensofragancias.com"
from gen import *
S = gen.S
L = S + "/?regalo=1"
steps = "".join(card_link(t, s, L, num=n) for n, t, s in (
    ("01", "Entra desde el botón", "Se abre la ventana de tu regalo."),
    ("02", "Busca tu perfume con la lupa", "Escribe tu perfume favorito, un número o una nota que te guste."),
    ("03", "Pon este mismo correo", "El perfume entra en tu cesta a 0 €. Añade lo que quieras y paga como siempre.")))
hero = (f'<tr><td style="padding:0 24px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-radius:26px;overflow:hidden;background:{DARK}">'
        f'<tr><td style="line-height:0"><a href="{L}"><img src="{img("intenso-hero-hd.jpg", 552)}" width="552" alt="Los tres frascos de Intenso" style="display:block;width:100%;height:auto;border:0"></a></td></tr>'
        f'<tr><td class="px" style="padding:26px 32px 30px">{eyebrow("Gracias por confiar en nosotros", "#E9B872")}{h1("Tu segundo pedido lleva un perfume de regalo.", "#FFFFFF")}</td></tr></table></td></tr>\n')
body = (hero
    + row(p("Fuiste de las primeras personas en comprar en nuestra web. Ahora regalamos un perfume en el primer pedido, y no queremos que te quedes sin él.", size=16, mt=0))
    + row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:2px dashed #D19A50;border-radius:24px"><tr><td align="center" style="padding:28px 24px;text-align:center">'
          f'<div style="font-size:13px;color:{MUTED}">Tu regalo</div>'
          f'<div style="margin-top:8px;font-size:30px;line-height:1.1;font-weight:800;letter-spacing:-.03em;color:{INK}">Un Esenciales de 30 ml, gratis</div>'
          f'{p("El número que tú elijas, en tu segundo pedido. Sin fecha de caducidad.", size=14, mt=10)}'
          f'<div style="margin-top:18px">{btn("Elegir mi perfume de regalo", L, size=15)}</div></td></tr></table>', pad="26px 40px 0")
    + row(h2("Así de fácil") + '<div style="height:14px"></div>' + steps, pad="36px 40px 0")
    + row(regalo_box("Y como siempre, 2 decants de 3 ml", "De nuestros más vendidos, en cada pedido."), pad="24px 40px 0")
    + row(f'<p style="margin:0;font-size:12px;line-height:1.55;color:{MUTED};text-align:center">Un regalo por persona, para quien compró en intensofragancias.com antes del 11 de diciembre. Válido en tu segundo pedido online, sin fecha de caducidad. Pedido mínimo de 19,95 €, con el envío incluido.</p>', pad="26px 40px 0"))
html = page("Tu segundo pedido lleva un perfume de regalo", body, pre="Un Esenciales de 30 ml, gratis, por haber confiado en nosotros.")
open("regalo_clientes.html", "w", encoding="utf-8").write(html)
print(len(html))
