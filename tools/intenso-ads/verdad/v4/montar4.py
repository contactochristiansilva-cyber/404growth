"""«Nunca digo la verdad» · montaje del anuncio de las 5 equivalencias (29/12/2026)."""
import cv2,numpy as np,json,subprocess,sys,os,math,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FPS,W,H=30,1080,1920; VA=os.environ.get('VA','A'); GR=60/143.55; OFF={'A':.204,'B':.232}[VA]
# cada plano: (clip, [ (ini,fin en la toma de voz, [(rótulo,ini)…]) ], antes, cola)
PL={'A':[
('gA',[(.05,.68,[('¿Y TÚ?',.05)]),(1.15,2.52,[('¿VAS A',1.15),('DECIR',1.62),('LA VERDAD?',1.93)])],.30,.55),
('M1',[(2.92,4.68,[('SIEMPRE',2.92),('ME',3.50),('PREGUNTAN',3.72)])],.14,.12),
('N1',[(4.88,6.12,[('QUÉ',4.88),('PERFUME',5.08),('LLEVO',5.56)])],.24,.40),
('M2',[(6.50,7.46,[('Y',6.50),('NUNCA',6.72)]),(7.52,8.60,[('DIGO',7.52),('LA VERDAD',7.90)])],.16,.40),
('LY',[(9.08,10.20,[('CREEN',9.08),('QUE ES',9.42),('UNO',9.86)])],.14,.05),
('N3',[(10.20,12.36,[('DE MÁS DE',10.20),('200 €',11.10)])],.02,.40),
('A1',[(12.78,13.66,[('¿USAS',12.78),('HARMONY?',13.08)])],.12,.18),('B1',[(13.98,14.80,[('PRUEBA',13.98),('ESTE',14.36)])],.12,.45),
('A2',[(15.06,17.52,[('¿FLAMENCO',15.06),('DE RAMÓN MONEGAL',15.72),('EN EXTRACTO?',16.72)])],.12,.10),('B2',[(17.80,18.36,[('ESTE',17.80)])],.14,.60),
('A3',[(18.62,20.98,[('¿BABYCAT',18.62),('DE YVES SAINT LAURENT',19.28),('EN EXTRACTO?',20.18)])],.12,.10),('B3',[(21.24,21.80,[('ESTE',21.24)])],.14,.60),
('A4',[(22.08,23.66,[('¿OUD CADENZA',22.08),('EN EXTRACTO?',22.80)])],.12,.14),('B4',[(23.94,24.50,[('ESTE',23.94)])],.14,.60),
('A5',[(24.78,25.92,[('¿ABSOLU',24.78),('AVENTUS?',25.26)])],.12,.14),('B5',[(26.10,26.66,[('ESTE',26.10)])],.14,.60),
('G3',[(26.90,28.74,[('SON LAS',26.90),('EQUIVALENCIAS',27.36),('DE INTENSO',28.0)]),(28.86,30.42,[('DESDE',28.86),('11,95 €',29.24)])],.16,.25),
('W',[(30.66,33.0,[('ENTRA EN',30.66),('INTENSOFRAGANCIAS.COM',31.24)]),(33.16,34.06,[('TOCA',33.16),('LA LUPA',33.48)]),(34.16,35.88,[('Y ESCRIBE',34.16),('EL NOMBRE',34.74),('DEL TUYO',35.22)])],.10,.40),
('MA',[(36.12,37.30,[('EN TU',36.12),('PRIMER',36.46),('PEDIDO',36.80)]),(37.38,38.80,[('TE REGALAMOS',37.38),('UN PERFUME',38.06)])],.14,.25),
('N2',[(39.06,41.68,[('Y CUANDO',39.06),('TE PREGUNTEN',39.56),('QUÉ PERFUME',40.30),('LLEVAS…',40.96)])],.14,.10),
('eA',[(41.90,42.72,[])],.10,2.6)],
'B':[
('N1',[(.04,2.66,[('CUANDO',.04),('TE PREGUNTEN',.42),('QUÉ PERFUME',1.12),('LLEVAS…',1.86)])],.25,.10),
('M2',[(2.88,4.16,[('¿VAS A',2.88),('DECIR',3.30),('LA VERDAD?',3.58)])],.10,.40),
('N2',[(4.54,5.12,[('YO…',4.54)]),(5.32,6.26,[('NUNCA',5.32)])],.16,.35),
('M1',[(6.40,7.68,[('CREEN',6.40),('QUE ES',6.96),('UNO',7.40)])],.12,.04),
('N3',[(7.68,9.66,[('DE MÁS DE',7.68),('200 €',8.46)])],.02,.45),
('A1',[(10.0,10.62,[('¿HARMONY?',10.0)])],.16,.30),('B1',[(10.88,11.66,[('PRUEBA',10.88),('ESTE',11.18)])],.14,.55),
('A2',[(11.86,13.58,[('¿FLAMENCO',11.86),('DE RAMÓN MONEGAL?',12.50)])],.14,.16),('B2',[(13.80,14.36,[('ESTE',13.80)]),(14.52,15.38,[('EN EXTRACTO',14.52)])],.14,.45),
('A3',[(15.62,17.24,[('¿BABYCAT',15.62),('DE YVES SAINT LAURENT?',16.28)])],.14,.16),('B3',[(17.48,18.04,[('ESTE',17.48)]),(18.20,19.08,[('EN EXTRACTO',18.20)])],.14,.45),
('A4',[(19.36,20.22,[('¿OUD CADENZA?',19.36)])],.14,.24),('B4',[(20.44,21.02,[('ESTE',20.44)]),(21.16,22.04,[('EN EXTRACTO',21.16)])],.14,.45),
('A5',[(22.28,23.48,[('¿ABSOLU',22.28),('AVENTUS?',22.76)])],.14,.16),('B5',[(23.64,24.20,[('ESTE',23.64)])],.14,.65),
('G3',[(24.36,26.16,[('SON LAS',24.36),('EQUIVALENCIAS',24.88),('DE INTENSO',25.46)]),(26.22,27.82,[('DESDE',26.22),('11,95 €',26.60)])],.16,.25),
('W',[(27.82,30.34,[('ENTRA EN',27.82),('INTENSOFRAGANCIAS.COM',28.62)]),(30.54,31.36,[('TOCA',30.54),('LA LUPA',30.84)]),(31.40,33.18,[('Y ESCRIBE',31.50),('EL NOMBRE',32.12),('DEL TUYO',32.52)])],.10,.40),
('MA',[(33.40,34.50,[('EN TU',33.40),('PRIMER',33.74),('PEDIDO',34.02)]),(34.54,35.98,[('TE REGALAMOS',34.54),('UN PERFUME',35.22)])],.14,.30),
('eB',[(36.20,36.76,[('¿Y TÚ?',36.20)]),(37.08,38.36,[('¿VAS A',37.08),('DECIR',37.52),('LA VERDAD?',37.84)])],.30,2.9)]}[VA]
a,sr=sf.read({'A':'v3/clara2.mp3','B':'v3/beatriz2.mp3'}[VA]); a=a.mean(1) if a.ndim>1 else a
# «El nuestro» en lugar de «Este»: tomas nuevas de la misma voz, sin mover ningún corte
NV,NG={'A':('v3/nc1.mp3',.115/.126),'B':('v3/nb1.mp3',.092/.095)}[VA]; a2,sr2=sf.read(NV); a2=(a2.mean(1) if a2.ndim>1 else a2)*NG; assert sr2==sr
OF=len(a)/sr+.5; a=np.concatenate([a,np.zeros(int(.5*sr)),a2,np.zeros(sr)]); OF=(len(a)-len(a2)-sr)/sr
NU={'A':{'B1':(1.84,2.83,2.17),'B2':(6.52,7.34,6.52),'B3':(10.82,11.60,10.82),'B4':(14.18,14.95,14.18),'B5':(16.90,17.68,16.90)},
'B':{'B1':(1.23,2.14,1.50),'B2':(4.89,5.68,4.89),'B3':(8.10,8.86,8.10),'B4':(10.38,11.18,10.38),'B5':(12.94,13.70,12.94)}}[VA]
PAUSA=.20  # aire entre dos frases del mismo plano
CUT=[];SUB=[];MARK={};t0=0.;voz=[]; f=int(.02*sr)
for i,(n,ph,pre,post) in enumerate(PL):
    t=t0+pre; T0=t; nu=NU.get(n); e0=0
    for k,(x,y,ws) in enumerate(ph):
        if k: t+=max(.10,min(.36,x-ph[k-1][1]+.04))
        if nu:  # el corte se calcula como siempre; solo cambia lo que suena y lo que se lee
            if k==0:
                x1,y1,w1=nu; p=t0+.08; e0=p+y1-x1; voz.append((x1+OF,y1+OF,p)); MARK.setdefault(n,[]).append(p)
                if n=='B1': SUB.append(('PRUEBA',p,p+w1-x1))
                SUB.append(('EL NUESTRO',p+(w1-x1 if n=='B1' else 0),e0+.10))
            else: p=e0+.10; voz.append((x,y,p)); MARK[n].append(p); SUB.append((ws[0][0],p,p+y-x+.10))
            t+=y-x; continue
        voz.append((x,y,t)); MARK.setdefault(n,[]).append(t)
        for j,(w,s0) in enumerate(ws): e=ws[j+1][1] if j+1<len(ws) else y+.10; SUB.append((w,t+s0-x,t+e-x))
        t+=y-x
    e=t+(post if i==len(PL)-1 else post*.55)
    if i<len(PL)-1: e=OFF+math.ceil((e-OFF)/(GR/2)-.25)*GR/2
    CUT.append((n,t0,e)); t0=e
