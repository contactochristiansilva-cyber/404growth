from lista import B,s
import html,re
E=html.escape
N={'C':('Claude','c'),'A':('IA · Apimart','a'),'I':('Internet','i')}
rows=''
for k,b in enumerate(B,1):
    n,c=N[b[5]]
    nota=''
    if b[6].startswith('http'): nota=f'<a href="{b[6]}">{"Pexels" if "pexels" in b[6] else "Coverr"} ↗</a>'
    elif b[6]: nota=f'<small>{E(b[6])}</small>'
    d=s(b[1])-s(b[0])
    rows+=f'<tr><td class="n">{k}</td><td class="t">{b[0][:-2]}<i>{round(d)} s</i></td><td class="f">«{E(b[2])}»</td><td class="v">{E(b[3])} {nota}</td><td class="m">{"Pantalla completa" if b[4]=="F" else "A tu lado"}</td><td class="w"><b class="{c}">{n}</b></td></tr>'
from collections import Counter
C=Counter(b[5] for b in B)
fix=[
("5:56","Dices que la inversión de 25.000 a 70.000 € la tiene demostrada el INE. No he encontrado ningún dato del INE que lo diga.","Si no tienes la fuente, corta «el INE, el Instituto Nacional de Estadísticas, tiene demostrado que». En pantalla no pondré INE."),
("7:51","Dices que si entran 20 personas comprarán entre 2 y 4. Con tu dato del 1-2 %, de 20 no compra casi nadie: para 2-4 ventas hacen falta 200.","Corta de 7:51 a 8:00. La frase anterior y la siguiente enlazan bien."),
("3:47","Dices que el 17-18 % de las ventas salía de tienda. El dato real es el 17,5 % de la venta online, no de todas las ventas.","No hace falta regrabar: el gráfico dirá «de los pedidos online»."),
("3:11","Dices que Pablo Isla estaba al frente de la parte online. Era el presidente de Inditex.","Lo corrige el rótulo."),
("7:25","Dices «Shopify Post». Es Shopify POS.","Lo corrige el rótulo."),
]
F=''.join(f'<tr><td class="t">{a}</td><td>{E(b)}</td><td>{E(c)}</td></tr>' for a,b,c in fix)
H=f'''<meta charset=utf-8><style>
@page{{size:A4 landscape;margin:13mm 14mm}}
*{{box-sizing:border-box}}body{{font:400 11pt/1.42 Inter,sans-serif;color:#111311;margin:0}}
h1{{font-size:26pt;line-height:1.08;font-weight:800;letter-spacing:-.03em;margin:0 0 5mm;white-space:nowrap}}
h2{{font-size:16pt;font-weight:800;letter-spacing:-.02em;margin:0 0 3mm}}p{{margin:0 0 3mm;max-width:120ch}}
.r{{display:grid;grid-template-columns:repeat(3,1fr);gap:10mm;margin:5mm 0 6mm}}.r div{{border-top:2.5pt solid #111;padding-top:3mm}}
.r strong{{display:block;font-size:30pt;font-weight:800;letter-spacing:-.04em;line-height:1}}.r span{{font-weight:700;display:block;margin:1.5mm 0 1mm}}
table{{border-collapse:collapse;width:100%}}td,th{{text-align:left;vertical-align:top;padding:2.1mm 3mm 2.1mm 0;border-bottom:.5pt solid #d5d9d2}}
th{{font-size:9.5pt;font-weight:700;border-bottom:1.5pt solid #111}}tr{{break-inside:avoid}}thead{{display:table-header-group}}
.l td{{font-size:10.3pt}}.n{{width:9mm;color:#6d746c}}.t{{width:17mm;font-weight:700;font-variant-numeric:tabular-nums}}.t i{{display:block;font-style:normal;font-weight:400;color:#6d746c;font-size:9pt}}
.f{{width:62mm;color:#3e443d}}.m{{width:36mm}}.w{{width:29mm;padding-right:0}}
.w b{{font-weight:700}}.c{{color:#111311}}.a{{color:#1f7a5c}}.i{{color:#2b59c3}}a{{color:#2b59c3;text-decoration:none;font-weight:600;white-space:nowrap}}small{{font-size:9pt;color:#5c635b}}
.pb{{break-before:page}}</style>
<h1>B-rolls para el vídeo de Amancio Ortega</h1>
<p>{len(B)} b-rolls para 10:17 de vídeo. Con el corte de 7:51 que propongo abajo, nunca pasan 10 segundos seguidos en los que solo se te vea a ti. En cuatro de cada diez segundos el b-roll ocupa toda la pantalla; en los demás sigues saliendo tú, a veces con un gráfico al lado.</p>
<div class=r><div><strong>{C['C']}</strong><span>Los hago yo</span>Cifras, tablas, mapas, líneas de tiempo y grabaciones de tu agenda.</div>
<div><strong>{C['A']}</strong><span>IA con Apimart</span>Escenas en miniatura que explican lo que cuentas, con el estilo de tu VSL. Unos 0,17 $ cada una.</div>
<div><strong>{C['I']}</strong><span>De internet, gratis</span>Clips reales de Pexels y Coverr, y fotos de fachadas de Zara de Wikimedia Commons.</div></div>
<h2>Antes de editar: 5 frases que revisar</h2><table><thead><tr><th>Minuto<th>Qué pasa<th>Qué haría</tr></thead>{F}</table>
<div class=pb></div><h2>Lista completa, en orden</h2>
<table class=l><thead><tr><th><th>Entra<th>Mientras dices<th>Qué se ve<th>Cómo<th>Quién</tr></thead>{rows}</table>'''
open('b.html','w').write(H)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('file:///home/claude/amancio/b.html'); g.wait_for_timeout(400)
    g.pdf(path='B-rolls video Amancio YT.pdf',prefer_css_page_size=True,print_background=True); b.close()
