"""Corta las rejillas 4x3 en fotos cuadradas, buscando el hueco de verdad entre productos."""
from PIL import Image
import numpy as np, glob, sys
o='/home/claude/b2b/demo/img/'
G=dict(elec='6fe7d9a0',mat='88e87388',auto='5b1f4924',ali='7b732b92',mar='c719dcaf',lim='e2a9fb9f',men='b8719c97',mob='722c5553',ele='6f86fb07',dro='8d522c55',fer='9abd78d5',souv='47c8403f',ext='c4f46d8f')
for k,u in G.items():
    im=Image.open(glob.glob(u+'*')[0]).convert('RGB'); a=np.asarray(im).astype(int); H,W=a.shape[:2]; w,h=W//4,H//3
    bg=np.median(a.reshape(-1,3),0); d=np.abs(a-bg).max(2)>16
    def cut(prof,c,r=46):   # el corte más vacío cerca de c
        best=min(range(c-r,c+r),key=lambda y:(prof[max(0,y-2):y+3].sum(),abs(y-c))); return best
    for n in range(12):
        x,y=n%4,n//4
        xs=slice(x*w+8,(x+1)*w-8); ys=slice(y*h+20,(y+1)*h-20)
        t=0 if y==0 else cut(d[:,xs].sum(1),y*h); b=H if y==2 else cut(d[:,xs].sum(1),(y+1)*h)
        l=0 if x==0 else cut(d[ys,:].sum(0),x*w); r=W if x==3 else cut(d[ys,:].sum(0),(x+1)*w)
        c=im.crop((l,t,r,b)); m=d[t:b,l:r]; yy=np.where(m.sum(1)>2)[0]; xx=np.where(m.sum(0)>2)[0]
        x0,x1,y0,y1=xx[0],xx[-1],yy[0],yy[-1]; s=int(max(x1-x0,y1-y0)*1.16)+8
        q=Image.new('RGB',(s,s),tuple(int(v) for v in bg)); 
        # se copia con un margen para no perder la sombra
        g=12; bx=(max(0,x0-g),max(0,y0-g),min(c.size[0],x1+g),min(c.size[1],y1+g)); p=c.crop(bx)
        cx,cy=(x0+x1)/2,(y0+y1)/2; ox,oy=int(s/2-(cx-bx[0])),int(s/2-(cy-bx[1]))
        # borde suave: mezcla del fondo real con el liso
        M=np.ones((p.size[1],p.size[0])); f=10
        for i in range(f): 
            v=(i+1)/(f+1); M[i,:]=np.minimum(M[i,:],v);M[-1-i,:]=np.minimum(M[-1-i,:],v);M[:,i]=np.minimum(M[:,i],v);M[:,-1-i]=np.minimum(M[:,-1-i],v)
        q.paste(p,(ox,oy),Image.fromarray((M*255).astype('uint8')))
        q.resize((520,520),Image.LANCZOS).save(f'{o}{k}{n+1}.jpg',quality=80)
W_=Image.new('RGB',(12*120,13*120))
for r,k in enumerate(G):
    for n in range(12): W_.paste(Image.open(f'{o}{k}{n+1}.jpg').resize((120,120)),(n*120,r*120))
W_.save('/tmp/g.jpg')
