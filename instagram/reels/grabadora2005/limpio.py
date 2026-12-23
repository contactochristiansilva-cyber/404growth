# Reel 4:3 limpio: python3 limpio.py <config.py> [segundos para fotos fijas…]
# Plano fijo, sin cortes, zoom, fecha ni título. Solo el acabado de imagen (webcam | apagado | bn), la voz de avion.py
# (oscuro=0…2 baja la luz; con apagado, .9 si no se dice otra cosa) y los subtítulos: una palabra cada vez, pequeña, siempre en el mismo sitio a la izquierda. Tiempos del clip original.
import sys,os,json,subprocess,numpy as np,cv2,runpy
from PIL import Image,ImageDraw,ImageFont
C=runpy.run_path(sys.argv[1]);stills=[float(x) for x in sys.argv[2:]];AQ=os.path.dirname(os.path.abspath(__file__))
L=C['acabado'];SW,SH=C['medida'];A,B=C['tramo'];FPS=25;OW,OH,Y0=1080,810,555;x0,y0,cw,ch=C['recorte'];ARR=C.get('arranque',0);n=round((B-A)*FPS)+ARR   # arranque: fotogramas de entrada desde negro, antes de que hable (los 3 anteriores al corte, a cámara muy lenta)
f32=np.float32;rng=np.random.default_rng(5);PX,PY=144,C.get('py',.545);OSC=C.get('oscuro',.9 if L=='apagado' else 0.)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf',40)
W=json.load(open(os.path.join(os.path.dirname(sys.argv[1]),C['palabras'])))
fr=[]
for w,t in W: k=round((t-A)*FPS)+ARR;fr.append(max(0,k,fr[-1]+3 if fr else 0))      # cada palabra, 3 fotogramas como mínimo
def rot(w):                                                                       # letra apretada, como en la referencia
  im=Image.new('L',(OW,OH));d=ImageDraw.Draw(im);x=PX
  for a,b in zip(w,w[1:]+' '): d.text((x,OH*PY),a,255,F,anchor='ls');x+=F.getlength(a+b)-F.getlength(b)-1.5
  return np.asarray(im).astype(f32)/255
ROT={w:rot(w) for w,_ in W};SOM={w:cv2.GaussianBlur(m,(0,0),5) for w,m in ROT.items()}
def word(i):
  r=None
  for (w,_),k in zip(W,fr):
    if i>=k: r=w
  return r
