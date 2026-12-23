# Imagen «2005»: python3 img.py <dia|noche> [segundo para foto fija]
import sys,json,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
modo=sys.argv[1];still=float(sys.argv[2]) if len(sys.argv)>2 else None
SRC='../amancio/v/bruto.mov';DUR=10.6;W,H=720,576;N=modo=='noche'
x,y,w,h=(560,130,860,645) if N else (380,30,1240,930)
vf=f'crop={w}:{h}:{x}:{y},scale={W}:{H}:flags=area,format=rgb24'
rd=subprocess.Popen(['ffmpeg','-v','error']+(['-ss',str(still)] if still is not None else [])+['-i',SRC,'-t',str(DUR if still is None else .04),'-vf',vf,'-f','rawvideo','-'],stdout=subprocess.PIPE)
tmp=f'{modo}.avi'
wr=None if still is not None else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','25','-i','-','-vf','scale=out_color_matrix=bt601:out_range=tv,format=yuv420p,setsar=16/15','-c:v','dvvideo',tmp],stdin=subprocess.PIPE)
rng=np.random.default_rng(3)
# fecha del menú, como la grababan aquellas cámaras
def osd(t):
  im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf',26)
  s=int(t);d.text((W-46,H-78),'23 DIC 2005',255,f,anchor='rs');d.text((W-46,H-48),f'10:51:{(12+s)%60:02d}',255,f,anchor='rs');return np.asarray(im)
xx,yy=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,H));vig=1-(.62 if N else .2)*np.clip((((xx*.95+.02)**2+((yy+.02)*.95)**2)),0,1.25)
vig=vig[...,None].astype(np.float32)
Tn=[(rng.standard_normal((H//2,W//2,3))).astype(np.float32) for _ in range(9)];Tl=[rng.standard_normal((H,W,1)).astype(np.float32) for _ in range(9)]
Tn=[cv2.GaussianBlur(cv2.resize(q,(W,H)),(0,0),2.2)*3 for q in Tn];Tl=[cv2.GaussianBlur(q,(0,0),.7)[...,None]*1.8 for q in Tl]
i=0;exp=1.
while True:
  b=rd.stdout.read(W*H*3)
  if len(b)<W*H*3: break
  t=i/25 if still is None else still
  a=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)/255
  # óptica blanda
  a=cv2.GaussianBlur(a,(0,0),.9 if not N else 1.3)
  # exposición automática que respira
  exp=1+.035*np.sin(t*1.1)+.02*np.sin(t*2.7+1)
  if N:
    g=a@np.array([.55,.35,.1],np.float32)           # visión nocturna: monocroma, piel clara
    g=np.clip((g-.09)*1.45,0,1.25)**1.55*vig[...,0]*exp
    gl=cv2.GaussianBlur(g,(0,0),22);g=g*.72+gl*.30
    a=np.stack([g*.80+.012,g*.76+.012,g*1.0+.028],-1)
    a=np.minimum(a,.93)
  else:
    a=np.clip(a*1.17*exp-.045,0,None)
    a=np.where(a>.72,.72+(a-.72)*1.9,a)              # poco rango: blancos quemados
    # estela vertical del sensor CCD en las luces
    hi=np.clip(a.min(-1)-.93,0,1);col=cv2.GaussianBlur(hi.mean(0)[None].astype(np.float32),(0,0),1.2)[0];a=a+np.clip(col*.55,0,.10)[None,:,None]
    a=np.clip(a,0,1);m=a.mean(-1,keepdims=True)
    a=m+(a-m)*1.0;a=a*np.array([1.035,1.0,.93],np.float32)+np.array([.03,.035,.045],np.float32)
    a=a*vig
  a=np.clip(a,0,1)
  yc=cv2.cvtColor(a.astype(np.float32),cv2.COLOR_RGB2YCrCb)
  # color a un cuarto de resolución y corrido (4:1:1)
  c=cv2.resize(yc[...,1:],(W//5,H//2),interpolation=cv2.INTER_AREA);c=cv2.resize(c,(W,H),interpolation=cv2.INTER_LINEAR);yc[...,1:]=np.roll(c,3,1)
  # realce electrónico: halo en los bordes
  Y=yc[...,0];k=.8 if not N else .5;Y=Y+k*(Y-cv2.GaussianBlur(Y,(0,0),sigmaX=2.0,sigmaY=.8))
  j=(i*5+2)%9;amp=(.020 if not N else .026)*(1.25-Y)
  yc[...,0]=Y+Tl[j][...,0]*amp
  yc[...,1:]+=Tn[(i*4+1)%9][...,:2]*(.010 if not N else .006)
  a=cv2.cvtColor(np.clip(yc,0,1).astype(np.float32),cv2.COLOR_YCrCb2RGB)
  # entrelazado suave: las líneas pares van un pelo desplazadas
  a[1::2]=a[1::2]*.6+np.roll(a,1,1)[1::2]*.4
  if not N:
    o=osd(t)[...,None]/255.;sh=np.roll(np.roll(o,2,0),2,1);a=a*(1-.7*sh);a=a*(1-o)+o*.95
  u=(np.clip(a,0,1)*255).astype(np.uint8)
  if still is not None: cv2.imwrite(f'st_{modo}.png',u[...,::-1]);break
  wr.stdin.write(u.tobytes());i+=1
if wr: wr.stdin.close();wr.wait();print(i)
