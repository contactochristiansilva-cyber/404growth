import numpy as np,soundfile as sf,subprocess,json
import montar as M
from scipy.signal import butter,sosfiltfilt
SR=48000; N=int(M.END*SR)
def rd(f):
    subprocess.run(f'ffmpeg -v error -y -i "{f}" -vn -ac 2 -ar {SR} /tmp/x.wav',shell=True,check=True); return sf.read('/tmp/x.wav')[0]
db=lambda x:10**(x/20); rms=lambda x:np.sqrt((x**2).mean()+1e-12)
fx=np.zeros((N,2))
def put(x,at,g,fi=.02,fo=.08):
    x=x.copy(); a,b=int(fi*SR),int(fo*SR); x[:a]*=np.linspace(0,1,a)[:,None]; x[-b:]*=np.linspace(1,0,b)[:,None]; j=int(at*SR); x=x[:N-j]; fx[j:j+len(x)]+=x*g
def dieg(n,ss,sp,at,end,lev):
    x=rd(f'vid/{n}_o.mp4'); s=x[int(ss*SR):int((ss+(end-at)+.1)*SR)]; put(s,at,db(lev)/rms(s),.03,.12)
P=M.P;h=M.h
dieg('M1',.3,1,0,M.b(3),-40); dieg('LY',.3,1,M.b(5),M.b(8),-40)
dieg('A1',.25,1,M.b(8),M.b(10),-29); dieg('B1',.4,1,M.b(10),M.b(12),-30)
dieg('A5',.55,1,P[3],P[3]+h,-28); dieg('B5',1.2,1,P[3]+h,P[3]+2*h,-27); dieg('E',.15,1,M.E+.2,M.E+4.6,-34)
t=lambda d:np.arange(int(d*SR))/SR
def boom(d=1.1,f0=78,f1=36): x=t(d); f=f1+(f0-f1)*np.exp(-x*9); y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*4.2); return np.stack([y,y],1)
def bell(d=1.8,f=1318.5): x=t(d); y=sum(a*np.sin(2*np.pi*f*k*x)*np.exp(-x*q) for a,k,q in((1,1,2.6),(.45,2.0,4),(.22,2.98,6),(.12,4.1,9))); return np.stack([y,y],1)/1.8
def key(): x=t(.03); r=np.random.default_rng(3).normal(0,1,len(x)); y=sosfiltfilt(butter(2,[1500,6000],'band',fs=SR,output='sos'),r)*np.exp(-x*190); return np.stack([y,y],1)
def glass(f=3100): x=t(.5); y=(np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*1.51*x)+.3*np.sin(2*np.pi*f*2.3*x))*np.exp(-x*15); return np.stack([y,y],1)/1.9
put(boom(1.4),0.02,db(-13)); put(bell(),M.E+.03,db(-25)); put(bell(1.4),0.03,db(-31))
for k,at in enumerate((M.b(10),*(p+h for p in P))): put(boom(.8),at-.01,db(-15)); put(glass(2900+130*k),at,db(-31))
put(boom(1.6),M.EC-.3,db(-12))
for i in range(7): put(key(),M.Wb+2.62+.135*i,db(-20),.0005,.005)
v,s0=sf.read('vo/mix.wav'); subprocess.run(f'ffmpeg -v error -y -i vo/mix.wav -af "highpass=f=75,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=3dB,equalizer=f=3200:t=q:w=1:g=1.5" -ar {SR} -ac 2 /tmp/v.wav',shell=True,check=True); v=sf.read('/tmp/v.wav')[0][:N]; v=np.pad(v,((0,N-len(v)),(0,0)))
act=np.abs(v[:,0]); sp=v[act>.02]; v*=db(-17)/rms(sp)
mu=rd('aud/mus0.mp3')[:N]; mu=mu*db(-27)/rms(mu[int(8*SR):])
# la música baja un poco con la voz y respira en los huecos
e=np.convolve((act>.015).astype(float),np.ones(int(.25*SR))/int(.25*SR),'same')
duck=np.interp(np.clip(e*3,0,1),[0,1],[db(5),1.0]); duck=np.convolve(duck,np.ones(int(.12*SR))/int(.12*SR),'same')[:N,None]
mu*=duck; f=int(1.6*SR); mu[-f:]*=np.linspace(1,0,f)[:,None]**1.3
sf.write('mix_raw.wav',v+mu+fx,SR,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i mix_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" mix.wav',shell=True,check=True)
print(subprocess.run('ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:"',shell=True,capture_output=True,text=True).stdout)
