#!/usr/bin/env python3
"""Demo B2B por sector. python3 build.py <sector> <nombre> <slug> <salida.html> [--web]
Sin --web sale una página suelta (con sus fotos al lado, en img/) para verla en privado.
Con --web enlaza a los archivos comunes de 404growth.com/b2b/demo/ y lleva el contador de visitas."""
import sys,os,json,re
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','gen') if os.path.isdir(os.path.join(H,'..','gen')) else os.path.join(H,'..'))
from lib import IC
SM='<meta name="claude:search" content="Demo de una plataforma B2B para un distribuidor de material de obra. Se busca en el catálogo, se hace un presupuesto escribiendo la obra, se confirma un pedido y se ve entrar en la vista del almacén. Portal de pedidos para clientes profesionales.">\n'
R=lambda p: open(os.path.join(H,p),encoding='utf-8').read()
def page(sec,n,slug,web=False,prop=''):
    icons=dict(IC,x='<path d="M6 6l12 12M18 6L6 18"/>')
    img='/b2b/demo/img/' if web else 'img/'
    ag=os.path.join('/home/claude/404growth/tools/agenda/agenda.js')
    js=lambda f: f'<script src="/b2b/demo/{f}"></script>' if web else '<script>\n'+R(f).replace('</script','<\\/script')+'\n</script>'
    css='<link rel="stylesheet" href="/b2b/demo/motor.css">' if web else '<style>\n'+R('motor.css')+'</style>'
    agenda='<script src="/agenda.js"></script>' if web else '<script>\n'+open(ag,encoding='utf-8').read().replace('/christian-hola.jpg','img/christian.jpg').replace('</script','<\\/script')+'\n</script>'
    I=lambda k,s=19: f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icons[k]}</svg>'
    body=f'''<div id="demo"><div class="w"><p><b>Demo para {n}, hecha por 404 Growth.</b> Productos, precios y clientes de muestra.</p>
<div class="seg" role="group" aria-label="Quién eres"><button type="button" data-a="rol" data-v="cli" aria-pressed="true">Vuestro cliente</button><button type="button" data-a="rol" data-v="eq" aria-pressed="false">Vuestro equipo</button></div>
<div class="dact"><a class="b wa" id="wa" href="#" target="_blank" rel="noopener" aria-label="Escribir a Christian por WhatsApp">{I('chat')}<span>WhatsApp</span></a><button type="button" class="b wh rs" data-a="resv">Reservar 30 min</button></div></div></div>
<header id="cab"></header>
<main class="w"></main>
<footer id="pie"><div class="w"><span>Demo de 404 Growth para {n}. No es la web oficial de {n}, no guarda datos y nada de lo que pidas se envía.</span><button type="button" class="lk" data-a="reset">Empezar de nuevo</button></div></footer>
<div id="guia"></div><div id="to" role="status" aria-live="polite"></div>
<dialog id="dlg" aria-label="Detalle"></dialog>
<dialog id="resv" aria-label="Reservar una llamada"><button type="button" class="cx" data-a="cierra" aria-label="Cerrar">{I('x',22)}</button><section id="agenda" class="ag" data-slug="{slug}" data-biz="{n}" data-sec="otro" aria-label="La agenda"><div class="ag-w"><h2 style="font-size:clamp(28px,4vw,40px);margin:6px 50px 20px 0">Elige día y hora.</h2><div class="ag-app"></div></div></section></dialog>
<script>window.EMP={json.dumps(dict(n=n,slug=slug,img=img),ensure_ascii=False)};window.ICONOS={json.dumps(icons)};</script>
'''
    cnt=''
    if web:
        cnt=open('/home/claude/404growth/prospeccion/l33/tpl/counter.html',encoding='utf-8').read()
        cnt=re.sub(r'var slug="[^"]*"',f'var slug="{slug}-demo"',cnt); cnt=re.sub(r'PARTS=\[\[.*?\]\];','PARTS=[];',cnt)
    head=f'''<title>{n} · demo de la plataforma</title>
{'' if web else SM}<meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#FDF0DC">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap">
{css}'''
    tail=js(f'{sec}.js')+js('motor.js')+agenda+cnt
    return f'<!doctype html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n{head}\n</head><body>\n{body}{tail}\n</body></html>\n'
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--')]
    os.makedirs(os.path.dirname(os.path.abspath(a[3])),exist_ok=True)
    s=page(a[0],a[1],a[2],'--web' in sys.argv); open(a[3],'w',encoding='utf-8').write(s); print(a[3],len(s))
