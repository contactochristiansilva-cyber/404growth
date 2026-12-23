# «Cámara de 2005»: python3 cam2005.py <config.py> [segundos para fotos fijas…]
# Edita un clip entero: recorte, cortes, zoom de motor, enfoque que busca, luz automática, saltos de cinta,
# subtítulos de una línea y la voz de megafonía (avion.py). Los tiempos de la config son los del clip original.
import sys,os,json,subprocess,numpy as np,cv2,runpy
from PIL import Image,ImageDraw,ImageFont
C=runpy.run_path(sys.argv[1]);stills=[float(x) for x in sys.argv[2:]];AQ=os.path.dirname(os.path.abspath(__file__))
fmt=C['formato'];V=fmt=='completo';N=fmt=='noche';SRC=C['video'];A,B=C['tramo'];FPS=25;SW,SH=C['medida']
W,H=(576,1024) if V else (720,576);AR=W/H if V else 4/3
BW=C['ancho'];C0,C1=C['centro'],C['cerca'];Z=C['zoom'];GL=C.get('cinta',[]);FOC=C.get('foco',[]);G=C.get('luz',1.17)
CUTS=sorted({z[0] for z in Z if z[4:]==('corte',)})
MONO=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf',s)
INT=lambda n,s:ImageFont.truetype('/usr/share/fonts/opentype/inter/'+n+'.otf',s)
def ease(u,e=.12):
  u=min(1,max(0,u));k=1/(1-e);return k*u*u/(2*e) if u<e else k*(u-e/2) if u<1-e else 1-k*(1-u)**2/(2*e)
def zoom(t):
  z=Z[0][2]
  for a,b,p,q,*_ in Z:
    if t>=a-1e-6: z=p+(q-p)*ease((t-a)/(b-a))
  return z
def osd(t):
  im=Image.new('L',(W,H),0)
  if N or not C.get('fecha'): return None
  d=ImageDraw.Draw(im);h,m,s=C['hora'];s+=int(t-A);hh=f'{h:02d}:{m+s//60:02d}:{s%60:02d}'
  if V: d.text((40,150),C['fecha'],255,MONO(25),anchor='ls');d.text((40,180),hh,255,MONO(25),anchor='ls')
  else: d.text((W-44,H-52),C['fecha'],255,MONO(25),anchor='rs');d.text((W-44,H-26),hh,255,MONO(25),anchor='rs')
  return np.asarray(im)
