# Tiempo exacto de cada palabra: python3 palabras.py audio.wav "texto real" salida.json
# Pasa el reconocimiento 16 veces con el audio desplazado de 5 en 5 ms y a tres velocidades y se queda con la mediana.
import sherpa_onnx,soundfile as sf,json,sys,subprocess,numpy as np,re
d="/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/"
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",joiner=d+"joiner.int8.onnx",tokens=d+"tokens.txt",num_threads=2,model_type="nemo_transducer",decoding_method="greedy_search")
N=lambda s:re.sub(r'[^\wáéíóúüñ]','',s.lower());ref=[N(x) for x in sys.argv[2].split()]
def go(a):
  s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s);q=s.result;W=[]
  for t,x in zip(q.tokens,q.timestamps):
    if t[0] in ' ▁' or not W: W.append([t.strip(' ▁'),x])
    else: W[-1][0]+=t
  return [[N(w),x] for w,x in W if N(w)]
R=[];mal=0
for v in (1,.8,.7):
  subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-ac','1','-ar','16000','-af',f'volume=14dB,atempo={v}','/tmp/x.wav'],check=True);a,_=sf.read('/tmp/x.wav',dtype='float32')
  for k in range(16):
    p=.3+.005*k;W=go(np.concatenate([np.zeros(int(p*16000),np.float32),a,np.zeros(8000,np.float32)]))
    if [w for w,_ in W]==ref: R.append([(x-p)*v for _,x in W])
    else: mal+=1
R=np.array(R);m=np.median(R,0);print(len(R),'pasadas iguales al texto;',mal,'distintas');out=[[w,round(float(x),3),round(float(s),3)] for w,x,s in zip(ref,m,R.std(0))]
print(out);json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False)
