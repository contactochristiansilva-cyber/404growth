"""python3 monta.py <seg_a> <seg_b> <salida.mp4>  ·  o  python3 monta.py still t1 t2 ... -> hoja"""
import cv2,numpy as np,sys,subprocess,os,json
G='/home/claude/amancio/g';sys.path.insert(0,G);os.environ['PYTHONDONTWRITEBYTECODE']='1'
from segs import S as GS,win
from linea import F
sys.path.insert(0,'/home/claude/amancio/buf')
from mano import aplica
from PIL import Image,ImageDraw,ImageFont,ImageFilter
SRC='/home/claude/amancio/v/bruto.mov';W,H,FPS=1920,1080,25;END=15425
SUB=json.load(open('subs.json'))
cl=lambda x:max(0.,min(1.,x))
def eio(x):
    x=cl(x);return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
BG=np.full((H,W,3),242,np.uint8)
def blend(a,b,m):
    m3=cv2.merge([m]*3);return cv2.add(cv2.multiply(a,255-m3,scale=1/255),cv2.multiply(b,m3,scale=1/255))
SC='scale=%s:flags=accurate_rnd+full_chroma_int+bicubic'
def dec(path,ss,vf,n=None):
    c=['ffmpeg','-v','error']+(['-ss',f'{ss:.3f}'] if ss else [])+['-i',path,'-vf',vf]+(['-frames:v',str(n)] if n else [])+['-f','rawvideo','-pix_fmt','bgr24','-']
    return subprocess.Popen(c,stdout=subprocess.PIPE)
def rd(p):
    b=p.stdout.read(W*H*3);return np.frombuffer(b,np.uint8).reshape(H,W,3) if len(b)==W*H*3 else None
# --- clips a pantalla completa, leídos en orden
SUBE={20:58,14:76,19:54,24:62}  # gráficos que suben, en píxeles
UP={'07.mp4':64,'09.mp4':112}  # planos que suben para dejar sitio al subtítulo
class Clip:
    def __init__(s,it):
        s.a,s.b,s.f,s.ss,s.m=it;s.p=None;s.k=-1;s.last=None
        if s.m=='img':
            i=cv2.imread(s.f);h,w=i.shape[:2];r=max(W*1.1/w,H*1.1/h);s.im=cv2.resize(i,None,fx=r,fy=r,interpolation=cv2.INTER_AREA if r<1 else cv2.INTER_CUBIC)
    def get(s,t):
        k=int(round((t-s.a)*FPS))
        if s.m=='img':
            h,w=s.im.shape[:2];z=(W*1.0/w if W/w>H/h else H/h)*(1.0+.05*(t-s.a)/(s.b-s.a)+.0)
            an={'zara2':.12,'zara5':.6,'zara0':.45,'zara10':.35}[os.path.basename(s.f)[:-4]]
            return cv2.warpAffine(s.im,np.float32([[z,0,W/2-w/2*z],[0,z,-(h*z-H)*an]]),(W,H),flags=cv2.INTER_LINEAR)
        if s.p is None or k<s.k:
            vf=('fps=25,' if s.m=='25' else '')+f'scale={W}:{H}:force_original_aspect_ratio=increase:in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int+lanczos,crop={W}:{H}'+('' if '/ap/' not in s.f else ',hue=s=0')
            r=24 if ('/ap/' in s.f or '13983396' in s.f or '12715991' in s.f) else 30 if ('32697825' in s.f or '1538132' in s.f) else 25
            s.p=dec(s.f,s.ss+(k/ r if s.m=='n' else k/25),('' if s.m=='25' else 'setpts=N/25/TB,')+vf);s.k=k-1
            s.p.stdout
        while s.k<k:
            f=rd(s.p);s.k+=1
            if f is None:break
            u=UP.get(s.f[-6:],0) if '/ap/' in s.f else 0
            if u:
                g=np.vstack([f[u:],np.repeat(cv2.GaussianBlur(f[-6:],(0,0),45)[-1:],u,0)]);f=g
            s.last=f
        return s.last
    def close(s):
        if s.p:s.p.stdout.close();s.p.kill();s.p.wait();s.p=None
CL=[Clip(i) for i in F]
# --- zoom de corte: uno por frase, nunca dentro de una pantalla dividida
GA=[(x,y) for n,ps in GS for m,x,y in ps if m=='A']
Z=[(0.,1.)];st=[SUB[i+1][0] for i in range(len(SUB)-1) if SUB[i][2][-1]=='.']
for t in st:
    if 519.2<t<537.7 or any(x-.3<t<y+.3 for x,y in GA) or t-Z[-1][0]<2.6:continue
    Z.append((t,1.09 if Z[-1][1]==1. else 1.))
Z=[z for z in Z if not 514<z[0]<537.7];Z=sorted(Z+[(513.4,1.)])
# despedida: un corte de zoom más, en «y que lo veas» (antes iba el surf)
Z=[z for z in Z if z[0]<608.6]+[(608.64,1.09 if [z for z in Z if z[0]<608.6][-1][1]==1. else 1.)]+[(t,1.09 if v==1. else 1.) for t,v in Z if t>=608.6]
def zoom(t):
    v=1.
    for a,z in Z:
        if a<=t+1e-6:v=z
    return v
