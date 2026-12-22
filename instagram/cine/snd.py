import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;D=13.0;n=int(sr*D);t=np.arange(n)/sr;g=np.random.default_rng(3)
A,B=3.75,8.6
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x);lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=sr,output='sos'),x);hp=lambda x,f,o=2:sosfilt(butter(o,f,'high',fs=sr,output='sos'),x)
def ir(T,f,seed):
    q=np.random.default_rng(seed);m=int(sr*T);x=q.normal(size=m)*np.exp(-np.arange(m)/sr*6.9/T);x=lp(hp(x,150),f);return x/np.sqrt((x**2).sum())
def rev(x,T=1.8,f=4500):return np.stack([fftconvolve(x,ir(T,f,s))[:n] for s in(1,2)])
st=lambda x,p=0:np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)])*1.0
def rain():
    o=[]
    for s in(0,1):
        w=g.normal(size=n);X=np.fft.rfft(w);f=np.fft.rfftfreq(n,1/sr);X/=np.maximum(f,60)**.42;x=np.fft.irfft(X,n);x=hp(lp(x/x.std(),9000),350)*.05
        d=np.zeros(n);k=g.integers(0,n-900,int(D*70))
        for i in k:
            fr=g.uniform(1100,4200);m=int(sr*g.uniform(.006,.016));d[i:i+m]+=g.uniform(.1,1)**3*np.sin(2*np.pi*fr*np.arange(m)/sr*(1+np.arange(m)/m*.25))*np.exp(-np.arange(m)/m*5)
        o.append(x+d*.085)
    return np.stack(o)
R=rain();ins=lp(R,480,3)*1.9
sm=lambda a,b:np.clip((t-a)/(b-a),0,1)
inB=sm(A-.02,A+.02)*(1-sm(B-.02,B+.02));mix=R*(1-inB)*.95+ins*inB
def add(x,at,gain=1,pan=0,wet=.25,T=1.6):
    global mix
    b=np.zeros(n);i=int(at*sr);m=min(len(x),n-i);b[i:i+m]=x[:m]*gain;mix=mix+st(b,pan)+rev(b,T)*wet
# persiana: cada lama es un golpe corto con resonancias de chapa
def clack(seed,m=.07):
    q=np.random.default_rng(seed);k=int(sr*m);e=np.exp(-np.arange(k)/sr*70);x=q.normal(size=k)*e;y=sum(a*bp(x,f*.94,f*1.06) for f,a in((410,1.6),(870,1.2),(1530,.8),(2650,.45)));return y/np.abs(y).max()
T0,T1=.25,2.45
for i in range(20):
    u=(i+.5)/20;x=.25+(2.2)*(0.5-np.sin(np.arcsin(1-2*u)/3));add(clack(i,.08),x,.055+.02*g.random(),-.25,.3)
rum=lp(bp(g.normal(size=int(2.25*sr)),90,900),700);rum*=np.sin(np.linspace(0,np.pi,len(rum)))**.6;add(rum/rum.std(),.23,.018,-.2,.3)
def thud(f0,m=.7):
    k=int(sr*m);tt=np.arange(k)/sr;return np.sin(2*np.pi*(f0*tt+f0*.25*(1-np.exp(-tt*18))/18*3))*np.exp(-tt*7.5)+lp(np.random.default_rng(9).normal(size=k),350)*np.exp(-tt*30)*.9
add(thud(52),2.6,.42,-.15,.35,2.2);add(clack(77,.2),2.6,.2,-.2,.5,2.0)
hum=(np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t)+.25*np.sin(2*np.pi*300*t))*(t<2.95);add(lp(hum,900),0,.006,.1,.0);add(clack(5,.03),2.96,.1,.1,.2)
# móvil vibrando sobre madera
def buzz(d):
    k=int(sr*d);tt=np.arange(k)/sr;x=np.sign(np.sin(2*np.pi*158*tt))*.5+np.sin(2*np.pi*158*tt);x=bp(x,120,1400);e=np.minimum(1,np.minimum(tt/.02,(d-tt)/.04));return x*e
for s in(1.0,1.24,2.75,2.99):add(buzz(.17),A+s,.085,0,.18,.7)
# notas graves de fondo y tres notas blandas
pad=sum(a*np.sin(2*np.pi*f*t+p) for f,a,p in((36.7,1,0),(55,.7,1),(55.3,.6,2),(73.4,.5,.4),(110.2,.22,2.2),(130.8,.13,1.1)))
env=.35+.65*sm(0,5);env*=1+.25*np.sin(2*np.pi*t*.11);env*=1-sm(12.2,13);mix=mix+st(lp(pad*env,420)*.03)+rev(lp(pad*env,300)*.012,2.5,1200)
def note(f):
    k=int(sr*3.2);tt=np.arange(k)/sr;return sum(a*np.sin(2*np.pi*f*h*tt)*np.exp(-tt*(1.1+h*.9)) for h,a in((1,1),(2,.32),(3,.1),(4,.05)))*np.minimum(1,tt/.012)
for at,f,a in((A+1.02,440,.05),(A+1.02,293.7,.045),(A+2.78,349.2,.055),(A+2.78,220,.05),(B+1.72,261.6,.05),(B+1.72,174.6,.055),(B+2.25,293.7,.05),(B+2.25,146.8,.06)):add(note(f),at,a,0,.9,3)
# pasos en mojado
w0=B+1.55
for j in range(5):
    at=w0+(np.pi*(j+.5))/5.6
    if at<12.7:
        k=int(sr*.16);x=bp(np.random.default_rng(40+j).normal(size=k),500,3800)*np.exp(-np.arange(k)/sr*32);add(x/np.abs(x).max(),at,.05*(1-.09*j),.1+.05*j,.4);add(thud(95,.12),at,.05*(1-.09*j),.1,.2)
mix*=np.minimum(1,t/.25)*(1-sm(12.55,12.98));mix=np.tanh(mix*1.5)/1.5;mix*=.8/np.abs(mix).max()
import soundfile as sf;sf.write('snd.wav',mix.T,sr,subtype='PCM_24')
