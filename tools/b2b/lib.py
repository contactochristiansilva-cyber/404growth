import json,re
F="-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', Inter, system-ui, sans-serif"
T={
'obra':dict(ink='#22262B',mut='#59616A',line='#DDE0E4',bg='#F3F4F6',card='#FFFFFF',ac='#F0A02B',aci='#22262B',dk='#22262B',dk2='#30353C',dkm='#C6CBD1',soft='#FDF0DC',r=8,tile='#EEEFF1',lk='#8A5200'),
'ind':dict(ink='#0B1F3A',mut='#4E5F78',line='#D3DBE6',bg='#F2F5F9',card='#FFFFFF',ac='#FFCC00',aci='#0B1F3A',dk='#07264D',dk2='#12386B',dkm='#BCCBE0',soft='#FFF6D1',r=3,tile='#EDEEF0',lk='#0B4DA2'),
'host':dict(ink='#1B2A21',mut='#55625A',line='#DEDBCF',bg='#F6F4EC',card='#FFFFFF',ac='#06752F',aci='#FFFFFF',dk='#0E3A21',dk2='#1A4E30',dkm='#BFD3C6',soft='#E3F1E6',r=14,tile='#F0EFEB',lk='#06752F'),
'tien':dict(ink='#1C1A17',mut='#625B4E',line='#E9E1CC',bg='#FFFAEA',card='#FFFFFF',ac='#FFDE00',aci='#1C1A17',dk='#1C1A17',dk2='#33302A',dkm='#D6CFBF',soft='#FFF3A8',r=20,tile='#EFEEE9',lk='#B3131F'),
}
A={}
try: A=json.load(open('/home/claude/b2b/assets.json'))
except Exception: pass
def src(n): return A.get(n,'IMG/'+n)
IC={
'search':'<circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5"/>',
'truck':'<path d="M2 6h12v11H2zM14 10h4.5L22 13.5V17h-8z"/><circle cx="7" cy="18.5" r="2"/><circle cx="17.5" cy="18.5" r="2"/>',
'store':'<path d="M3 9.5L5 4h14l2 5.5M4 10v10h16V10M9 20v-6h6v6"/>',
'doc':'<path d="M6 2.5h8.5L19 7v14.5H6zM14 3v5h5M9 13h7M9 17h7"/>',
'repeat':'<path d="M4 11a8 8 0 0114-4.5L20 9M20 4v5h-5M20 13a8 8 0 01-14 4.5L4 15M4 20v-5h5"/>',
'check':'<path d="M4.5 12.5l5 5L19.5 7"/>',
'phone':'<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
'box':'<path d="M3.5 7.5L12 3l8.5 4.5v9L12 21l-8.5-4.5zM3.5 7.5L12 12l8.5-4.5M12 12v9"/>',
'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c.8-4.5 4-6.5 8-6.5s7.2 2 8 6.5"/>',
'chart':'<path d="M4 20V10M10 20V4M16 20v-7M21 20H3"/>',
'down':'<path d="M12 4v12M6.5 11L12 16.5 17.5 11M4 20.5h16"/>',
'plus':'<path d="M12 5v14M5 12h14"/>','minus':'<path d="M5 12h14"/>',
'arrow':'<path d="M4 12h16M14 6l6 6-6 6"/>',
'chat':'<path d="M20.5 11.8a8.5 8.5 0 01-12.6 7.4L3.5 20.5l1.3-4.2A8.5 8.5 0 1120.5 11.8z"/><path d="M8.6 9.2c.3 3.2 2.6 5.6 5.9 6.1l1.2-1.6-2-1.1-1 .9c-1-.5-1.8-1.3-2.2-2.3l.9-1-.9-2z"/>',
'cal':'<path d="M4 5.5h16V21H4zM4 10h16M8 3v4M16 3v4"/>',
'plug':'<path d="M8 3v5M16 3v5M5.5 8h13v3.5a6.5 6.5 0 01-13 0zM12 18v3.5"/>',
'crate':'<path d="M3 8h18v12H3zM3 13h18M8 8v12M16 8v12M7 4h10"/>',
'calc':'<path d="M5 2.5h14v19H5zM8.5 6.5h7v3h-7zM8.5 13.5h.01M12 13.5h.01M15.5 13.5h.01M8.5 17.5h.01M12 17.5h.01M15.5 17.5h.01"/>',
'print':'<path d="M7 8V3h10v5M7 17H3.5V8h17v9H17M7 14h10v7H7z"/>',
'scan':'<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M7 9v6M10.5 9v6M14 9v6M17 9v6"/>',
}
def ic(n,s=20,c='currentColor',w=1.7):
    return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" style="flex: none">{IC[n]}</svg>'
def btn(t,label,go=None,kind='p',st='',icon=None,al=''):
    c={'p':f"background: {t['ac']}; color: {t['aci']}; border: 1px solid {t['ac']}",'d':f"background: {t['dk']}; color: #fff; border: 1px solid {t['dk']}",
       's':f"background: transparent; color: {t['ink']}; border: 1px solid #A9AFB6",'w':"background: transparent; color: #fff; border: 1px solid rgba(255,255,255,.45)"}[kind]
    on=f' onClick="{{{{{go}}}}}"' if go else ''
    a=f' aria-label="{al}"' if al else ''
    i=ic(icon,18) if icon else ''
    return f'<button type="button"{on}{a} style="display: inline-flex; align-items: center; justify-content: center; gap: 8px; min-height: 44px; padding: 0 18px; font: inherit; font-weight: 600; font-size: 15px; border-radius: {t["r"]}px; cursor: pointer; white-space: nowrap; {c}; {st}">{i}{label}</button>'
