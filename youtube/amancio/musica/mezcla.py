"""python3 mezcla.py <id> <salida.wav>: alarga una pista hasta 617 s (bucle en el compás), la nivela y la baja bajo la voz"""
import subprocess,numpy as np,librosa,sys,json,re
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;DUR=617.067
def load(f,ch=2):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-map','0:a:0','-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,ch).astype(np.float32)
def lufs(x):
    p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+)',p)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',p)[-1])
def env(x,win):   # rms suavizado en ventanas de 0,1 s
    h=SR//10;n=len(x)//h;e=np.sqrt((x[:n*h].mean(1).reshape(n,h)**2).mean(1)+1e-10);k=np.hanning(int(win*10)|1);k/=k.sum()
    return np.convolve(np.pad(e,(len(k)//2,)*2,'edge'),k,'valid'),h
def musica(i):
    x=load(f'{i}.mp3');e,h=env(x,6);db=20*np.log10(e/np.percentile(e,80))
    ok=np.where(db>-13)[0];s0,s1=ok[0]*h,ok[-1]*h
    y=librosa.resample(x.mean(1),orig_sr=SR,target_sr=22050);_,bt=librosa.beat.beat_track(y=y,sr=22050,units='time')
    C=librosa.feature.chroma_cens(y=y,sr=22050,hop_length=512);O=librosa.onset.onset_strength(y=y,sr=22050,hop_length=512);O=(O-O.mean())/O.std();M=librosa.power_to_db(librosa.feature.melspectrogram(y=y,sr=22050,hop_length=512,n_mels=40));fr=lambda t:int(t*22050/512);W=fr(8)
    # enlace: lo que suena justo antes de b tiene que parecerse a lo que sigue tras a (timbre, nivel y armonía) y caer en el mismo pulso del compás
    w=fr(5);bt=np.array([b for b in bt if s0/SR+6<=b<=s1/SR-9]);best=None
    for ia,a in enumerate(bt):
        for ib in range(ia+4,len(bt),4):
            b=bt[ib]
            if b-a<85:continue
            fa,fb=fr(a),fr(b)
            A1,B0,B1=M[:,fa:fa+w],M[:,fb-w:fb],M[:,fb:fb+W]
            if B1.shape[1]<W:continue
            tim=np.abs(A1.mean(1)-B0.mean(1)).mean();niv=abs(A1.mean()-B0.mean());cont=np.abs(M[:,fa:fa+W]-B1).mean()
            arm=(C[:,fa:fa+W]*C[:,fb:fb+W]).sum(0).mean();rit=(O[fa:fa+W]*O[fb:fb+W]).mean()
            v=2*arm+rit*.6-tim/2.5-niv/3-cont/12+(b-a)/400
            if best is None or v>best[0]:best=(v,a,b);inf=(tim,niv,arm)
    print('timbre/nivel/armonía',np.round(inf,2))
    v,a,b=best;a,b=int(a*SR),int(b*SR);X=int(3*SR);t=np.linspace(0,np.pi/2,X)[:,None];o=x[s0:b+X].copy()
    while len(o)<int((DUR+6)*SR):   # cruce de igual potencia de 3 s en el mismo punto del compás
        n=x[a:b+X].copy();o[-X:]=o[-X:]*np.cos(t)+n[:X]*np.sin(t);o=np.concatenate([o,n[X:]])
    o=o[:int(DUR*SR)]
    e,h=env(o,14);g=np.clip(np.median(e)/e,.5,2.6)**.8;G=np.interp(np.arange(len(o)),np.arange(len(g))*h+h/2,g);o=o*G[:,None].astype(np.float32)   # nivel parejo
    # hueco para la voz: menos medios (1-4 kHz) y sin graves profundos
    o=o-.42*sosfiltfilt(butter(2,[1000,4000],'band',fs=SR,output='sos'),o,axis=0).astype(np.float32)
    o=sosfilt(butter(2,55,'high',fs=SR,output='sos'),o,axis=0).astype(np.float32)
    f=int(1.2*SR);o[:f]*=np.linspace(0,1,f)[:,None]**1.2;f=int(5*SR);o[-f:]*=np.linspace(1,0,f)[:,None]**1.3
    print(i,'entra',round(s0/SR,1),'bucle',round(a/SR,1),round(b/SR,1),'encaje',round(float(v),2),'copias',round((DUR*SR)/(b-a),1),flush=True);return o
def mezcla(i,out,dif=21):
    v=load('../v/bruto.mov');v=v[:int(DUR*SR)];m=musica(i)[:len(v)];lv,pv=lufs(v);lm,_=lufs(m);m*=10**((lv-dif-lm)/20)
    e,h=env(v,.5);th=np.percentile(e,60);d=np.clip(e/th,0,1)**.5;k=np.hanning(9);k/=k.sum();d=np.convolve(np.pad(d,4,'edge'),k,'valid')
    D=10**((2.5-4*np.interp(np.arange(len(m)),np.arange(len(d))*h+h/2,d))/20);m*=D[:,None].astype(np.float32)   # respira en las pausas
    G=10**(-1.7/20);v=v*G;m=m*G   # todo baja 1,7 dB para que la suma no sature (YouTube la deja igual)
    s=v+m;pk=np.abs(s).max();print('voz',lv,pv,'pico mezcla',round(20*np.log10(pk),2),'mezcla',lufs(s),'música',lufs(m)[0],flush=True)
    for f,z in((out,s),(out.replace('.wav',' sola.wav'),m)):
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',f],input=z.astype(np.float32).tobytes(),check=True)
if __name__=='__main__':mezcla(int(sys.argv[1]),sys.argv[2])
