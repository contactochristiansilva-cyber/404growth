# «El precio» (16/12/2026), en las propuestas v42, justo después del vídeo (antes de «Elige día y hora»).
# Chris eligió en Claude Design («Propuestas · Sección de precio») la opción A, «Dos tarjetas»:
#   1.440 € IVA incluido hasta 50 productos · 1.740 € IVA incluido hasta 100 productos ·
#   productos nuevos cada mes: precio a consultar.
# Va dentro de la sección del vídeo (#video), así el contador sigue igual (PARTS) y el botón
# «Agendar reunión gratuita ↓» del vídeo sigue bajando a la agenda.
# Sin backdrop-filter, blur ni animaciones (fluidez en el móvil). Sin JS.

CSS = r'''<style id="z4p">
#precio{padding:88px 0 8px;text-align:center;color:var(--ink)}
#precio .chap{justify-content:center}
#precio h2.zp-t{margin:0 auto;max-width:1040px;font-size:clamp(38px,4.6vw,60px);line-height:1.02;letter-spacing:-.035em;font-weight:700;text-wrap:balance}
#precio h2.zp-t span{display:block;font-weight:400;color:var(--mute2)}
#precio .zp-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;max-width:1000px;margin:44px auto 0;text-align:left}
#precio .zp-c{background:#fff;border:1px solid var(--line);border-radius:28px;padding:40px;display:flex;flex-direction:column;gap:22px;box-shadow:0 18px 40px -28px rgba(42,36,30,.35);min-width:0}
#precio .zp-c.d{background:var(--ink);border-color:var(--ink);color:#fff;box-shadow:0 24px 50px -28px rgba(20,17,16,.6)}
#precio .zp-k{display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:15px;font-weight:600;color:var(--mute)}
#precio .zp-c.d .zp-k{color:#B9B1AC}
#precio .zp-b{font-size:12px;font-weight:600;background:#D4F27A;color:#141110;border-radius:99px;padding:5px 11px;white-space:nowrap}
#precio .zp-p{display:flex;align-items:baseline;flex-wrap:wrap;gap:6px 12px}
#precio .zp-p strong{font-size:clamp(56px,6vw,76px);font-weight:700;letter-spacing:-.045em;line-height:1;white-space:nowrap}
#precio .zp-p span{font-size:15px;color:var(--mute)}
#precio .zp-c.d .zp-p span{color:#B9B1AC}
#precio .zp-l{height:1px;background:var(--line)}
#precio .zp-c.d .zp-l{background:rgba(255,255,255,.12)}
#precio ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:12px;font-size:16px;color:var(--ink)}
#precio .zp-c.d ul{color:#E6DFDA}
#precio li{display:flex;gap:10px;align-items:center}
#precio li svg{width:18px;height:18px;flex:none;fill:none;stroke:#2E7A64;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
#precio .zp-c.d li svg{stroke:#D4F27A}
#precio li.m{display:none}
#precio .zp-x{max-width:1000px;margin:20px auto 0;box-sizing:border-box;border:1px dashed var(--line);border-radius:22px;padding:22px 28px;display:flex;align-items:center;justify-content:space-between;gap:24px;text-align:left}
#precio .zp-x b{display:block;font-size:18px;font-weight:600}
#precio .zp-x small{display:block;font-size:15px;color:var(--mute);margin-top:4px}
@media (max-width:760px){
 #precio{padding:64px 0 0}
 #precio h2.zp-t{font-size:38px;line-height:1.04}
 #precio h2.zp-t span{font-size:26px;margin-top:6px}
 #precio .zp-g{grid-template-columns:1fr;gap:16px;margin-top:28px}
 #precio .zp-c{padding:28px 24px;border-radius:24px;gap:16px}
 #precio .zp-k{font-size:14px}
 #precio .zp-b{font-size:11px;padding:4px 10px}
 #precio .zp-p strong{font-size:56px}
 #precio .zp-p span{font-size:13px}
 #precio ul{font-size:15px;gap:10px}
 #precio li svg{width:16px;height:16px}
 #precio .zp-c.d li.f{display:none}#precio .zp-c.d li.m{display:flex}
 #precio .zp-x{flex-direction:column;text-align:center;padding:20px;gap:16px;border-radius:20px;margin-top:16px}
 #precio .zp-x b{font-size:16px}#precio .zp-x small{font-size:14px}
 #precio .zp-x .cta{width:100%;justify-content:center;box-sizing:border-box}
}
</style>'''

_OK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7"/></svg>'


def _li(t, c=''):
    return f'<li{(" class=" + chr(34) + c + chr(34)) if c else ""}>{_OK}{t}</li>'


HTML = ('<div id="precio">'
        '<div class="chap"><span class="lb">El precio</span></div>'
        '<h2 class="zp-t">Precio cerrado.<span>Según cuántos productos subáis.</span></h2>'
        '<div class="zp-g">'
        '<div class="zp-c"><div class="zp-k">Hasta 50 productos</div>'
        '<div class="zp-p"><strong>1.440 €</strong><span>IVA incluido</span></div><div class="zp-l"></div><ul>'
        + _li('Tienda online con vuestra marca') + _li('Hasta 50 productos con sus fotos')
        + _li('Tarjeta, Bizum y Apple Pay') + _li('Abierta en 15 días') + '</ul></div>'
        '<div class="zp-c d"><div class="zp-k">Hasta 100 productos<span class="zp-b">Catálogo grande</span></div>'
        '<div class="zp-p"><strong>1.740 €</strong><span>IVA incluido</span></div><div class="zp-l"></div><ul>'
        + _li('Todo lo anterior', 'm') + _li('Tienda online con vuestra marca', 'f')
        + _li('Hasta 100 productos con sus fotos') + _li('Tarjeta, Bizum y Apple Pay', 'f')
        + _li('Abierta en 15 días', 'f') + '</ul></div>'
        '</div>'
        '<div class="zp-x"><div><b>¿Vais a subir productos nuevos cada mes?</b>'
        '<small>Lo montamos a vuestra medida. Precio a consultar.</small></div>'
        '<a class="cta" href="#agenda" data-ag="1">Reservar 30 min<span>→</span></a></div>'
        '</div>\n')
