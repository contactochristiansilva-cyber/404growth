import numpy as np,soundfile as sf,sherpa_onnx,json,sys
from scipy.signal import resample_poly
from g import say,T
SR=T.sample_rate
S=[("En esta oficina sonaba una campana cada vez que vendían un libro.",.38),
("Y todos se levantaban, a ver si conocían al comprador.",.5),
("A las pocas semanas sonaba tanto, que tuvieron que apagarla.",.75),
("Aquella oficina era Amazon.",.85),
("Tu tienda también tiene una campana: la de la puerta.",.4),
("Pero solo suena si alguien pasa por tu calle.",.4),
("Y a las ocho, se calla.",.85),
("Una tienda online es otra campana.",.45),
("Suena un domingo.",.35),("Suena de noche.",.35),("Suena mientras cenas.",.7),
("Empieza por un solo producto: el que mejor se vende.",.4),
("Enséñalo cada día en tus historias, con el enlace para comprarlo.",.65),
("Comenta tienda, y te enseño cómo sería la tuya.",.0)]
d='/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
R=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=2,model_type='nemo_transducer')
def asr(a):
    s=R.create_stream();s.accept_waveform(16000,resample_poly(a,160,441).astype('float32'));R.decode_stream(s);return s.result
def trim(a):
    n=441;r=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a)-n,n)]);k=np.where(r>.004)[0];b=a[max(0,k[0]*n-900):min(len(a),(k[-1]+1)*n+2600)].copy();m=1500;b[-m:]*=np.linspace(1,0,m)**2;b[:300]*=np.linspace(0,1,300);return b
def f0(a):
    x=a-a.mean();n=int(.04*SR);f=[]
    for k in range(0,len(x)-n,n//2):
        w=x[k:k+n]
        if np.sqrt((w**2).mean())<.03:continue
        r=np.correlate(w,w,'full')[n-1:];lo,hi=int(SR/300),int(SR/65);p=lo+r[lo:hi].argmax()
        if r[p]>.5*r[0]:f.append(SR/p)
    return np.array(f)
if __name__=='__main__':
  for sid in map(int,sys.argv[1:]):
    o=[np.zeros(int(.12*SR))];tot=0
    for t,p in S:
        a=trim(say(t,sid,1.0,24));tot+=len(a);txt=asr(np.r_[np.zeros(4000),a,np.zeros(8000)]).text;o+=[a,np.zeros(int(p*SR))]
        f=f0(a);print(sid,round(len(a)/SR,2),round(12*np.log2(np.percentile(f,90)/np.percentile(f,10)),1),'st |',txt)
    x=np.concatenate(o);sf.write(f'full{sid}.wav',x,SR);print('TOTAL',sid,round(len(x)/SR,1),'pal/s',round(sum(len(t.split()) for t,_ in S)/(tot/SR),2))
