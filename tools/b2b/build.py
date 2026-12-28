import sys,json,os; sys.path.insert(0,'gen')
import prop,movil,panel,importlib,re
from PIL import Image
R='/home/claude/b2b/root/project/'
hs={k:Image.open(f'out/pr-{k}.jpg').size[1] for k in prop.X}; json.dump(hs,open('heights.json','w')); prop.HH=hs
P=dict(obra=('obra','Obra e instalaciones','Termalde'),ind=('industria','Industria','M. Lago'),host=('hosteleria','Hostelería','Vidico'),tien=('tiendas','Producto para tiendas','Almacenes Moyano'))
idx=dict(v=3,createdOnFiles={'v':1,'at':'2026-12-27T17:30:00Z'},title='Plataformas B2B · 4 sectores',launch={'view':'canvas','page':'obra'},pages=[{'id':v[0],'name':v[1]} for v in P.values()],boards={},order=[],notes={},designSystems=[])
files=[]
for k,(pg,nm,em) in P.items():
    M=importlib.import_module('plat_'+k); pre=prop.X[k]['pre']
    b,l=prop.build(k); main='Main.dc.html' if k=='obra' else f'{pre}-Propuesta.dc.html'
    W={main:prop.dc('Propuesta para '+em,prop.T[k],b,l,1440,hs[k],prop.CSS),f'{pre}-Plataforma.dc.html':M.DC,f'{pre}-Panel.dc.html':panel.DCS[k],f'{pre}-Movil.dc.html':movil.DCS[k]}
    pos={main:(0,0,1440,hs[k],'La propuesta',True,'fill'),f'{pre}-Plataforma.dc.html':(1540,0,M.W,M.H,'La plataforma, lo que ve el cliente',True,'fill'),f'{pre}-Panel.dc.html':(1540,M.H+140,1280,panel.H,'Por dentro, lo que veis vosotros',True,'fill'),f'{pre}-Movil.dc.html':(2920,0,390,844,'En el móvil',True,None)}
    for n,h in W.items():
        open(R+n,'w').write(h); files.append(n); x,y,w,hh,ti,ia,ex=pos[n]
        e=dict(x=x,y=y,w=w,h=hh,title=f'{em} · {ti}',page=pg)
        if ia: e['is_interactive']=True
        if ex: e['expand']=ex
        idx['boards'][n]=e; idx['order'].append(n)
    idx['notes'][f't-{pg}']=dict(x=0,y=-260,text=f'{nm}, con {em} de ejemplo',kind='title1',maxW=3310,page=pg)
json.dump(idx,open(R+'canvas.json','w'),ensure_ascii=False,indent=1)
for f in files:
    s=open(R+f).read(); assert 'IMG/' not in s,f; print(f,len(s)//1024,'KB')
