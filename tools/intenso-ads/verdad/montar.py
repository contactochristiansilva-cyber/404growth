"""«Nunca digo la verdad» · montaje del anuncio de las 5 equivalencias (29/12/2026)."""
import cv2,numpy as np,json,subprocess,sys,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FPS,W,H=30,1080,1920; B0,BT=.21,.6269
b=lambda n:B0+BT*n
# ---------- voz a compás ----------
a,sr=sf.read('vo/v2.wav'); a=a.mean(1) if a.ndim>1 else a
P0,P=b(8),[b(12)+BT*3*i for i in range(4)]; G,Wb,R,E=b(24),b(29),b(36),b(40); END=E+6.0
VO=[(['SIEMPRE','ME','PREGUNTAN','QUÉ','PERFUME','LLEVO'],0.0,1.74,.16),(['Y','NUNCA','DIGO','LA','VERDAD'],2.0,2.95,b(3)+.12),
(['CREEN','QUE ES','UNO','DE MÁS DE','200 €'],3.38,5.13,b(5)+.12),
(['¿USAS','HARMONY?'],5.40,6.09,P0+.12),(['PRUEBA','ESTE'],6.37,7.01,b(10)+.10),
(['¿FLAMENCO?'],7.30,7.93,P[0]+.08),(['ESTE'],8.30,8.79,P[0]+BT*1.5+.07),(['¿BABYCAT?'],9.17,9.82,P[1]+.08),(['ESTE'],10.18,10.70,P[1]+BT*1.5+.07),
(['¿OUD','CADENZA?'],11.08,11.86,P[2]+.05),(['ESTE'],8.30,8.79,P[2]+BT*1.5+.07),(['¿ABSOLU','AVENTUS?'],12.17,13.03,P[3]+.03),(['ESTE'],13.15,13.62,P[3]+BT*1.5+.07),
(['SON LAS','EQUIVALENCIAS','DE INTENSO'],13.80,15.33,G+.10),(['DESDE','11,95 €'],15.56,16.97,G+1.74),
(['ENTRA EN','INTENSOFRAGANCIAS.COM'],17.33,19.08,Wb+.08),(['TOCA','LA LUPA'],19.33,20.03,Wb+1.95),(['Y ESCRIBE','EL NOMBRE','DEL TUYO'],20.19,21.51,Wb+2.72),
(['EN TU','PRIMER','PEDIDO','TE','REGALAMOS','UN PERFUME'],21.80,23.72,R+.10),(['¿Y TÚ?'],24.13,24.49,E+.15),(['¿VAS A','DECIR','LA VERDAD?'],25.01,26.0,E+.86)]
SYL={'200 €':5.5,'11,95 €':7,'¿USAS':2,'INTENSOFRAGANCIAS.COM':9,'EQUIVALENCIAS':6}
def syl(w): return SYL.get(w,max(1,sum(w.upper().count(v) for v in 'AEIOUÁÉÍÓÚ')-sum(w.count(d) for d in('IE','UE','IA','EU','UA','UI'))))
SUB=[]; vo=np.zeros(int(END*sr)); f=int(.012*sr)
for ws,x,y,at in VO:
    s=a[int(x*sr):int(y*sr)].copy(); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); j=int(at*sr); vo[j:j+len(s)]+=s
    L=[syl(w)+.25 for w in ws]; t=at; D=y-x-.05
    for w,l in zip(ws,L): d=D*l/sum(L); SUB.append((w,t,t+d)); t+=d
    SUB[-1]=(SUB[-1][0],SUB[-1][1],SUB[-1][2]+.10)
sf.write('vo/mix.wav',vo,sr); json.dump(SUB,open('sub.json','w'),ensure_ascii=False)
# ---------- planos ----------
def ease(p): p=min(max(p,0),1); return p*p*(3-2*p)
class Clip:
    def __init__(s,f):
        c=cv2.VideoCapture(f); s.fps=c.get(5); s.fr=[]
        while 1:
            ok,x=c.read()
            if not ok: break
            s.fr.append(x)
    def at(s,t):
        p=max(t,0)*s.fps; i=min(int(p),len(s.fr)-1); k=min(i+1,len(s.fr)-1); q=p-int(p)
        return s.fr[i] if q<.05 or k==i else cv2.addWeighted(s.fr[i],1-q,s.fr[k],q,0)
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
# móvil con la web real
WS=cv2.imread('img/W.png'); g=WS.astype(np.float32); key=np.clip((g[...,1]-np.maximum(g[...,0],g[...,2])-25)/70,0,1); key=cv2.GaussianBlur(key,(3,3),0)
SX,SY,SW,SH=546,763,464,1041; REC=Clip('rec3/bc.mp4'); BAR=cv2.imread('BAR.png')
def web(t):
    sc=np.full((SH,SW,3),(247,250,252),np.uint8); r=REC.at(t); rh=round(SW*16/9); top=round(SH*.047); r=cv2.resize(r,(SW,rh),interpolation=cv2.INTER_AREA); bh=SH-top-rh
    sc[top:top+rh]=r; ba=cv2.resize(BAR,(SW,round(300*SW/1080)),interpolation=cv2.INTER_AREA); sc[top+rh:]=(247,247,247); hh=min(bh,ba.shape[0]); sc[top+rh:top+rh+hh]=ba[:hh]
    o=g.copy(); gr=np.maximum(o[...,0],o[...,2]); o[...,1]=np.minimum(o[...,1],gr+18); x=o[SY:SY+SH,SX:SX+SW]; k=key[SY:SY+SH,SX:SX+SW,None]; o[SY:SY+SH,SX:SX+SW]=x*(1-k)+sc.astype(np.float32)*.93*k; return o.clip(0,255).astype(np.uint8)