rng=np.random.default_rng(3)
Tl=[cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),.7)*1.8 for _ in range(9)]
Tn=[cv2.GaussianBlur(cv2.resize(rng.standard_normal((H//2,W//2,2)).astype(np.float32),(W,H)),(0,0),2.2)*3 for _ in range(9)]
xx,yy=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,H));vig=(1-.2*np.clip((xx*.95)**2+(yy*.95)**2,0,1.25))[...,None].astype(np.float32)
foco=np.exp(-((xx/.62)**2+((yy+.08)/.95)**2)**1.15).astype(np.float32);foco=.10+.98*foco      # luz de la propia cámara: solo llega a él
gy=np.clip((np.linspace(0,1,H)-.56)/.24,0,1);gy=gy*gy*(3-2*gy);suelo=(1-(.50 if V else 0)*gy)[:,None,None].astype(np.float32)
def frame(src,t,i):
  z=zoom(t);hh=BW/AR/z/1.035;s=H/hh;sx=W/(BW/z/1.035);u=min(1,max(0,(z-1)/.6));cx=C0[0]+(C1[0]-C0[0])*u;cy=C0[1]+(C1[1]-C0[1])*u;q=SW/1920
  cx+=q*(5*np.sin(t*1.9+.4)+3*np.sin(t*4.3)+1.2*np.sin(t*9.1+2));cy+=q*(4*np.sin(t*1.5+2)+2.4*np.sin(t*3.7+1)+np.sin(t*8.3))   # en mano, muy leve
  m=hh/2+3*q;cy=min(max(cy,m),SH-m) if 2*m<SH else SH/2
  r=np.deg2rad(.35*np.sin(t*1.1)+.18*np.sin(t*2.9+1));c_,s_=np.cos(r),np.sin(r)
  M=np.array([[c_*sx,-s_*sx,W/2-sx*(c_*cx-s_*cy)],[s_*s,c_*s,H/2-s*(s_*cx+c_*cy)]],np.float32)
  a=cv2.warpAffine(cv2.GaussianBlur(src,(0,0),max(.45/s,.4)),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
  f=(1.2 if N else .85)+sum(k*np.exp(-((t-t0)/d)**2) for t0,k,d in FOC);a=cv2.GaussianBlur(a,(0,0),f)
  ex=1+.035*np.sin(t*1.1)+.02*np.sin(t*2.7+1)+(.55 if not N else .35)*np.exp(-(t-A)/.16)+sum(.14*np.exp(-(t-c)/.18) for c in CUTS if t>=c-1e-6)
  if N:
    g=a@np.array([.55,.35,.1],np.float32);g=np.clip((g-.06)*G,0,1.3)**1.5*foco*ex;gl=cv2.GaussianBlur(g,(0,0),22);g=g*.74+gl*.28
    a=np.minimum(np.stack([g*.80+.012,g*.76+.012,g+.028],-1),.93)
  else:
    a=np.clip(a*G*ex-.045,0,None);a=np.where(a>.72,.72+(a-.72)*1.9,a)
    hi=np.clip(a.min(-1)-.93,0,1);col=cv2.GaussianBlur(hi.mean(0)[None].astype(np.float32),(0,0),1.2)[0];a=np.clip(a+np.clip(col*.55,0,.10)[None,:,None],0,1)
    a=(a*np.array(C.get('tono',(1.035,1,.93)),np.float32)+np.array([.03,.035,.045],np.float32))*vig
  a=np.clip(a,0,1);yc=cv2.cvtColor(a.astype(np.float32),cv2.COLOR_RGB2YCrCb);c=cv2.resize(cv2.resize(yc[...,1:],(W//5,H//2),interpolation=cv2.INTER_AREA),(W,H));yc[...,1:]=np.roll(c,3,1)
  Y=yc[...,0];Y=Y+(.5 if N else .8)*(Y-cv2.GaussianBlur(Y,(0,0),sigmaX=2.0,sigmaY=.8));yc[...,0]=Y+Tl[(i*5+2)%9]*(.030 if N else .020)*(1.25-Y);yc[...,1:]+=Tn[(i*4+1)%9]*(.006 if N else .010)
  a=cv2.cvtColor(np.clip(yc,0,1).astype(np.float32),cv2.COLOR_YCrCb2RGB);a[1::2]=a[1::2]*.6+np.roll(a,1,1)[1::2]*.4
  a=a*suelo;o=osd(t)
  if o is not None: o=o[...,None]/255.;sh=np.roll(np.roll(o,2,0),2,1);a=a*(1-.7*sh);a=a*(1-o)+o*.95
  for g in GL:                                      # salto de cinta: 3 fotogramas
    k=round((t-g)*FPS)
    if 0<=k<3:
      R=np.random.default_rng(int(g*100)+k);h0=int(H*(.25+.22*k));bh=[90,60,34][k]
      for y in range(h0,min(H,h0+bh),8): a[y:y+8]=np.roll(a[y:y+8],int(R.integers(-46,46)),1)*.85+.10*R.random()
      m=a.mean(-1,keepdims=True);a=m+(a-m)*[.25,.55,.85][k]
  return (np.clip(a,0,1)*255).astype(np.uint8)
def rd(a,d): return subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-i',SRC,'-t',str(d),'-vf','format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
NB=SW*SH*3;im=lambda b:np.frombuffer(b,np.uint8).reshape(SH,SW,3)
if stills:
  cv2.imwrite(C['salida']+'.jpg',np.hstack([frame(im(rd(t,.04).stdout.read(NB)),t,int(t*25)) for t in stills])[...,::-1]);sys.exit()
tmp=C['salida']+'.tmp.avi';sar='' if V else ',setsar=16/15'
wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','25','-i','-','-vf','scale=out_color_matrix=bt601:out_range=tv,format=yuv420p'+sar]+(['-c:v','mpeg4','-g','12','-q:v','4'] if V else ['-c:v','dvvideo'])+[tmp],stdin=subprocess.PIPE)
n=round((B-A)*FPS);p=rd(A,B-A+.2)
for i in range(n): wr.stdin.write(frame(im(p.stdout.read(NB)),A+i/FPS,i).tobytes())
p.kill();wr.stdin.close();wr.wait();END=n/FPS
# voz
b=C['salida'];subprocess.run(['ffmpeg','-v','error','-y','-i',C['audio'],'-ss',str(A),'-t',str(END),'-vn','-ac','1','-ar','48000',b+'.o.wav'],check=True)
subprocess.run([sys.executable,AQ+'/avion.py',b+'.o.wav',b+'.voz.wav'],check=True)
# título y subtítulos
w=json.load(open(C['palabras']));g=[];i=0
for s in C['subs']:
  k=len(s.split());assert [x[0].strip('.,').lower() for x in w[i:i+k]]==s.lower().split(),(s,w[i:i+k]);g.append((max(0,w[i][1]+C.get('desfase',0)-A),s));i+=k
assert i==len(w);g[0]=(0,g[0][1]);Y0=510;ys=1575 if V else Y0+930
ti=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(ti)
if not V:
  d.text((540,Y0-150),C['titulo'][0],'white',INT('Inter-Light',74),anchor='ms');d.text((540,Y0-62),C['titulo'][1],'white',INT('Inter-Bold',74),anchor='ms')
ti.save(b+'.tit.png');l=open(b+'.txt','w')
for k,(t,s) in enumerate(g):
  x=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(x)
  if V: d.text((542,ys+2),s,(0,0,0,130),INT('Inter-Medium',58),anchor='ms')
  d.text((540,ys),s,'white',INT('Inter-Medium',58),anchor='ms');x.save(f'{b}.s{k}.png');l.write(f"file '{os.path.abspath(b)}.s{k}.png'\nduration {(g[k+1][0] if k+1<len(g) else END)-t:.3f}\n")
l.write(f"file '{os.path.abspath(b)}.s{k}.png'\n");l.close()
v='scale=1080:1920:flags=bicubic:in_color_matrix=bt601:out_color_matrix=bt709,setsar=1' if V else f'crop=704:564:8:6,scale=1080:810:flags=bicubic:in_color_matrix=bt601:out_color_matrix=bt709,setsar=1,pad=1080:1920:0:{Y0}:black'
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i',b+'.tit.png','-f','concat','-safe','0','-i',b+'.txt','-i',b+'.voz.wav','-filter_complex',f'[0:v]{v}[b];[b][1]overlay[c];[2]fps=25[s];[c][s]overlay=eof_action=repeat,format=yuv420p[v];[3:a]afade=t=in:d=0.02,afade=t=out:st={END-.06:.2f}:d=0.06[a]','-map','[v]','-map','[a]','-t',str(END),'-r','25','-c:v','libx264','-preset','medium','-crf','18','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',b+'.mp4'],check=True)
print(b,n,END)
