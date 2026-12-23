"""Pone música de fondo a un reel ya hecho, sin volver a codificar la imagen.
python3 musica.py <reel.mp4> <pista.mp3> <salida.mp4> [LU por debajo de la voz, 18] [segundo de la pista donde empieza] [segundos de entrada de la música, 0.12]
La voz sale de <reel>.voz.wav si está al lado (sin pérdida). Sin segundo, elige el tramo más estable y lo cuadra con un ataque."""
import sys,os,re,subprocess,numpy as np,librosa
from scipy.signal import butter,sosfiltfilt
v,p,out=sys.argv[1:4];dif=float(sys.argv[4]) if len(sys.argv)>4 else 18.;SR=48000
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-map','0:a:0','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
def med(x):
  t=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
  return float(re.findall(r'I:\s+(-?[\d.]+)',t)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',t)[-1])
w=v[:-4]+'.voz.wav';dur=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout);n=round(dur*SR)
def ajusta(x): return np.pad(x,((0,max(0,n-len(x))),(0,0)))[:n]
a=ajusta(load(w if os.path.exists(w) else v));m=load(p)
if len(sys.argv)>5: s=float(sys.argv[5])
else:
  h=SR//4;e=20*np.log10(np.sqrt((m[:len(m)//h*h].mean(1).reshape(-1,h)**2).mean(1))+1e-6);k=int(dur*4)+1;ref=np.percentile(e,70)
  c=[(np.abs(e[i:i+k]-ref).mean()+e[i:i+k].std(),i/4) for i in range(int(len(e)*.12),len(e)-k-8)];s=min(c)[1]
  o=librosa.onset.onset_detect(y=librosa.resample(m[int(max(0,s-1)*SR):int((s+3)*SR)].mean(1),orig_sr=SR,target_sr=22050),sr=22050,units='time',backtrack=True)
  if len(o): s=max(0,s-1)+float(min(o,key=lambda t:abs(t-1)))-.04
if s+dur+.1>len(m)/SR: sys.exit('la pista se acaba antes que el reel: elige otro segundo')
m=m[int(s*SR):int(s*SR)+n];m=m-.3*sosfiltfilt(butter(2,[1000,3500],'band',fs=SR,output='sos'),m,axis=0).astype(np.float32)      # hueco para la voz
f=int((float(sys.argv[6]) if len(sys.argv)>6 else .12)*SR);m[:f]*=np.linspace(0,1,f)[:,None];f=int(.7*SR);m[-f:]*=np.linspace(1,0,f)[:,None]**1.3
f=int(.02*SR);a[:f]*=np.linspace(0,1,f)[:,None];f=int(.06*SR);a[-f:]*=np.linspace(1,0,f)[:,None]
lv=med(a)[0];m*=10**((lv-dif-med(m)[0])/20);x=a+m;pk=np.abs(x).max();g=min(1,10**(-1.5/20)/pk);x*=g
subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out],input=x.astype(np.float32).tobytes(),check=True)
print(os.path.basename(out),'desde',round(s,2),'voz',lv,'música',med(m)[0],'mezcla',med(x))
