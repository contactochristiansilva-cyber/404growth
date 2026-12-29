import numpy as np,soundfile as sf,subprocess,json
import montar4 as M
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
T={n:(x,y) for n,x,y in M.CUT}; VA=M.VA
for n,lev,ss in(('M1',-40,.3),('LY',-40,.3),('A1',-31,.25),('B1',-32,.4),('A5',-31,.45),('B5',-30,1.1)):
    if n in T: dieg(n,ss,1,T[n][0],T[n][1],lev)
t=lambda d:np.arange(int(d*SR))/SR
def boom(d=1.1,f0=78,f1=36): x=t(d); f=f1+(f0-f1)*np.exp(-x*9); y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*4.2); return np.stack([y,y],1)
def bell(d=1.8,f=1318.5): x=t(d); y=sum(a*np.sin(2*np.pi*f*k*x)*np.exp(-x*q) for a,k,q in((1,1,2.6),(.45,2.0,4),(.22,2.98,6),(.12,4.1,9))); return np.stack([y,y],1)/1.8
def key(): x=t(.03); r=np.random.default_rng(3).normal(0,1,len(x)); y=sosfiltfilt(butter(2,[1500,6000],'band',fs=SR,output='sos'),r)*np.exp(-x*190); return np.stack([y,y],1)
def glass(f=3100): x=t(.5); y=(np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*1.51*x)+.3*np.sin(2*np.pi*f*2.3*x))*np.exp(-x*15); return np.stack([y,y],1)/1.9
put(boom(1.4),0.02,db(-16))
for k in('B1','B2','B3','B4','B5'): put(boom(.9,66,34),T[k][0]-.01,db(-19),.012)
put(boom(1.6),M.EC-.3,db(-16))
k0=M.MARK['W'][2]
for i in range(7): put(key(),k0+.06+.135*i,db(-25),.0005,.005)
subprocess.run(f'ffmpeg -v error -y -i v4/voz{VA}.wav -af "highpass=f=75,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=3dB,equalizer=f=3200:t=q:w=1:g=1.5" -ar {SR} -ac 2 /tmp/v.wav',shell=True,check=True); v=sf.read('/tmp/v.wav')[0][:N]; v=np.pad(v,((0,N-len(v)),(0,0)))
act=np.abs(v[:,0]); sp=v[act>.02]; v*=db(-17)/rms(sp)
mu=rd({'A':'v3/mus0.mp3','B':'v3/mus1.mp3'}[VA])[:N]; mu=mu*db(-27)/rms(mu[int(8*SR):])
# la música baja un poco con la voz y respira en los huecos
e=np.convolve((act>.015).astype(float),np.ones(int(.25*SR))/int(.25*SR),'same')
duck=np.interp(np.clip(e*3,0,1),[0,1],[db(4),1.0]); duck=np.convolve(duck,np.ones(int(.12*SR))/int(.12*SR),'same')[:N,None]
mu*=duck; f=int(1.6*SR); mu[-f:]*=np.linspace(1,0,f)[:,None]**1.3
sf.write(f'v4/raw{VA}.wav',v+mu+fx,SR,subtype='FLOAT')
subprocess.run(f'ffmpeg -v error -y -i v4/raw{VA}.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" v4/mix{VA}.wav',shell=True,check=True)
print(subprocess.run(f'ffmpeg -nostats -hide_banner -i v4/mix{VA}.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"',shell=True,capture_output=True,text=True).stdout)
