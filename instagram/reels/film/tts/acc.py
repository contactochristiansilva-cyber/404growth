import numpy as np,soundfile as sf,sherpa_onnx as s
from scipy.signal import butter,sosfiltfilt
from g import say,T
def sib(a,sr):
    n=int(.02*sr);x=sosfiltfilt(butter(4,4000,'high',fs=sr,output='sos'),a);r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n//2)]);return r.max()/np.sqrt((a**2).mean())
P=[('La caza.','La casa.'),('Un cepo.','Un sepo.'),('El cerro.','El serro.'),('Doce.','Dose.')]
def test(name,f,sr):
    z=[sib(f(a),sr) for a,b in P];q=[sib(f(b),sr) for a,b in P];print(name,'z',np.round(z,2),'s',np.round(q,2),'ratio',round(np.mean(np.array(z)/np.array(q)),2))
for i in (5,6,7,8,9): test(f'super{i}',lambda t:say(t,i),T.sample_rate)
k='kokoro-multi-lang-v1_0/'
kk=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=k+'model.onnx',voices=k+'voices.bin',tokens=k+'tokens.txt',data_dir=k+'espeak-ng-data',lang='es'),num_threads=2)))
print('kokoro',kk.num_speakers)
# em_alex=29, em_santa=30
for i in (29,30):
    f=lambda t:np.array(kk.generate(t,sid=i,speed=1.0).samples,dtype='float32');test(f'kokoro{i}',f,kk.sample_rate)
    a=f('En esta oficina sonaba una campana cada vez que vendían un libro. Aquella oficina era Amazon.');sf.write(f'k{i}.wav',a,kk.sample_rate);print(len(a)/kk.sample_rate)
import glob
for n in('davefx-medium','miro-high'):
    d=f'vits-piper-es_ES-{n}/';o=glob.glob(d+'*.onnx')[0]
    pp=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(vits=s.OfflineTtsVitsModelConfig(model=o,tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data'),num_threads=2)))
    f=lambda t:np.array(pp.generate(t).samples,dtype='float32');test(n,f,pp.sample_rate);a=f('En esta oficina sonaba una campana cada vez que vendían un libro. Aquella oficina era Amazon.');sf.write(f'p-{n}.wav',a,pp.sample_rate);print(len(a)/pp.sample_rate)
