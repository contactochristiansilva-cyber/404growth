"""La demo de una empresa. Archivos comunes en b2b/comun/, la página en b2b/<slug>/demo/index.html (rutas relativas: se abre también desde el Mac)."""
import json,re,sys
sys.path.insert(0,'/home/claude/b2b/web'); sys.path.insert(0,'/home/claude/b2b')
from temas import *; from lib import IC
CNT=open('/home/claude/404growth/prospeccion/l33/tpl/counter.html',encoding='utf-8').read()
def contador(slug,parts):
    c=re.sub(r'var slug="[^"]*"',f'var slug="{slug}"',CNT); c,n=re.subn(r'PARTS=\[\[.*?\]\];',lambda _: 'PARTS='+json.dumps(parts,ensure_ascii=False)+';',c); assert n==1 and f'var slug="{slug}"' in c; return c
icons=dict(IC,x='<path d="M6 6l12 12M18 6L6 18"/>')
I=lambda k,s=19: f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icons[k]}</svg>'
C='../../comun/'
def pagina(e):
    n=e['n']; f=e['f']; x=e['x']
    emp=dict(n=n,slug=e['slug'],img=C+'img/',alm=e['alm'],z=e['z'],hero=FOTO[f]+'.jpg'); emp.update({k:x[k] for k in ('iva','imp','margen','base','cli','lug') if k in x})
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{n} · demo de la plataforma</title><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="{T[f]['soft']}">
<link rel="stylesheet" href="{C}motor.css?v=1"><style>{css(f)}</style>
</head><body>
<div id="demo"><div class="w"><p><b>Demo para {n}, hecha por 404 Growth.</b> Productos, precios y clientes de muestra.</p>
<div class="seg" role="group" aria-label="Quién eres"><button type="button" data-a="rol" data-v="cli" aria-pressed="true">Vuestro cliente</button><button type="button" data-a="rol" data-v="eq" aria-pressed="false">Vuestro equipo</button></div>
<div class="dact"><a class="b wa" id="wa" href="#" target="_blank" rel="noopener" aria-label="Escribir a Christian por WhatsApp">{I('chat')}<span>WhatsApp</span></a><button type="button" class="b wh rs" data-a="resv">Reservar 30 min</button></div></div></div>
<header id="cab"></header>
<main class="w"></main>
<footer id="pie"><div class="w"><span>Demo de 404 Growth para {n}. No es la web oficial de {n}, y nada de lo que pidas aquí se envía. <a href="../">Volver a la propuesta</a></span><button type="button" class="lk" data-a="reset">Empezar de nuevo</button></div></footer>
<div id="guia"></div><div id="to" role="status" aria-live="polite"></div>
<dialog id="dlg" aria-label="Detalle"></dialog>
<dialog id="resv" aria-label="Reservar una llamada"><button type="button" class="cx" data-a="cierra" aria-label="Cerrar">{I('x',22)}</button><section id="agenda" class="ag" data-slug="{e['slug']}-b2b" data-biz="{n}" data-sec="otro" data-b2b="1" aria-label="La agenda"><div class="ag-w"><h2 style="font-size:clamp(28px,4vw,40px);margin:6px 50px 20px 0">Elige día y hora.</h2><div class="ag-app"></div></div></section></dialog>
<script>window.EMP={json.dumps(emp,ensure_ascii=False)};window.ICONOS={json.dumps(icons)};</script>
<script src="{C}cat/{f}.js?v=1"></script><script src="{C}motor.js?v=1"></script><script src="../../../agenda.js?v=2"></script>
{contador(e['slug']+'-b2b-demo',[])}
</body></html>
'''