SUB=[(w,p,min(q,SUB[i+1][1]) if i+1<len(SUB) else q) for i,(w,p,q) in enumerate(SUB)]; END=t0; vo=np.zeros(int((END+.1)*sr))
for x,y,t in voz:
    s=a[int(x*sr):int(y*sr)].copy(); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); j=int(t*sr); vo[j:j+len(s)]+=s
sf.write(f'v4/voz{VA}.wav',vo,sr); E=CUT[-1][1]; EC=max(MARK[CUT[-1][0]][-1]+(.5 if VA=='A' else 1.75),E+.6)
# ---------- planos ----------
def ease(p): p=min(max(p,0),1); return p*p*(3-2*p)
class Clip:
    def __init__(s,f):
        c=cv2.VideoCapture(f); s.fps=c.get(5); s.fr=[]; s.par=-1
        while 1:
            ok,x=c.read()
            if not ok: break
            s.fr.append(x)
    def at(s,t):
        p=max(t,0)*s.fps; i=min(int(p),len(s.fr)-1); k=min(i+1,len(s.fr)-1); q=p-int(p)
        if q<.05 or k==i: return s.fr[i]
        if s.par!=i:
            s.par=i; g=[cv2.cvtColor(cv2.resize(x,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for x in(s.fr[i],s.fr[k])]
            D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); s.fl=[cv2.resize(D.calc(u,v,None),(s.fr[i].shape[1],s.fr[i].shape[0]))*2 for u,v in((g[0],g[1]),(g[1],g[0]))]
        h,w=s.fr[i].shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); q=float(q)
        u=cv2.remap(s.fr[i],xx-q*s.fl[0][...,0],yy-q*s.fl[0][...,1],1,borderMode=1); v=cv2.remap(s.fr[k],xx-(1-q)*s.fl[1][...,0],yy-(1-q)*s.fl[1][...,1],1,borderMode=1)
        # donde nada se mueve (o los dos sentidos no cuadran) manda la mezcla simple: así el flujo no inventa manchas
        bl=cv2.addWeighted(s.fr[i],1-q,s.fr[k],q,0); d1=cv2.blur(cv2.absdiff(s.fr[i],s.fr[k]).max(2),(15,15)).astype(np.float32); d2=cv2.blur(cv2.absdiff(u,v).max(2),(9,9)).astype(np.float32)
        m=np.clip((d1-3)/5,0,1)*np.clip((26-d2)/12,0,1); m=cv2.GaussianBlur(m,(0,0),5)[...,None]
        return (cv2.addWeighted(u,1-q,v,q,0)*m+bl*(1-m)).astype(np.uint8)