def tag(txt,bg,fg,st=''):
    return f'<span style="display: inline-flex; align-items: center; gap: 6px; background: {bg}; color: {fg}; font-size: 13px; font-weight: 600; padding: 4px 10px; border-radius: 99px; white-space: nowrap; {st}">{txt}</span>'
OK=('#DDF1E2','#135B2C'); WA=('#FCEBCB','#6E4300'); NO=('#F9DEDC','#8C1D18')
def pic(k,i,size='100%',t=None,r=None,alt='',ar='4 / 3'):
    t=t or T[k]; r=t['r'] if r is None else r
    w=f'width: {size}px; height: {size}px' if isinstance(size,int) else f'width: 100%; aspect-ratio: {ar}'
    return f'<img src="{src(f"{k}{i}.jpg")}" alt="{alt}" style="{w}; object-fit: contain; background: {t["tile"]}; border-radius: {r}px; display: block; flex: none">'
def table(t,cols,rows,cls='t',fs=15,pad='13px 14px',head=True,foot=None):
    """cols: [(titulo, %, align)]"""
    al=lambda i: f'text-align: {cols[i][2]};' if len(cols[i])>2 else ''
    h='<table class="%s" style="width: 100%%; border-collapse: separate; border-spacing: 0; font-size: %dpx; font-variant-numeric: tabular-nums; overflow: clip">'%(cls,fs)
    if head: h+='<thead><tr>'+''.join(f'<th scope="col" style="width: {c[1]}%; {al(i)} padding: 10px 14px; font-size: 13px; font-weight: 600; color: {t["mut"]}; border-bottom: 1px solid {t["line"]}; text-align: {c[2] if len(c)>2 else "left"}">{c[0]}</th>' for i,c in enumerate(cols))+'</tr></thead>'
    h+='<tbody>'
    for r in rows:
        h+='<tr>'+''.join((f'<th scope="row" style="font-weight: 600; text-align: left; padding: {pad}; border-bottom: 1px solid {t["line"]}">{c}</th>' if i==0 else f'<td style="{al(i)} padding: {pad}; border-bottom: 1px solid {t["line"]}">{c}</td>') for i,c in enumerate(r))+'</tr>'
    h+='</tbody>'
    if foot: h+='<tfoot><tr>'+''.join(f'<td style="{al(i)} padding: {pad}; font-weight: 700">{c}</td>' for i,c in enumerate(foot))+'</tr></tfoot>'
    return h+'</table>'
def eur(x,d=2):
    s=f'{x:,.{d}f}'.replace(',','_').replace('.',',').replace('_','.'); return s+' €'
def sc(name,html): return f'<sc-if value="{{{{{name}}}}}" hint-placeholder-val="{{{{ true }}}}">{html}</sc-if>'
HEAD='''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap">
<style>
body{margin:0}
a{color:%s}a:hover{color:%s}
button:focus-visible,a:focus-visible,input:focus-visible{outline:3px solid %s;outline-offset:2px}
.t tbody tr:last-child th,.t tbody tr:last-child td{border-bottom:0!important}
%s</style>
</helmet>
'''
def dc(title,t,body,logic,w,h,css='',props=None):
    pr=dict(props or {}); pr['$preview']={'width':w,'height':h}
    return (HEAD%(title,t['lk'],t['ink'],'#3B82F6',css)+body+'\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\''+json.dumps(pr,ensure_ascii=False)+'\'>\n'+logic+'\n</script>\n</body>\n</html>\n')
def nav_logic(screens,first,extra_state='',extra_vals='',pre='',on='#000',off='#666',lon='#000'):
    v=[]
    for s in screens:
        c=s[0].upper()+s[1:]
        v.append(f"s{c}: s==='{s}', go{c}: ()=>this.setState({{s:'{s}'}}), c{c}: s==='{s}'?'{on}':'{off}', b{c}: s==='{s}'?'{lon}':'transparent'")
    return "class Component extends DCLogic {\nstate = { s: '%s'%s };\nrenderVals() {\nconst s=this.state.s;\n%s\nreturn {\n%s%s\n};\n}\n}"%(first,(', '+extra_state) if extra_state else '',pre,',\n'.join(v),(',\n'+extra_vals) if extra_vals else '')
def nav_def(screens,cur,on,off,lon,extra=None):
    d={}
    for s in screens:
        c=s[0].upper()+s[1:]; a=s==cur
        d['s'+c]=a; d['c'+c]=on if a else off; d['b'+c]=lon if a else 'transparent'
    d.update(extra or {}); return d
def twin(dcsrc,vals):
    """HTML plano con un estado concreto, para mirar y capturar"""
    m=re.search(r'<helmet>(.*?)</helmet>(.*?)</x-dc>',dcsrc,re.S); head,b=m.groups()
    pat=re.compile(r'<sc-if value="\{\{\s*(\w+)\s*\}\}"[^>]*>((?:(?!<sc-if).)*?)</sc-if>',re.S)
    while True:
        n=pat.sub(lambda x: x.group(2) if vals.get(x.group(1)) else '',b)
        if n==b: break
        b=n
    b=re.sub(r' on[A-Z]\w+="\{\{[^}]*\}\}"','',b)
    b=re.sub(r'\{\{\s*(\w+)\s*\}\}',lambda x: str(vals.get(x.group(1),'??'+x.group(1))),b)
    b=re.sub(r'<textarea([^>]*?) value="([^"]*)"([^>]*)></textarea>',r'<textarea\1\3>\2</textarea>',b)
    b=b.replace('/_blob/','ASSET/')
    return '<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+re.sub(r'<link[^>]*>','',head)+'</head><body>'+b+'</body></html>'