MC={}
def card(f,p):
    x0,y0,x1,y1=60*p,60*p,W+(920-W)*p,H-60*p;s=1-.111*p
    v=cv2.warpAffine(f,np.float32([[s,0,(x0+x1)/2-(960+5*p)*s],[0,s,(y0+y1)/2-540*s]]),(W,H),flags=cv2.INTER_AREA if p>.02 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    k=round(p,4)
    if k not in MC:
        X0,Y0,X1,Y1=[int(round(q*4)) for q in(x0,y0,x1,y1)];r=max(1,int(160*p));z=np.zeros((H*4,W*4),np.uint8)
        cv2.rectangle(z,(X0+r,Y0),(X1-r,Y1),255,-1);cv2.rectangle(z,(X0,Y0+r),(X1,Y1-r),255,-1)
        for cx in(X0+r,X1-r):
            for cy in(Y0+r,Y1-r):cv2.circle(z,(cx,cy),r,255,-1)
        MC[k]=cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA)
    return blend(BG,v,MC[k])
# --- subtítulos
FT={}
def spr(txt,sz):
    k=(txt,sz)
    if k not in FT:
        f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf',sz);w=int(f.getlength(txt))+60;h=sz*2
        m=Image.new('L',(w,h),0);ImageDraw.Draw(m).text((w/2,h/2),txt,font=f,fill=255,anchor='mm')
        sh=np.asarray(m.filter(ImageFilter.GaussianBlur(5))).astype(np.float32)*.75+np.asarray(m.filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)*.45
        FT[k]=(np.asarray(m),np.clip(sh,0,165).astype(np.uint8))
        if len(FT)>60:FT.pop(next(iter(FT)))
    return FT[k]
def put(f,txt,cx,cy,sz,dark):
    m,sh=spr(txt,sz);h,w=m.shape;x=int(round(cx-w/2));y=int(round(cy-h/2));r=f[y:y+h,x:x+w]
    if dark:r=blend(r,np.full_like(r,17),m)
    else:r=blend(blend(r,np.zeros_like(r),sh),np.full_like(r,255),m)
    f[y:y+h,x:x+w]=r
DK={}
def frame(b,t):
    """b: fotograma original; t: segundo"""
    lay='yo';p=0.;c=next((c for c in CL if c.a-1e-6<=t<c.b-1e-6),None)
    if c:
        f=c.get(t);lay='mono' if '/ap/' in c.f else 'stock';key=c.a
    else:
        if 519<=t<537.7:b=aplica(b,t)
        z=zoom(t);f=b if z==1. else cv2.warpAffine(b,np.float32([[z,0,975*(1-z)],[0,z,400*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC);key=0
    for c2 in CL:
        if c2.p and c2 is not c and c2.b<t-.1:c2.close()
    for n,ps in GS:
        a,z=win(ps)
        if not(ps[0][1]-1e-6<=t<ps[-1][2]):continue
        for k,(m,x,y) in enumerate(ps):
            if m=='A' and x<=t<y:
                q=1. if (k+1<len(ps) or n in(2,5,17,35)) else 1-eio((t-(y-.44))/.44);p=min(1. if n==3 else eio((t-x)/.6),q);f=card(f,p)
            if m=='B' and x<=t<y:
                lay='b';key=x
                if t-x>.05:p=0.
        o=cv2.imread(f'{G}/ov/{n:02d}/{int(round((t-a)*FPS)):04d}.png',-1)
        if o is not None and n in SUBE:  # la última línea se confundía con el subtítulo
            o=cv2.warpAffine(o,np.float32([[1,0,0],[0,1,-SUBE[n]*cl((t-ps[0][1])/.36)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        if o is not None and n==7 and lay=='b' and t<ps[-1][2] and o.shape[2]==3:  # el mapa se funde bajo el subtítulo
            q=np.clip((np.arange(930,H)-930)/50,0,1)[:,None,None];o=o.copy();o[930:]=(o[930:]*(1-q)+242*q+.5).astype(np.uint8)
        if o is not None:f=o if o.shape[2]==3 else blend(f,o[:,:,:3],o[:,:,3])
    f=f.copy()
    s=next((s for s in SUB if s[0]-.04<=t<s[1]-.04),None)
    if s:
        cy=1014 if lay=='b' else 1004;cx=960+(490-960)*p;cy+=(950-cy)*p;sz=int(round(56-6*p))
        dark=False
        if lay in('mono','b'):
            k=(s[0],key)
            if k not in DK:DK[k]=cv2.cvtColor(f[int(cy)-26:int(cy)+26,560:1360],cv2.COLOR_BGR2GRAY).mean()>150
            dark=DK[k]
            if lay=='b' and t-key<.3 and not DK[k]:DK.pop(k)
        put(f,s[2],cx,cy,sz,dark)
    return f
BASE=SC%'in_color_matrix=bt709:in_range=tv'
if __name__=='__main__':
    if sys.argv[1]=='still':
        O=[]
        for t in map(float,sys.argv[2:]):
            t=round(t*25)/25;p=dec(SRC,t,BASE,1);b=rd(p);p.wait()
            for c in CL:c.close()
            im=cv2.resize(frame(b,t),(960,540),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{int(t//60)}:{t%60:05.2f}',(10,24),0,.6,(0,0,255),2);O.append(im)
        while len(O)%2:O.append(O[0]*0+255)
        cv2.imwrite('/home/claude/amancio/v/st.jpg',np.vstack([np.hstack(O[i:i+2]) for i in range(0,len(O),2)]),[1,88]);sys.exit()
    a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    d=dec(SRC,a/FPS,BASE);tmp=out+'.tmp.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-vf',(SC%'out_color_matrix=bt709:out_range=tv')+',format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:v','libx264','-preset','medium','-crf','17','-g','50','-video_track_timescale','12800',tmp],stdin=subprocess.PIPE)
    prev=None
    for i in range(a,b):
        f=rd(d);f=prev if f is None else f;prev=f
        e.stdin.write(frame(f,i/FPS).tobytes())
        if i%250==0:print(i,flush=True)
    e.stdin.close();assert e.wait()==0;d.stdout.close();d.kill();os.replace(tmp,out);print('ok',out)