def cam(im,z,fx=.5,fy=.5):
    h,w=im.shape[:2]; k=max(W/w,H/h)*z; cw,ch=W/k,H/k; cx=min(max(fx*w,cw/2),w-cw/2); cy=min(max(fy*h,ch/2),h-ch/2)
    return cv2.warpAffine(im,np.float32([[k,0,W/2-k*cx],[0,k,H/2-k*cy]]),(W,H),flags=cv2.INTER_CUBIC if k>1.02 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
LB={'n':cv2.imread('real/nicho.png')[436:847,149:389],'e':cv2.imread('real/ext.png')[453:849,161:387]}
def reallab(im,kd,box):
    x,y,w,h=box; lab=cv2.resize(LB[kd],(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); old=im[y:y+h,x:x+w].astype(np.float32); k=int(max(w,h)*.5)|1
    n=np.clip(lab*(cv2.GaussianBlur(old,(k,k),0)+4)/(cv2.GaussianBlur(lab,(k,k),0)+4),0,255); m=np.zeros((h,w),np.float32); e=max(2,w//40); m[e:-e,e:-e]=1; m=cv2.GaussianBlur(m,(2*e+1,)*2,0)[...,None]
    im=im.copy(); im[y:y+h,x:x+w]=(n*m+old*(1-m)).astype(np.uint8); return im
BOX={'B1':[('n',(464,799,153,269))],'B2':[('e',(468,798,153,259))],'B3':[('e',(491,769,115,195))],'B4':[('e',(480,682,150,253))],'B5':[('n',(465,756,153,257))],
'G3':[('n',(170,1064,73,121)),('e',(343,1069,69,117)),('e',(513,1069,69,117)),('e',(682,1070,69,117)),('n',(852,1067,73,121))]}
F=lambda s,w='SemiBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
def rot(t,font,cy,shadow=.55,r=7):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); bb=d.textbbox((0,0),t,font=font); x=(W-(bb[2]-bb[0]))/2-bb[0]; y=cy-(bb[3]+bb[1])/2
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).text((x,y+3),t,font=font,fill=int(255*shadow)); sh=sh.filter(ImageFilter.GaussianBlur(r)); im=Image.merge('RGBA',[Image.new('L',(W,H),0)]*3+[sh]); ImageDraw.Draw(im).text((x,y),t,font=font,fill=(255,255,255,255)); return np.array(im)
def over(f,o,al=1.):
    A=o[...,3:].astype(np.float32)/255*al; return (f*(1-A)+o[...,2::-1].astype(np.float32)*A)
NUM={k:rot(t,F(84),285) for k,t in(('B1','Nº HARM'),('B2','Nº FLAM'),('B3','Nº BCAT'),('B4','Nº CADE'),('B5','Nº 7001'))}
def rot2(t,e,cy):  # «Nº FLAM  Extracto» en una sola línea
    A,B=F(80),F(80,'Light'); wa,wb,gp=A.getlength(t),B.getlength(e),26; x=(W-wa-wb-gp)/2; im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); y=cy
    d.text((x,y),t,font=A,fill=255,anchor='lm'); d.text((x+wa+gp,y),e,font=B,fill=255,anchor='lm'); sh=Image.fromarray(np.roll((np.array(im)*.6).astype(np.uint8),3,0)).filter(ImageFilter.GaussianBlur(7)); a=np.array(im); o=np.zeros((H,W,4),np.uint8); al=np.maximum(np.array(sh),a); o[...,3]=al; o[...,:3]=np.where(al[...,None]>0,(255.*a/np.maximum(al,1))[...,None],0).astype(np.uint8); return o
