# Voz «grabadora 2005»: python3 voz.py entrada.wav salida.wav <semitonos> [zumbido 0-1]
import sys,subprocess,numpy as np,soundfile as sf
from scipy import signal
src,out,st=sys.argv[1],sys.argv[2],float(sys.argv[3]);dr=float(sys.argv[4]) if len(sys.argv)>4 else 1
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ac','1','-ar','44100','-af',f'rubberband=pitch={2**(st/12)}:pitchq=quality:transients=smooth:window=short','/tmp/p.wav'],check=True)
a,sr=sf.read('/tmp/p.wav');n=len(a);t=np.arange(n)/sr
B=lambda k,f,x,o=4:signal.sosfilt(signal.butter(o,f,k,fs=sr,output='sos'),x)
a=B('high',230,a,4)
# compresor de micro barato (AGC): sube lo flojo, aplasta lo fuerte
e=np.sqrt(np.maximum(B('low',12,a**2,1),1e-9));g=np.minimum((0.12/np.maximum(e,.006))**.6,5);a=a*g
a/=np.percentile(abs(a),99.8)
a=np.tanh(1.7*a+.12)-np.tanh(.12)          # cápsula que satura
# caja de plástico: resonancias y corte
def pk(x,f,q,db):
  A=10**(db/40);w=2*np.pi*f/sr;al=np.sin(w)/2/q
  b=[1+al*A,-2*np.cos(w),1-al*A];c=[1+al/A,-2*np.cos(w),1-al/A];return signal.lfilter(b,c,x)
a=pk(a,430,1.1,-5);a=pk(a,1250,1.0,5);a=pk(a,2300,1.4,4)
a=B('low',4300,a,4)
a=np.round(a*400)/400                       # pocos bits, muy leve
rng=np.random.default_rng(5)
hs=B('band',[500,4200],rng.standard_normal(n),2);hs/=hs.std()
a/=a.std();v=a+.018*hs*(1+.3*np.sin(2*np.pi*.7*t))
# nota grave de fondo, sintetizada aquí (re)
d=sum(k*np.sin(2*np.pi*f*t+p)*(1+.35*np.sin(2*np.pi*r*t+p)) for f,k,p,r in [(36.7,.7,0,.11),(73.4,1,1,.17),(73.9,.6,2,.13),(110.1,.35,3,.19),(146.8,.45,.5,.23),(147.5,.25,4,.07)])
d/=d.std();fd=np.minimum(1,np.minimum(t/.8,(t[-1]-t)/.5+.02))
x=v+dr*.26*d*fd
x*=10**(-17/20)/x.std();x=np.clip(x,-.89,.89);sf.write(out,x,sr)
