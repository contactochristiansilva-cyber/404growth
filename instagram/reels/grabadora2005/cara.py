"""Tapa la cara con un efecto. Lo usa limpio.py con cara='<estilo>' y pista='<json>' (puntos de MediaPipe Face Mesh por fotograma del clip, ver sigue_cara.py).
Estilos: numeros | barras | cristal | voz | deshace | luces | garabato; discretos y sin ningún rasgo: sombra | lisa | desenfoque | pixelfino | cinta | grano. Trabaja sobre la franja 1080x810, antes de bajar la luz y de poner la palabra."""
import json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
f32=np.float32
OVAL=[10,338,297,332,284,251,389,356,454,323,361,288,397,365,379,378,400,377,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109]
class Cara:
  def __init__(s,estilo,pista,i0,n,rec,env,W=1080,H=810):
    R=json.load(open(pista));ult=next(r for r in R if r);P=[]
    for r in R: ult=r or ult;P.append(np.array(ult,f32)[OVAL])
    P=np.stack(P);P=(P-f32(rec[:2]))*f32([W/rec[2],H/rec[3]])
    k=f32([1,2,3,2,1]);k/=k.sum();P=sum(w*np.roll(np.pad(P,((2,2),(0,0),(0,0)),'edge'),j-2,0)[2:-2] for j,w in enumerate(k))     # sin temblor
    P=np.concatenate([P,np.repeat(P[-1:],max(0,i0+n-len(P)),0)]);s.P=P[i0:i0+n]
    s.c=s.P.mean(1);s.w=np.median(np.ptp(s.P[...,0],1));s.h=np.median(np.ptp(s.P[...,1],1));s.e=env;s.W,s.H=W,H;s.st=getattr(s,estilo);s.rng=np.random.default_rng(4);s.G=np.random.default_rng(7).random((400,8)).astype(f32)
    s.yy,s.xx=np.mgrid[0:H,0:W].astype(f32)
  def hull(s,i,k=1.12,arr=.06):                                    # óvalo de la cara, algo mayor y con más frente
    c=s.c[i];p=(s.P[i]-c)*k+c;p[:,1]-=arr*s.h*(p[:,1]<c[1]);m=np.zeros((s.H,s.W),np.uint8);cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4);return m.astype(f32)/255
  def celdas(s,o,i,cx,cy,m,lim=.45):                               # rejilla pegada a la cabeza: (x, y, color medio) de cada celda dentro de la cara
    c=s.c[i];nx,ny=int(s.w/cx/1.4)+2,int(s.h/cy/1.4)+3;x0,y0=c[0]-(nx+.5)*cx,c[1]-(ny+.5)*cy;M=f32([[1,0,-x0],[0,1,-y0]]);sz=((2*nx+1)*cx,(2*ny+1)*cy)
    q=cv2.resize(cv2.warpAffine(o,M,sz,borderMode=cv2.BORDER_REPLICATE),(2*nx+1,2*ny+1),interpolation=cv2.INTER_AREA);mm=cv2.resize(cv2.warpAffine(m,M,sz),(2*nx+1,2*ny+1),interpolation=cv2.INTER_AREA)
    return q,mm>lim,M,sz
  def vuelve(s,o,t,a,M):                                           # devuelve el parche a su sitio (subpíxel)
    I=cv2.invertAffineTransform(M);t=cv2.warpAffine(t,I,(s.W,s.H));a=cv2.warpAffine(a,I,(s.W,s.H))[...,None];return o*(1-a)+t*a if t.ndim==3 else o
  def contr(s,q,ok,lo=.10,hi=1.12):                                # estira el contraste de la cara dentro de las celdas
    l=q@f32([.3,.59,.11]);a,b=np.percentile(l[ok],[4,97]);return np.clip((l-a)/(b-a+1e-3),0,1)*(hi-lo)+lo
  def numeros(s,o,i):
    cx,cy=15,20;q,ok,M,sz=s.celdas(o,i,cx,cy,s.hull(i,1.16,.10));L=s.contr(q,ok,.16,1.);t=np.zeros((sz[1],sz[0],3),f32);a=np.zeros((sz[1],sz[0]),f32)
    if not hasattr(s,'gl'):
      F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',23);s.gl={}
      for ch in '04': im=Image.new('L',(cx,cy));ImageDraw.Draw(im).text((cx/2,cy/2),ch,255,F,anchor='mm');s.gl[ch]=np.asarray(im).astype(f32)/255
    for r,k in zip(*np.nonzero(ok)):
      ch='404'[(k+r+(i//4 if s.G[(r*31+k)%400,0]>.8 else 0))%3];Y=slice(r*cy,r*cy+cy);X=slice(k*cx,k*cx+cx);col=q[r,k]/(q[r,k].max()+1)*250*L[r,k]**.85;t[Y,X]=6+s.gl[ch][...,None]*col;a[Y,X]=1
    return s.vuelve(o,t,a,M)
  def barras(s,o,i):
    c=s.c[i];w,h=int(s.w*1.26),int(s.h*1.32);x0,y0=c[0]-w/2,c[1]-h*.535;M=f32([[1,0,-x0],[0,1,-y0]]);z=cv2.warpAffine(o,M,(w,h),borderMode=cv2.BORDER_REPLICATE)
    col=cv2.GaussianBlur(z[int(h*.25):int(h*.8)].mean(0,keepdims=True),(0,0),7)[0];t=np.zeros((h,w,3),f32);a=np.zeros((h,w),f32);r=np.random.default_rng(12);x=0;k=0
    while x<w:
      b=int(r.choice([3,3,5,6,9,12]));u=(x+b/2)/w*2-1;alto=h*(.5*np.sqrt(max(0,1-(u*.80)**2))+.0);alto*=1+.16*s.e[i]*np.sin(k*2.1+i*.9);cy=h/2;y1,y2=int(max(0,cy-alto)),int(min(h,cy+alto))
      t[y1:y2,x:x+b]=(col[min(w-1,x+b//2)]*1.5+18) if k%2 else f32([9,11,9]);a[y1:y2,x:x+b]=1;x+=b;k+=1
    return s.vuelve(o,np.minimum(t,235),a,M)
  def cristal(s,o,i):
    m=cv2.GaussianBlur(s.hull(i,1.26,.12),(0,0),2.2)[...,None];rb=27.;c=s.c[i];u=(s.xx-c[0])/rb;k=np.floor(u);v=u-k-.5;z=cv2.GaussianBlur(o,(0,0),sigmaX=3.5,sigmaY=12)
    g=cv2.remap(z,(c[0]+(k+.5)*rb-v*rb*4.2).astype(f32),s.yy+26*v*np.sin(k*1.7),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    luz=(1.06+.34*np.exp(-((v+.30)/.07)**2)-.42*np.exp(-((v-.47)/.10)**2))[...,None];return o*(1-m)+np.clip(g*luz+7*np.exp(-((v+.30)/.06)**2)[...,None],0,250)*m
  def voz(s,o,i):                                                  # callado, pocos bloques grandes; al hablar se parte en muchos pequeños
    m=s.hull(i,1.14,.10);B=72;q,ok,M,sz=s.celdas(o,i,B,B,m,.12);z=cv2.warpAffine(o,M,sz,borderMode=cv2.BORDER_REPLICATE);mz=cv2.warpAffine(m,M,sz);t=np.zeros_like(z);a=np.zeros_like(mz);E=s.e[i]
    def pinta(y,x,b,niv):
      g=s.G[(y//18*37+x//18*11+niv*101)%400,(i//3)%8]
      if b>18 and (g<E*1.05-.12*niv or (b==72 and mz[y:y+b,x:x+b].mean()<.7)):
        for dy in(0,b//2):
          for dx in(0,b//2):pinta(y+dy,x+dx,b//2,niv+1)
        return
      if mz[y:y+b,x:x+b].mean()<.4:return
      cc=z[y:y+b,x:x+b].mean((0,1));cc=np.clip((cc-70)*1.35+70+(s.G[(y*7+x*3+b)%400,1]-.5)*26,4,240);t[y:y+b,x:x+b]=cc;t[y:y+1,x:x+b]=cc*1.22;t[y:y+b,x:x+1]=cc*1.14;t[y+b-2:y+b,x:x+b]=cc*.62;t[y:y+b,x+b-2:x+b]=cc*.70;a[y:y+b,x:x+b]=1
    for y in range(0,sz[1],B):
      for x in range(0,sz[0],B):pinta(y,x,B,0)
    return s.vuelve(o,t,a,M)
  def deshace(s,o,i):                                              # mosaico que se va soltando por un lado
    b=27;q,ok,M,sz=s.celdas(o,i,b,b,s.hull(i,1.16,.10),.38);t=np.zeros((sz[1],sz[0],3),f32);a=np.zeros((sz[1],sz[0]),f32);mx=q.shape[1]/2;L=[]
    q=np.clip((q-70)*1.25+72,4,240)
    for r,k in zip(*np.nonzero(ok)):
      t[r*b:r*b+b,k*b:k*b+b]=q[r,k];a[r*b:r*b+b,k*b:k*b+b]=1
      if k>mx-.5:
        for j in range(5):
          g=s.G[(r*53+k*17+j*91)%400];ph=(i/25*(.32+.25*g[0])+g[1])%1;L.append((ph,r,k,g))
    o=s.vuelve(o,t,a,M);x0,y0=-M[0,2],-M[1,2]
    for ph,r,k,g in sorted(L,key=lambda v:-v[0]):
      d=ph**1.35;X=x0+k*b+d*(110+210*g[2]);Y=y0+r*b-d*(30+190*g[3])+18*np.sin(ph*5+g[4]*6);bb=b*(1-.72*ph);al=min(1,(1-ph)*1.5);xa,ya=int(round(X)),int(round(Y));z=int(round(bb*(.45+.4*g[5])))
      if z<3 or xa<0 or ya<0 or xa+z>=s.W or ya+z>=s.H:continue
      o[ya:ya+z,xa:xa+z]=o[ya:ya+z,xa:xa+z]*(1-al)+q[r,k]*al
    return o
  def luces(s,o,i):
    b=14;q,ok,M,sz=s.celdas(o,i,b,b,s.hull(i,1.16,.10));L=s.contr(q,ok,0,1.)**1.15;t=np.full((sz[1]*4,sz[0]*4),0,np.uint8);a=np.zeros((sz[1],sz[0]),f32);base=np.zeros((sz[1],sz[0],3),f32)
    for r,k in zip(*np.nonzero(ok)):
      cv2.circle(t,(k*b*4+b*2,r*b*4+b*2),int(4*(1.1+5.4*L[r,k])),int(70+185*L[r,k]),-1);a[r*b:r*b+b,k*b:k*b+b]=1
    t=cv2.resize(t,sz,interpolation=cv2.INTER_AREA).astype(f32)/255;hal=cv2.GaussianBlur(t,(0,0),5)*.45;base[:]=f32([5,9,7]);base+=(t[...,None]*f32([205,240,150])+hal[...,None]*f32([90,190,120]));return s.vuelve(o,np.clip(base,0,250),a,M)
  def garabato(s,o,i):                                             # tachón a boli que tiembla (cambia cada 3 fotogramas)
    m=s.hull(i,1.10,.08)[...,None];z=cv2.resize(cv2.resize(o,(54,40),interpolation=cv2.INTER_AREA),(s.W,s.H),interpolation=cv2.INTER_LINEAR);ms=cv2.GaussianBlur(m,(0,0),6)[...,None];o=o*(1-ms)+z*.62*ms
    r=np.random.default_rng(100+(i//3)%5);c=s.c[i]+f32([0,-.03*s.h]);im=np.zeros((s.H,s.W),np.uint8);sh=4
    for tr in range(3):
      n=300;t=np.linspace(0,1,n);v=np.array([17,13,15][tr]);an=[.35,-.5,1.45][tr]+r.normal(0,.05);y=(t*2-1);x=np.sign(np.sin(t*np.pi*v*2))*np.abs(np.sin(t*np.pi*v*2))**.8*np.sqrt(np.clip(1.04-y**2,0,1));x=x+np.interp(t,np.linspace(0,1,40),r.normal(0,.07,40));y=y+np.interp(t,np.linspace(0,1,40),r.normal(0,.04,40))
      X=x*np.cos(an)-y*np.sin(an);Y=x*np.sin(an)+y*np.cos(an);p=np.stack([c[0]+X*s.w*.62,c[1]+Y*s.h*.60],-1);cv2.polylines(im,[np.round(p*2**sh).astype(np.int32)],False,255,5 if tr<2 else 4,cv2.LINE_AA,sh)
    a=(im.astype(f32)/255)[...,None];return o*(1-a)+f32([232,232,224])*a
  # --- discretos: todos salen de un campo de color muy borroso (campo), así que debajo no queda ningún rasgo que recuperar ---
  def ruido(s,i,am=2.2):                                           # el mismo grano blando del vídeo, para que la zona no se vea "limpia"
    if not hasattr(s,'_ru'): r=np.random.default_rng(9);s._ru=[cv2.resize(cv2.GaussianBlur(r.standard_normal((360,480)).astype(f32),(0,0),sigmaX=1.6,sigmaY=.5)*2,(s.W,s.H),interpolation=cv2.INTER_LINEAR) for _ in range(8)]
    return s._ru[(i*5+1)%8][...,None]*am
  def campo(s,o,i,sx,sy=None,k=.98):                               # color medio de la piel, sin que se cuele el pelo ni la pared
    q=4;m=cv2.resize(s.hull(i,k,.0),(s.W//q,s.H//q),interpolation=cv2.INTER_AREA)+1e-4;z=cv2.resize(o,(s.W//q,s.H//q),interpolation=cv2.INTER_AREA);kw=dict(sigmaX=sx*s.w/q,sigmaY=(sy or sx)*s.w/q)
    d=cv2.GaussianBlur(m,(0,0),**kw)+1e-6;z=cv2.GaussianBlur(z*m[...,None],(0,0),**kw)/d[...,None];return cv2.resize(z,(s.W,s.H),interpolation=cv2.INTER_LINEAR)
  def suave(s,i,k=1.13,arr=.07,sg=9): return cv2.GaussianBlur(s.hull(i,k,arr),(0,0),sg)[...,None]
  def sombra(s,o,i): m=s.suave(i,1.08,.09,8);return o*(1-m)+(s.campo(o,i,.30)*f32([.20,.215,.21])+4+s.ruido(i,1.6))*m
  def lisa(s,o,i): m=s.suave(i,1.08,.04,8);return o*(1-m)+(s.campo(o,i,.24)+s.ruido(i))*m
  def desenfoque(s,o,i): m=s.suave(i,1.20,.10,15);z=cv2.resize(cv2.GaussianBlur(cv2.resize(o,(s.W//4,s.H//4),interpolation=cv2.INTER_AREA),(0,0),.17*s.w/4),(s.W,s.H),interpolation=cv2.INTER_LINEAR);return o*(1-m)+(z+s.ruido(i,1.6))*m
  def pixelfino(s,o,i):                                            # píxel pequeño con el color ya borroso: se ve la trama, no la cara
    b=10;m=s.hull(i,1.08,.05);q,ok,M,sz=s.celdas(s.campo(o,i,.20),i,b,b,m,0);mm=cv2.resize(cv2.warpAffine(cv2.GaussianBlur(m,(0,0),7),M,sz),(q.shape[1],q.shape[0]),interpolation=cv2.INTER_AREA)
    r,k=np.mgrid[0:q.shape[0],0:q.shape[1]];g=s.G[(r*37+k*91+(i//5)*(((r*13+k*29)%7)==0))%400,3]-.5;q=q*(1+.11*g[...,None]);N=lambda a:cv2.resize(a.astype(f32),sz,interpolation=cv2.INTER_NEAREST)
    return s.vuelve(o,N(q),N(np.clip(mm*1.25-.1,0,1)),M)+s.ruido(i,1.)*m[...,None]
  def cinta(s,o,i):                                                # la cara arrastrada en horizontal, como una cinta mal leída
    m=s.suave(i,1.09,.06,8)[...,0];z=s.campo(o,i,.55,.085);r=np.random.default_rng(i//2);d=np.repeat(r.normal(0,1,s.H//5+1),5)[:s.H].astype(f32);l=np.repeat(s.G[:,i%8],5)[:s.H] if s.H<=2000 else 0
    d=d*5*(np.abs(d)>1.1);x=s.xx+d[:,None];m=cv2.remap(m,x,s.yy,cv2.INTER_LINEAR)[...,None];z=z*(1+.10*(l-.5))[:,None,None].astype(f32);return o*(1-m)+(z+s.ruido(i))*m
  def grano(s,o,i):                                                # la cara se pierde en el grano
    m=s.suave(i,1.09,.06,9);r=np.random.default_rng(i);g=cv2.resize(cv2.GaussianBlur(r.standard_normal((s.H//3,s.W//3)).astype(f32),(0,0),.7),(s.W,s.H),interpolation=cv2.INTER_LINEAR)[...,None]
    z=s.campo(o,i,.24);return o*(1-m)+np.clip(z*.94+g*z*.24,0,250)*m
