import numpy as np,soundfile as sf,glob,sherpa_onnx as s,subprocess,librosa,warnings;warnings.filterwarnings('ignore')
from kokoro_onnx import Kokoro
from pip_es import Piper
from scipy.signal import butter,sosfiltfilt,resample_poly
k=Kokoro('kk/m.onnx','kk/v.bin');S=k.get_voice_style
def kk(st,sp):return lambda t:(k.create(t,voice=st,speed=sp,lang='es')[0],24000)
def pp(n,sid=0,ls=.88,ns=.8,nw=.9):
    d=f'vits-piper-es_ES-{n}/';o=glob.glob(d+'*.onnx')[0]
    T=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(vits=s.OfflineTtsVitsModelConfig(model=o,tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',noise_scale=ns,noise_scale_w=nw,length_scale=ls),num_threads=2)));print(n,T.num_speakers,T.sample_rate)
    return lambda t:(np.array(T.generate(t,sid=sid).samples,dtype='float32'),T.sample_rate)
mx=lambda *a:sum(S(v)*w for v,w in a)
C={'alex':kk(S('em_alex'),1.2),'santa':kk(S('em_santa'),1.2),'alex_fenrir':kk(mx(('em_alex',.6),('am_fenrir',.4)),1.2),'alex_puck':kk(mx(('em_alex',.6),('am_puck',.4)),1.2),'alex_michael':kk(mx(('em_alex',.6),('am_michael',.4)),1.2),'alex_onyx':kk(mx(('em_alex',.6),('am_onyx',.4)),1.2),'davefx':Piper('davefx-medium'),'miro':Piper('miro-high'),'sharvard':Piper('sharvard-medium',0),'sharvard1':Piper('sharvard-medium',1)}
d='/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
R=s.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=2,model_type='nemo_transducer')
def asr(a,sr):
    x=librosa.resample(a,orig_sr=sr,target_sr=16000);q=R.create_stream();q.accept_waveform(16000,x);R.decode_stream(q);return q.result.text
def sib(a,sr):
    n=int(.02*sr);x=sosfiltfilt(butter(4,4000,'high',fs=sr,output='sos'),a);r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n//2)]);return r.max()/np.sqrt((a**2).mean())
P=[('La caza.','La casa.'),('Un cepo.','Un sepo.'),('El cerro.','El serro.'),('Doce.','Dose.')]
t='Cada vez que vendían un libro, en esta oficina sonaba una campana. A las pocas semanas, sonaba tanto... ¡que tuvieron que apagarla! ¿Sabes qué oficina era? Amazon.'
if __name__=='__main__':
  import sys
  for n,f in C.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]:continue
    a,sr=f(t);sf.write(f'c_{n}.wav',a,sr);f0,_,_=librosa.pyin(librosa.resample(a,orig_sr=sr,target_sr=16000),fmin=60,fmax=350,sr=16000);f0=f0[~np.isnan(f0)];st=12*np.log2(f0/np.median(f0))
    r=np.mean([sib(*f(x))/sib(*f(y)) for x,y in P])
    print(n,round(len(a)/sr,1),'s f0',int(np.median(f0)),'expr(st)',round(np.percentile(st,95)-np.percentile(st,5),1),'z/s',round(r,2),'|',asr(a,sr))