for k,t in(('B2','Nº FLAM'),('B3','Nº BCAT'),('B4','Nº CADE')): NUM[k]=rot2(t,'Extracto',285)
# móvil con la web real
WS=cv2.imread('img/W.png'); g=WS.astype(np.float32); key=np.clip((g[...,1]-np.maximum(g[...,0],g[...,2])-25)/70,0,1); key=cv2.GaussianBlur(key,(3,3),0)
SX,SY,SW,SH=546,763,464,1041; REC=type('L',(),{'c':None,'at':lambda s,t:(s.__dict__.__setitem__('c',s.c or Clip('rec3/bc.mp4')),s.c.at(t))[1]})(); BAR=cv2.imread('BAR.png')
def web(t):
    sc=np.full((SH,SW,3),(247,250,252),np.uint8); r=REC.at(t); rh=round(SW*16/9); top=round(SH*.047); r=cv2.resize(r,(SW,rh),interpolation=cv2.INTER_AREA); bh=SH-top-rh
    sc[top:top+rh]=r; ba=cv2.resize(BAR,(SW,round(300*SW/1080)),interpolation=cv2.INTER_AREA); sc[top+rh:]=(247,247,247); hh=min(bh,ba.shape[0]); sc[top+rh:top+rh+hh]=ba[:hh]
    o=g.copy(); gr=np.maximum(o[...,0],o[...,2]); o[...,1]=np.minimum(o[...,1],gr+18); x=o[SY:SY+SH,SX:SX+SW]; k=key[SY:SY+SH,SX:SX+SW,None]; o[SY:SY+SH,SX:SX+SW]=x*(1-k)+sc.astype(np.float32)*.93*k; return o.clip(0,255).astype(np.uint8)