MA=cv2.imread('real/mano30.png'); m=(MA/255.)**2.1; m*=np.array([.74,.92,1.08]); MA=(m*255).clip(0,255).astype(np.uint8)
RJ=json.load(open('rec3/bc.json')) if 0 else {'home':0,'tap':1.5,'type':2.01,'typed':3.09,'pick':3.99,'product':4.33,'end':6.83}
def tw(t):  # tiempo de la grabación en cada momento del plano: portada → toca la lupa → escribe → ficha
    k=[(0,.55),(1.75,1.45),(2.6,2.0),(3.55,3.12),(3.85,3.95),(3.98,4.36),(4.9,5.6)]; return float(np.interp(t,*zip(*k)))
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
h=BT*1.5
# cierre: un solo guiño con el dedo en los labios (toma KB; se salta el parpadeo de los fotogramas 17–25)
_br=[]
def bridge():
    if not _br:
        a,b=clip('KB').fr[14].astype(np.float32),clip('KB').fr[26].astype(np.float32); ga,gb=[cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_BGR2GRAY) for x in(a,b)]
        fl=[cv2.calcOpticalFlowFarneback(p,q,None,.5,5,45,4,7,1.5,0) for p,q in((ga,gb),(gb,ga))]; yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32)
        for q in map(float,np.linspace(0,1,9)):
            u=cv2.remap(a,xx-q*fl[0][...,0],yy-q*fl[0][...,1],1,borderMode=cv2.BORDER_REPLICATE); v=cv2.remap(b,xx-(1-q)*fl[1][...,0],yy-(1-q)*fl[1][...,1],1,borderMode=cv2.BORDER_REPLICATE); _br.append((u*(1-q)+v*q).astype(np.uint8))
    return _br
GK=[(0,66),(1.35,34),(1.57,26),(1.66,14),(1.86,9),(2.06,14),(2.16,26),(2.46,34),(6.1,121)]
def guino(t,d):
    c=clip('KB'); p=float(np.interp(t,*zip(*GK)))
    im=bridge()[int(round((p-14)/12*8))] if 14<p<26 else c.at(p/c.fps)
    return cam(im,1.0+.045*ease(t/d),.5,.30)
RAMP=np.clip((YY0:=np.arange(H,dtype=np.float32)-800)/260,0,1); RAMP=(RAMP*RAMP*(3-2*RAMP))[:,None,None]
S=[(0,b(3),V('M1',.55,1.12,1.0,1.0)),(b(3),b(5),V('M2',.95,1.1,1.0,1.04)),(b(5),b(8),V('LY',.4,1.25,1.0,1.0)),
(b(8),b(10),V('A1',.25,1,1.08,1.10,fy=.545)),(b(10),b(12),V('B1',.5,1.1,1.08,1.16,fy=.535))]
for i,(k,q,s0) in enumerate((('A2','B2',.75),('A3','B3',.7),('A4','B4',.3),('A5','B5',.55))):
    z=1.22 if i==1 else 1.05; y=(.53,.5,.49,.53)[i]
    S+=[(P[i],P[i]+h,V(k,s0,1.1,z,z*1.03,fx=.5 if i!=1 else .52,fy=y)),(P[i]+h,P[i]+2*h,V(q,(.9,.7,.5,1.55)[i],1.1,z,z*1.09,fx=.5 if i!=1 else .52,fy=y))]
S+=[(G,Wb,V('G3',.3,1.05,1.0,1.10,fy=.46)),(Wb,R,lambda t,d:cam(web(tw(t)),1.52+.05*ease(t/d),.505,.492)),
(R,E,lambda t,d:cam(MA,1.02+.10*ease(t/d),.50,.47)),(E,END,guino)]
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); r=np.hypot((XX-W/2)/(W/2),(YY-H/2)/(H/2))/1.414; VG=(1-.34*np.clip(r-.4,0,1)**1.5*2).clip(.6,1)[...,None]
ENDC=np.array(Image.open('END.png').convert('RGBA')); EC=E+3.55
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
    n=[k for k,q in(('B1',4),('B2',6),('B3',8),('B4',10),('B5',12)) if q==i]
    if n:
        x*=1+.9*max(0,1-hit/.13)**2
        x=over(x,NUM[n[0]],min(1,hit/.14))
    if t>=EC-.35: x*=1-(.10+.58*RAMP)*ease((t-EC+.35)/.6)
    if t>=EC: x=over(x,ENDC,ease((t-EC)/.45))
    for w,p,q in SUB:
        if p<=t<q: k=min(1,(t-p)/.08); x=over(x,subimg(w),.45+.55*k)
    x+=np.random.default_rng(int(t*FPS)).normal(0,3.0,(H//2,W//2,1)).astype(np.float32).repeat(2,0).repeat(2,1)
    if t>END-.25: x*=(END-t)/.25
    return x.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[float(x) for x in sys.argv[2:]] or [ (s[0]+s[1])/2 for s in S]; fr=[cv2.resize(frame(t),(360,640),interpolation=cv2.INTER_AREA) for t in T]
        while len(fr)%6: fr.append(np.zeros_like(fr[0]))
        cv2.imwrite('still.jpg',np.vstack([np.hstack(fr[i:i+6]) for i in range(0,len(fr),6)])); print([round(s[0],2) for s in S],round(END,2),round(EC,2))
    else:
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p {sys.argv[3] if len(sys.argv)>3 else "base.mp4"}',shell=True,stdin=subprocess.PIPE)
        for i in range(int(sys.argv[2]) if len(sys.argv)>2 else 0,int(END*FPS)): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait(); print('ok',END)
