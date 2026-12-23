"""Mezcla: la voz manda. Música 24 LU por debajo (y se aparta más cuando habla), campana real y un clic."""
import json,subprocess,re,numpy as np,sys
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
SR=48000;V=json.load(open('voz.json'));DUR=46.0;N=int(DUR*SR);W=lambda s,w:next(x[1] for x in V['s'][s]['w'] if x[0]==w)
def load(f,ch=2,a=()):return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).astype(np.float64)
def lufs(x):
    p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+)',p)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',p)[-1])
def pitch(x,r):n=int(len(x)/r);t=np.arange(n)*r;return np.stack([np.interp(t,np.arange(len(x)),x[:,c]) for c in range(x.shape[1])],1)
rng=np.random.default_rng(4);n=int(1.5*SR);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.32)[:,None];ir=sosfilt(butter(2,[250,5200],'band',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
room=lambda x,k:np.pad(x,((0,n),(0,0)))+k*np.stack([fftconvolve(x[:,c],ir[:,c]) for c in range(2)],1)[:len(x)+n]if 0 else np.pad(x,((0,n),(0,0)))+k*np.pad(np.stack([fftconvolve(x[:,c],ir[:,c]) for c in range(2)],1),((0,1),(0,0)))[:len(x)+n]
def fin(x,p):x=x[int(np.argmax(np.abs(x).max(1)>.02)):];return x/np.abs(x).max()*p
A=load('snd/586.mp3');B=load('snd/931.mp3')
big=fin(room(pitch(A,.66),.5),1);door=fin(room(pitch(B,.8),.35),1);ding=fin(room(pitch(B,1.0),.3),1);sw=fin(load('snd/2585.mp3')[:int(.25*SR)],1)
for q in(big,door,ding):q[:]=q-.35*sosfilt(butter(2,5200,'high',fs=SR,output='sos'),q,axis=0)
S=np.zeros((N,2))
def put(x,t,g,cut=None):
    i=int(t*SR);x=x.copy()
    if cut:c=int((cut-t)*SR);f=int(.05*SR);x=x[:c+f];x[-f:]*=np.linspace(1,0,f)[:,None]
    x=x[:N-i];S[i:i+len(x)]+=x*g
OFF=W(2,'apagarla')+.17   # la palanca llega abajo
put(big,.05,.5);put(big,1.42,.16)
t=V['s'][2]['t0'];k=0
while t<OFF-.1:put(big,t,.05+.085*min(1,k/9),OFF);t+=max(.17,.46-.034*k);k+=1
put(sw,OFF-.02,.34)
P=W(4,'puerta')-.1;[put(door,P+a,g) for a,g in((0,.26),(.33,.15),(.62,.08))]
put(ding,W(7,'online')+.55,.17);put(ding,V['s'][8]['t0']-.16+.38,.17);put(ding,V['s'][9]['t0']-.16+.36,.17);put(ding,V['s'][10]['t0']-.16+.4,.17)
e=V['s'][13]['t1'];[put(door,e+.18+a,g) for a,g in((0,.24),(.34,.13))]
v=load('voz.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];lv,_=lufs(v)
m0=float(sys.argv[2]) if len(sys.argv)>2 else 12.;m=load(sys.argv[1] if len(sys.argv)>1 else '../amancio/mus/582.mp3',a=('-ss',str(m0)))[:N]
m=m-.5*sosfiltfilt(butter(2,[900,4200],'band',fs=SR,output='sos'),m,axis=0);m=sosfilt(butter(2,60,'high',fs=SR,output='sos'),m,axis=0);m=sosfilt(butter(1,9000,fs=SR,output='sos'),m,axis=0)
h=480;E=np.sqrt((v[:len(v)//h*h].mean(1).reshape(-1,h)**2).mean(1));act=(E>np.percentile(E,90)*.08).astype(float);kk=np.hanning(61);kk/=kk.sum();act=np.convolve(np.pad(act,30,'edge'),kk,'valid');act=np.interp(np.arange(N),np.arange(len(act))*h,act)
tt=np.arange(N)/SR;au=np.interp(tt,[0,1.2,OFF-.03,OFF,V['s'][3]['t0']-.35,V['s'][3]['t0']+1.6,W(6,'calla')-.2,W(6,'calla')+.25,V['s'][7]['t0']+.2,V['s'][7]['t0']+1.8,DUR-2.2,DUR-.1],[0,1,1,0,0,1,1,.12,.12,1,1,0])
lm,_=lufs(m);m=m*10**((lv-23-lm)/20)*(10**((4*(1-act))/20)*au)[:,None]
voz=v;mix=voz+m+S*10**((lv+16)/20)
G=10**((-14-lufs(mix)[0])/20);mix*=G
import subprocess as sp
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=0.84:level=0:attack=2:release=60','-c:a','pcm_s24le','mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le','sin_musica.wav'],input=((voz+S*10**((lv+16)/20))*G*.8).astype(np.float32).tobytes(),check=True)
r=lambda x,a:20*np.log10(np.sqrt((x[a].mean(1)**2).mean())+1e-9);H=act>.9
print('mezcla',lufs(load('mix.wav')),'voz-música (hablando)',round(r(v,H)-r(m,H),1),'dB · voz-efectos',round(r(v,H)-r(S*10**((lv+16)/20),H),1),'dB')
for i,s in enumerate(V['s']):
    a=slice(int(s['t0']*SR),int(s['t1']*SR));print(i+1,'voz−(música+efectos)',round(r(v,a)-r(m+S*10**((lv+16)/20),a),1))