MA=cv2.imread('real/mano30.png'); m=(MA/255.)**2.1; m*=np.array([.74,.92,1.08]); MA=(m*255).clip(0,255).astype(np.uint8)
RJ=json.load(open('rec3/bc.json')) if 0 else {'home':0,'tap':1.5,'type':2.01,'typed':3.09,'pick':3.99,'product':4.33,'end':6.83}
def tw(t):  # portada → toca la lupa → escribe → ficha, a la vez que la voz
    w0=[c for c in CUT if c[0]=='W'][0]; m=[x-w0[1] for x in MARK['W']]; d=w0[2]-w0[1]
    k=[(0,.35),(m[1]-.05,1.40),(m[1]+.75,2.0),(m[2]+1.0,3.12),(m[2]+1.32,3.95),(m[2]+1.45,4.36),(max(d,m[2]+2.0),5.4)]; return float(np.interp(t,*zip(*k)))
C={}
def clip(n):
    if n not in C: C.clear(); C[n]=Clip(f'vid/{n}_o.mp4')
    return C[n]
def V(n,ss,sp,z0,z1,fx=.5,fy=.5):
    def f(t,d):
        im=clip(n).at(ss+t*sp)
        for kd,bx in BOX.get(n,[]): im=reallab(im,kd,bx)
        return cam(im,z0+(z1-z0)*ease(t/d) if z1!=z0 else z0,fx,fy)
    return f
# cierre: un solo guiño con el dedo en los labios (toma KB; se salta el parpadeo de los fotogramas 17–25)
_br=[]
def bridge():
    if not _br:
        a,b=clip('KB').fr[14].astype(np.float32),clip('KB').fr[26].astype(np.float32); ga,gb=[cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_BGR2GRAY) for x in(a,b)]
        fl=[cv2.calcOpticalFlowFarneback(p,q,None,.5,5,45,4,7,1.5,0) for p,q in((ga,gb),(gb,ga))]; yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32)
        for q in map(float,np.linspace(0,1,9)):
            u=cv2.remap(a,xx-q*fl[0][...,0],yy-q*fl[0][...,1],1,borderMode=cv2.BORDER_REPLICATE); v=cv2.remap(b,xx-(1-q)*fl[1][...,0],yy-(1-q)*fl[1][...,1],1,borderMode=cv2.BORDER_REPLICATE); _br.append((u*(1-q)+v*q).astype(np.uint8))
    return _br
def kb(K,z0,z1):
    def f(t,d):
        c=clip('KB'); p=float(np.interp(t,*zip(*K))); im=bridge()[int(round((p-14)/12*8))] if 14<p<26 else c.at(p/c.fps)
        return cam(im,z0+(z1-z0)*ease(t/d),.5,.30)
    return f
def wink(w): return [(0,34+24*w),(w,34),(w+.24,26),(w+.34,14),(w+.56,9),(w+.78,14),(w+.90,26),(w+1.22,34),(w+4.9,122)]
def slow(n,ss,use,z0=1.,z1=1.,fx=.5,fy=.5):  # reparte «use» segundos de la toma en lo que dure el plano
    def f(t,d): return V(n,ss,min(use/d,1.05),z0,z1,fx,fy)(t,d)
    return f