xx,yy=np.meshgrid(np.linspace(-1,1,OW),np.linspace(-1,1,OH));xx,yy=xx.astype(f32),yy.astype(f32)
def lut(p): x,y=zip(*p);return np.interp(np.arange(256),x,y)
def curva(im,ps): return cv2.LUT(im,np.stack([np.clip(lut(p),0,255) for p in ps],-1).astype(np.uint8)[None])
def baja(im,w,h): return cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
def croma(im,fx,fy,dx):
  yc=cv2.cvtColor(im,cv2.COLOR_RGB2YCrCb);h,w=im.shape[:2];c=cv2.resize(baja(yc[...,1:],w//fx,h//fy),(w,h),interpolation=cv2.INTER_LINEAR);yc[...,1:]=np.roll(c,dx,1);return yc
RU=[cv2.GaussianBlur(rng.standard_normal((360,480)).astype(f32),(0,0),sigmaX=1.6,sigmaY=.5)*2 for _ in range(12)]
RC=[cv2.GaussianBlur(cv2.resize(rng.standard_normal((45,60,2)).astype(f32),(480,360),interpolation=cv2.INTER_CUBIC),(0,0),2) for _ in range(12)]
LI=[cv2.GaussianBlur(rng.standard_normal((360,1)).astype(f32),(1,3),0)*np.ones((1,480),f32) for _ in range(12)]
def webcam(im):       # captura 1: webcam barata, cálida, cara quemada, bordes con halo
  s=baja(im,480,360);s=curva(s,[[(0,0),(30,30),(80,90),(125,150),(150,178),(180,232),(215,255),(255,255)],[(0,2),(30,34),(80,84),(125,138),(150,166),(180,224),(215,252),(255,255)],[(0,0),(30,26),(80,62),(125,100),(150,130),(180,212),(215,250),(255,255)]])
  yc=croma(s,6,4,1).astype(f32);Y=yc[...,0];G1=cv2.GaussianBlur(Y,(0,0),1.3);Y=G1+1.7*(G1-cv2.GaussianBlur(G1,(0,0),2.2));return yc,Y,1.35,2.2,1.3,1.18
def apagado(im):      # captura 2: verdosa, apagada, blanda y con líneas finas
  s=baja(im,480,360);s=curva(s,[[(0,14),(30,32),(80,72),(140,134),(190,176),(230,200),(255,214)],[(0,20),(30,40),(80,80),(140,139),(190,166),(230,190),(255,210)],[(0,18),(30,36),(80,66),(140,116),(190,150),(230,176),(255,196)]])
  yc=croma(s,8,4,2).astype(f32);Y=cv2.GaussianBlur(yc[...,0],(0,0),1.25);Y=Y+1.5*(Y-cv2.GaussianBlur(Y,(0,0),2.4));return yc,Y,1.5,2.6,2.0,.92
def bn(im):           # captura 3: blanco y negro nítido, fondo oscuro; la luz sale de mezclar canales (piel sí, pared no), sin recortarle
  a=cv2.resize(im,(OW,OH),interpolation=cv2.INTER_AREA).astype(f32);l=a@f32([.36,.54,.10])
  q=baja(a.astype(np.uint8),OW//4,OH//4).astype(f32);c=cv2.GaussianBlur(q[...,0]-.5*q[...,1]-.5*q[...,2],(0,0),1.5)
  m=np.clip((c-14)/22,0,1);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));m=cv2.resize(cv2.GaussianBlur(m,(0,0),3.2),(OW,OH),interpolation=cv2.INTER_LINEAR)
  foco=np.exp(-((xx/.55)**2+((yy-.25)/1.0)**2));g=l*C.get('gana',1.)*(.30+.24*foco+.34*m)          # base oscura + luz sobre él + piel
  g*=1-.30*np.clip((xx-.02)/.16,0,1)*np.clip(m*1.2,0,1)                                              # luz de lado: un lado de la cara en sombra
  g=np.interp(np.clip(g,0,255),[0,6,20,45,80,115,150,200,255],[0,2,16,43,84,136,186,232,250]).astype(f32);g=g+.9*(g-cv2.GaussianBlur(g,(0,0),1.4))+.25*(g-cv2.GaussianBlur(g,(0,0),14))
  return np.stack([g,g*.975,g*1.0],-1)
FI,FO=C.get('fundido',([],[]));LUZ={**{k:g for k,g in enumerate(FI)},**{n-len(FO)+k:g for k,g in enumerate(FO)}}   # fundidos que ya trae el clip (luz de cada fotograma): se respetan, también la palabra
def frame(im,i):
  g=LUZ.get(i,1.);im=cv2.convertScaleAbs(im,alpha=1/g) if .1<g<1 and i>=ARR else im
  im=cv2.warpAffine(im,f32([[1,0,-x0],[0,1,-y0]]),(cw,ch),flags=cv2.INTER_NEAREST)
  if L=='bn': o=bn(im)
  else:
    yc,Y,ru,rc,li,sat=(webcam if L=='webcam' else apagado)(im);j=(i*5+1)%12
    yc[...,0]=Y+RU[j]*ru+LI[(i//2)%12]*li;q=np.clip((cv2.GaussianBlur(yc[...,0],(0,0),2)-150)/80,0,1)[...,None]*(1. if L=='webcam' else .25);cr=yc[...,1:]-128;k=17. if L=='webcam' else 40.;r=np.maximum(cr[...,0],.01);r=k*np.tanh(r/k)/r;cr*=np.stack([r,r**1.15],-1);yc[...,1:]=128+cr*sat*(1-.80*q)+q*f32([0,1])*(L=='webcam')+RC[(i//3*5)%12]*rc
    o=cv2.cvtColor(np.clip(yc,0,255).astype(np.uint8),cv2.COLOR_YCrCb2RGB);o=cv2.resize(o,(OW,OH),interpolation=cv2.INTER_CUBIC).astype(f32)
    o*=(1-(.20 if L=='webcam' else .26)*np.clip(xx**2*.7+yy**2*.5,0,1.2))[...,None]
  if CARA: o=CARA.st(o,i)
  if OSC: o=255*np.power(np.clip(o,0,255)/255,1+.55*OSC)*(1-.24*OSC)*(1-.22*OSC*np.clip(xx**2*.8+yy**2*.6,0,1.2))[...,None]   # menos luz: antes de la palabra, que se queda igual de blanca
  w=word(i)
  if w: o=o*(1-(.12 if L=='bn' else .42)*SOM[w][...,None]);m=ROT[w][...,None];o=o*(1-m)+250*m
  o=o*g
  z=np.zeros((1920,1080,3),np.uint8);z[Y0:Y0+OH]=np.clip(o,0,255);return z
CARA=None
if C.get('cara'):                                                                 # cara tapada (cara.py); la voz mueve algunos efectos
  from cara import Cara
  v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',C['audio'],'-ss',str(A),'-t',str(n/FPS),'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,f32);v=np.pad(v,(0,max(0,n*1920-len(v))))[:n*1920].reshape(n,1920)
  e=np.sqrt((v**2).mean(1));e=np.clip(e/np.percentile(e,92),0,1);e=np.convolve(np.pad(e,1,'edge'),[.25,.5,.25],'valid').astype(f32);CARA=Cara(C['cara'],C['pista'],round(A*FPS),n,C['recorte'],e,OW,OH)
def rd(a,d): return subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-i',C['video'],'-t',str(d),'-vf','format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
NB=SW*SH*3;leer=lambda p:np.frombuffer(p.stdout.read(NB),np.uint8).reshape(SH,SW,3);b=C['salida']
if stills:
  for t in stills: cv2.imwrite(f'{b}_{t}.png',frame(leer(rd(t,.04)),round((t-A)*FPS))[...,::-1])
  sys.exit()
END=n/FPS;subprocess.run(['ffmpeg','-v','error','-y','-i',C['audio'],'-ss',str(A),'-t',str(END),'-ac','1','-ar','48000',b+'.o.wav'],check=True)
if ARR:
  import soundfile as sf
  v,_=sf.read(C['audio']);k=int((A-C.get('antes',0))*48000);v=v[k:round(B*48000)].copy();v[:240]*=np.linspace(0,1,240);sf.write(b+'.o.wav',np.concatenate([np.zeros(round(ARR/FPS*48000)-(round(A*48000)-k)),v]),48000)
subprocess.run([sys.executable,AQ+'/avion.py',b+'.o.wav',b+'.voz.wav',str(C.get('distorsion',1))],check=True)
wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','25','-i','-','-i',b+'.voz.wav','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p','-af',f'afade=t=in:d=0.02,afade=t=out:st={END-.06:.2f}:d=0.06','-c:v','libx264','-preset','medium','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',b+'.mp4'],stdin=subprocess.PIPE)
if ARR:
  p=rd(A-3/FPS,.3);E=[leer(p).copy() for _ in range(4)];p.kill();dis=cv2.DISOpticalFlow_create(1);Q=[cv2.cvtColor(e,cv2.COLOR_RGB2GRAY) for e in E]
  FL=[(dis.calc(a,b,None),dis.calc(b,a,None)) for a,b in zip(Q,Q[1:])];gx,gy=np.meshgrid(np.arange(SW,dtype=f32),np.arange(SH,dtype=f32))
  for i in range(ARR):
    q=3*np.exp(-(ARR-i)/3);j=min(int(q),2);u=float(q-j);f1,f2=FL[j]                    # casi quieto al principio y a velocidad real al llegar al corte
    a=cv2.remap(E[j],gx-u*f1[...,0],gy-u*f1[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);b2=cv2.remap(E[j+1],gx-(1-u)*f2[...,0],gy-(1-u)*f2[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    wr.stdin.write(frame(cv2.addWeighted(a,1-u,b2,u,0),i).tobytes())
p=rd(A,B-A+.2)
for i in range(ARR,n): wr.stdin.write(frame(leer(p),i).tobytes())
p.kill();wr.stdin.close();wr.wait();print(b,n,END,[(w,k,k2-k) for (w,_),k,k2 in zip(W,fr,fr[1:]+[n])])
