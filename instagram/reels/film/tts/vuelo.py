"""Locución castellana del arranque: varias tomas por frase, se elige la que se transcribe bien y con más expresión; las dos voces comparten tiempos."""
import numpy as np,json,soundfile as sf,librosa,re,sys
from scipy.signal import butter,sosfilt,fftconvolve
from pip_es import Piper
import sherpa_onnx as s
d='/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
R=s.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=2,model_type='nemo_transducer')
def asr(a,sr):
    q=R.create_stream();q.accept_waveform(16000,librosa.resample(a,orig_sr=sr,target_sr=16000));R.decode_stream(q);r=q.result;w=[]
    for t,b in zip(r.tokens,r.timestamps):
        if t.startswith((' ','▁')) or not w:w.append([t.replace('▁',' ').strip(),float(b)])
        else:w[-1][0]+=t
    return r.text,w
N=lambda t:re.sub(r'[^a-záéíóúñü ]','',t.lower()).split()
S=[('Cada vez que vendían un libro, aquí sonaba una campana.',3.05,.18),('A las pocas semanas, sonaba tanto...',2.0,.12),('¡que tuvieron que apagarla!',1.35,.62),('Esto... era Amazon.',1.25,.55),('¿Y la campana de tu tienda?',1.45,.22),('Solo suena si alguien abre la puerta.',1.95,.35),('Vamos a hacer que suene, en toda España.',2.3,.9)]
def trim(a,sr):
    e=np.convolve(np.abs(a),np.ones(200)/200,'same');i=np.where(e>.012*e.max()/.5)[0];return a[max(0,i[0]-200):i[-1]+900]
def expr(a,sr):
    f,_,_=librosa.pyin(librosa.resample(a,orig_sr=sr,target_sr=16000),fmin=60,fmax=350,sr=16000,frame_length=1024);f=f[~np.isnan(f)];return 12*np.log2(np.percentile(f,95)/np.percentile(f,5)) if len(f)>5 else 0
def make(n,out):
    P=Piper(n);T=.12;o=np.zeros(int(17*48000));meta=[]
    for t,D,gap in S:
        best=None;ls=.9
        for k in range(9):
            a,sr=P(t,ls=ls,ns=.75,nw=.8);a=trim(a,sr);L=len(a)/sr;ls=float(np.clip(ls*D/L,.62,1.15));x,w=asr(a,sr);ok=N(x)==N(t);v=(0 if ok else -50)-30*abs(L-D)+min(14,expr(a,sr))*.6
            if best is None or v>best[0]:best=(v,a,x,w,ok,L)
        v,a,x,w,ok,L=best;print(n,ok,round(L,2),D,x)
        if abs(L-D)>.02:a=librosa.effects.time_stretch(a,rate=L/D) if abs(L/D-1)<.12 else a
        a=librosa.resample(a,orig_sr=sr,target_sr=48000);i=int(T*48000);o[i:i+len(a)]+=a*.3/np.sqrt((a**2).mean()+1e-9)*.35
        k=(len(a)/48000)/L;W=[y for y in N(t)];meta.append(dict(t0=T,t1=T+len(a)/48000,txt=t,w=[[W[j] if j<len(W) else z[0],T+z[1]*k] for j,z in enumerate(w)]));T+=max(D,len(a)/48000)+gap
    o=o[:int((T+.1)*48000)];b=lambda x,f,t:sosfilt(butter(2,f,t,fs=48000,output='sos'),x)
    o=b(o,75,'high');o=o+.35*b(o,[90,190],'band')-.25*b(o,[320,650],'band')+.35*b(o,[2600,5200],'band')
    e=np.sqrt(sosfilt(butter(1,18,fs=48000,output='sos'),o**2).clip(1e-9));g=np.minimum(1,(e/.07)**-.45);o=o*g
    rng=np.random.default_rng(1);m=int(.16*48000);ir=rng.normal(size=m)*np.exp(-np.arange(m)/48000/.03);ir=b(ir,[300,6000],'band');ir/=np.sqrt((ir**2).sum());o=o+.09*fftconvolve(o,ir)[:len(o)]
    o*=.85/np.abs(o).max();sf.write(out+'.wav',o,48000);json.dump(dict(dur=T,s=meta),open(out+'.json','w'),ensure_ascii=False,indent=0);print(out,round(T,2))
make('miro-high','vA');make('davefx-medium','vB')
