# Voz por la megafonía del avión, con su tono natural: python3 avion.py entrada.wav salida.wav
# PREDETERMINADA (Chris, 23/12/2026): no cambiar los valores. Tercer argumento opcional: distorsión de 0 a 1 (1 = la de siempre).
import sys,numpy as np,soundfile as sf
from scipy import signal
D=float(sys.argv[3]) if len(sys.argv)>3 else 1.;M=lambda a,b:a+(b-a)*D   # de limpia (a) a la de siempre (b)
a,sr=sf.read(sys.argv[1]);a=a if a.ndim==1 else a.mean(1);n=len(a);rng=np.random.default_rng(4)
def B(k,f,x,o=4): return signal.sosfilt(signal.butter(o,f,k,fs=sr,output='sos'),x)
def pk(x,f,q,db):
  A=10**(db/40);w=2*np.pi*f/sr;al=np.sin(w)/2/q
  return signal.lfilter([1+al*A,-2*np.cos(w),1-al*A],[1+al/A,-2*np.cos(w),1-al/A],x)
x=B('high',380,a,4)                                   # el micro de mano no recoge graves
e=np.sqrt(np.maximum(B('low',14,x**2,1),1e-10));p=np.percentile(e,90)
x=x/p*np.minimum((1/np.maximum(e/p,.05))**M(.45,.65),4)      # compresor fuerte: todo al mismo nivel
x=pk(x,1100,1.1,M(2,4));x=pk(x,1900,1.6,M(3,6));x=pk(x,2900,2.2,M(2,4)) # altavoz pequeño, nasal
x/=np.percentile(abs(x),99.5)
u=signal.resample_poly(x,4,1);u=np.tanh(M(.5,2.1)*u);x=signal.resample_poly(u,1,4)[:n]  # saturación limpia
x=B('high',M(320,420),x,4);x=B('low',M(4400,3300),x,6)
# varios altavoces a lo largo de la cabina: ecos muy cortos
y=x.copy()
for ms,g in [(9,.34),(17,.26),(26,.18),(38,.12),(55,.07)]:
  d=int(sr*ms/1000);y[d:]+=M(.4,1)*g*B('low',2400,x,2)[:-d]
y/=y.std()
c=np.cumsum(rng.standard_normal(n));c=B('band',[90,700],c,2);c/=c.std()             # aire de cabina, muy bajo
h=B('band',[500,3000],rng.standard_normal(n),2);h/=h.std()
y=y+.030*c+.014*h
y*=10**(M(-17.5,-15.5)/20)/y.std();pkv=.89;y=np.tanh(y/pkv)*pkv;sf.write(sys.argv[2],y,sr)
