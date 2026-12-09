# Resultados reales en Shopify (9/12/2026): sustituye a «Los números» (25/11/2026) en las propuestas v42,
# entre la tienda («Así se vería X online.») y el vídeo. Mismo id="numeros" para el contador (PARTS).
# Chris eligió en Claude Design («Propuestas · Resultados reales en Shopify») la opción A con los colores de la B:
# fondo claro, las dos capturas del panel de Shopify lado a lado (una debajo de otra en el móvil).
# Capturas de «Últimos 7 días» (del 2 al 9 dic 2026): Kiss of Life 544,50 € y 8 pedidos; Intenso 689,15 € y 17.
# El titular dice «en sus primeros días» (no «primeros 7 días»): las capturas llevan la fecha y abrieron el 27 y el 29 nov.
# Fotos en /casos/ (web117-404growth/casos/, fuente en prospeccion/l33/casos/): kol-7d.webp, int-7d.webp y sus -m (móvil).
# Sin backdrop-filter ni blur ni animaciones (fluidez en el móvil). Sin JS.

CSS = r'''<style id="z4n">
#numeros{--fg:#111311;--soft:#5E6B63;--forest:#0B2B26;--green:#2E7A64;--line:#E3E7DF;
 background:#F6F7F3;color:var(--fg);padding:96px 0 88px;text-align:center}
#numeros .zr-w{max-width:1200px;margin:0 auto;padding:0 max(20px,env(safe-area-inset-left,0px));display:flex;flex-direction:column;align-items:center;gap:48px}
#numeros .zr-hd{display:flex;flex-direction:column;align-items:center;gap:16px}
#numeros .zr-eb{font-size:13px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--green)}
#numeros h2.zr-t{margin:0;max-width:980px;font-size:clamp(30px,4.4vw,54px);line-height:1.08;letter-spacing:-.025em;font-weight:700;color:var(--fg);text-wrap:balance}
#numeros h2.zr-t span{font-weight:300;color:var(--soft)}
#numeros .zr-g{width:100%;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px;text-align:left}
#numeros .zr-c{display:flex;flex-direction:column;gap:18px;padding:28px;border-radius:28px;background:#fff;border:1px solid var(--line);box-shadow:0 10px 30px rgba(11,43,38,.06);min-width:0}
#numeros .zr-top{display:flex;justify-content:space-between;align-items:center;gap:12px}
#numeros .zr-top img{display:block;width:auto;filter:brightness(0)}
#numeros .zr-top img.k{height:34px}#numeros .zr-top img.i{height:28px}
#numeros .zr-top span{font-size:14px;color:var(--soft);text-align:right}
#numeros .zr-n{display:flex;align-items:baseline;flex-wrap:wrap;gap:6px 16px}
#numeros .zr-n strong{font-size:clamp(44px,5vw,64px);line-height:1;font-weight:700;letter-spacing:-.03em;color:var(--forest);font-variant-numeric:tabular-nums}
#numeros .zr-n span{font-size:17px;color:var(--soft)}
#numeros .zr-shot{border-radius:14px;overflow:hidden;background:#fff;border:1px solid var(--line)}
#numeros .zr-bar{height:28px;background:#EDEFEA;display:flex;align-items:center;gap:6px;padding:0 12px}
#numeros .zr-bar i{width:9px;height:9px;border-radius:50%;background:#D6D8D3}
#numeros .zr-bar em{margin-left:10px;font-style:normal;font-size:11px;color:#5B635D;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#numeros .zr-shot img{display:block;width:100%;height:auto}
#numeros p.zr-ft{margin:-16px 0 0;max-width:760px;font-size:15px;line-height:1.5;color:var(--soft)}
#numeros a.zr-cta{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:56px;padding:0 28px;border-radius:99px;background:var(--forest);color:#fff;font-size:17px;font-weight:600;text-decoration:none;box-shadow:0 12px 28px -12px rgba(11,43,38,.45)}
#numeros a.zr-cta:focus-visible{outline:2px solid var(--green);outline-offset:3px}
@media (max-width:760px){
 #numeros{padding:56px 0 52px}
 #numeros .zr-w{gap:32px;padding:0 max(16px,env(safe-area-inset-left,0px))}
 #numeros .zr-eb{font-size:12px}
 #numeros .zr-g{grid-template-columns:1fr;gap:20px}
 #numeros .zr-c{padding:20px;gap:14px;border-radius:24px}
 #numeros .zr-top img.k{height:26px}#numeros .zr-top img.i{height:22px}
 #numeros .zr-top span{font-size:12px}
 #numeros .zr-n{flex-direction:column;gap:2px}
 #numeros .zr-n strong{font-size:46px}
 #numeros .zr-n span{font-size:15px}
 #numeros .zr-bar{display:none}
 #numeros .zr-shot{border-radius:12px}
 #numeros p.zr-ft{margin-top:-8px;font-size:13px}
}
</style>'''

BAR = '<div class="zr-bar"><i></i><i></i><i></i><em>Shopify · Informes y estadísticas</em></div>'

HTML = '''<section id="numeros"><div class="zr-w">
<div class="zr-hd"><span class="zr-eb">Últimos 7 días · Datos de su Shopify</span>
<h2 class="zr-t">Esto es lo que ha vendido la tienda de nuestro cliente <span>en sus primeros días vendiendo online.</span></h2></div>
<div class="zr-g">
<div class="zr-c"><div class="zr-top"><img class="k" src="/casos/kol-logo-w.png" alt="Kiss of Life"><span>Moda · Oviedo y Gijón</span></div>
<div class="zr-n"><strong>544,50 €</strong><span>8 pedidos · del 2 al 9 dic</span></div>
<div class="zr-shot">''' + BAR + '''<picture><source media="(max-width:760px)" srcset="/casos/kol-7d-m.webp"><img src="/casos/kol-7d.webp" width="1200" height="527" alt="Panel de Shopify de Kiss of Life: 544,50 € en ventas y 8 pedidos en los últimos 7 días" loading="lazy" decoding="async"></picture></div></div>
<div class="zr-c"><div class="zr-top"><img class="i" src="/casos/int-logo-w.svg" alt="Intenso Fragancias"><span>Perfumería · Torremolinos</span></div>
<div class="zr-n"><strong>689,15 €</strong><span>17 pedidos · del 2 al 9 dic</span></div>
<div class="zr-shot">''' + BAR + '''<picture><source media="(max-width:760px)" srcset="/casos/int-7d-m.webp"><img src="/casos/int-7d.webp" width="1200" height="527" alt="Panel de Shopify de Intenso Fragancias: 689,15 € en ventas y 17 pedidos en los últimos 7 días" loading="lazy" decoding="async"></picture></div></div>
</div>
<p class="zr-ft">Capturas del panel de Shopify de cada tienda, últimos 7 días (del 2 al 9 dic 2026). Kiss of Life abrió el 27 nov e Intenso el 29 nov. Clientes reales de 404 Growth.</p>
<a class="zr-cta" href="#agenda" data-ag="1">Hacemos la vuestra en 30 min</a>
</div></section>
'''

JS = ''