_e=CUT[-1][0]; _m=MARK[_e]
SHOT={'gA':lambda: kb(wink(max(.1,MARK['gA'][1]+.62)),1.0,1.05),'eB':lambda: kb(wink(_m[-1]-E+.62),1.0,1.045),'eA':lambda: kb([(0,40),(6,140)],1.0,1.045),
'M1':lambda: slow('M1',.55,2.2),'M2':lambda: slow('M2',.75,2.2,1.0,1.04),'LY':lambda: slow('LY',.6,1.7),'N1':lambda: slow('N1',*((1.45,2.2) if VA=='A' else (.55,3.1))),'N2':lambda: slow('N2',0,.95),'N3':lambda: slow('N3',.15,2.7),
'A1':lambda: slow('A1',.25,1.7,1.08,1.11,fy=.545),'B1':lambda: slow('B1',.5,1.9,1.08,1.16,fy=.535),
'A2':lambda: slow('A2',.35,2.6,1.05,1.09,fy=.53),'B2':lambda: slow('B2',.6,2.2,1.05,1.14,fy=.53),'A3':lambda: slow('A3',.35,2.6,1.22,1.27,.52,.5),'B3':lambda: slow('B3',.4,2.3,1.22,1.33,.52,.5),
'A4':lambda: slow('A4',.3,2.4,1.05,1.09,fy=.49),'B4':lambda: slow('B4',.4,2.2,1.05,1.14,fy=.49),'A5':lambda: slow('A5',.45,2.1,1.05,1.09,fy=.53),'B5':lambda: slow('B5',1.1,1.8,1.05,1.14,fy=.53),
'G3':lambda: slow('G3',.2,3.7,1.0,1.10,fy=.46),'W':lambda: (lambda t,d:cam(web(tw(t)),1.52+.05*ease(t/d),.505,.492)),'MA':lambda: (lambda t,d:cam(MA,1.02+.10*ease(t/d),.50,.47))}
S=[(x,y,SHOT[n]()) for n,x,y in CUT]
RAMP=np.clip((YY0:=np.arange(H,dtype=np.float32)-800)/260,0,1); RAMP=(RAMP*RAMP*(3-2*RAMP))[:,None,None]
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); r=np.hypot((XX-W/2)/(W/2),(YY-H/2)/(H/2))/1.414; VG=(1-.34*np.clip(r-.4,0,1)**1.5*2).clip(.6,1)[...,None]
ENDC=np.array(Image.open('END.png').convert('RGBA'))
SI={}
def subimg(w):
    if w not in SI:
        s=132
        while F(s,'Black').getlength(w)>960: s-=4
        SI[w]=rot(w,F(s,'Black'),1572,.6,6)
    return SI[w]
def frame(t):
    i=max(k for k,s in enumerate(S) if t>=s[0]-1e-6); s=S[i]; im=s[2](t-s[0],s[1]-s[0]).astype(np.float32)
    x=(im-128)*1.06+126; x*=VG
    hit=t-s[0]
    n=[CUT[i][0]] if CUT[i][0] in NUM else []
    if n:
        x*=1+.55*max(0,1-hit/.22)**2
        x=over(x,NUM[n[0]],ease(hit/.30))
    if t>=EC-.35: x*=1-(.10+.58*RAMP)*ease((t-EC+.35)/.6)
    if t>=EC: x=over(x,ENDC,ease((t-EC)/.45))
    for w,p,q in SUB:
        if p<=t<q: k=ease((t-p)/.16); x=over(x,subimg(w),.15+.85*k)
    x+=np.random.default_rng(int(t*FPS)).normal(0,3.0,(H//2,W//2,1)).astype(np.float32).repeat(2,0).repeat(2,1)
    if t>END-.25: x*=(END-t)/.25
    return x.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[float(x) for x in sys.argv[2:]] or [ (s[0]+s[1])/2 for s in S]; fr=[cv2.resize(frame(t),(360,640),interpolation=cv2.INTER_AREA) for t in T]
        while len(fr)%6: fr.append(np.zeros_like(fr[0]))
        cv2.imwrite('still.jpg',np.vstack([np.hstack(fr[i:i+6]) for i in range(0,len(fr),6)])); print([round(s[0],2) for s in S],round(END,2),round(EC,2))
    else:
        # un archivo por plano (se retoma donde se quedó) y al final se unen sin recodificar
        NF=int(END*FPS); os.makedirs(f'v4/seg{VA}',exist_ok=True); L=[]
        for k,(n,x,y) in enumerate(CUT):
            i0=math.ceil(x*FPS-1e-6*FPS); i1=NF if k==len(CUT)-1 else math.ceil(y*FPS-1e-6*FPS); o=f'v4/seg{VA}/{k:02d}.mp4'; L.append(o)
            if os.path.exists(o): continue
            p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 12 -pix_fmt yuv420p {o[:-4]}.t.mp4',shell=True,stdin=subprocess.PIPE)
            for i in range(i0,i1): p.stdin.write(frame(i/FPS).tobytes())
            p.stdin.close()
            if p.wait()==0: os.rename(o[:-4]+'.t.mp4',o)
            print(k,n,i1-i0,flush=True)
        open(f'v4/l{VA}.txt','w').write(''.join(f"file '{os.path.abspath(o)}'\n" for o in L))
        subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i v4/l{VA}.txt -c copy v4/base{VA}.mp4',shell=True,check=True); print('ok',NF)
