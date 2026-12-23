import sherpa_onnx,soundfile as sf,json,sys,subprocess
d="/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/"
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",joiner=d+"joiner.int8.onnx",tokens=d+"tokens.txt",num_threads=2,model_type="nemo_transducer",decoding_method="greedy_search")
for f in sys.argv[1:]:
  subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','16000','-af','volume=14dB','/tmp/x.wav'],check=True)
  a,sr=sf.read('/tmp/x.wav',dtype='float32');s=r.create_stream();s.accept_waveform(sr,a);r.decode_stream(s);q=s.result;W=[];T=list(q.tokens);ts=list(q.timestamps);du=list(getattr(q,'durations',[]) or [.1]*len(T))
  for t,x,u in zip(T,ts,du):
    if t[0] in ' ▁' or not W: W.append([t.strip(' ▁'),round(x,2),round(x+u,2)])
    else: W[-1][0]+=t;W[-1][2]=round(x+u,2)
  json.dump(W,open(f+'.json','w'),ensure_ascii=False);print(f,len(a)/sr,q.text);print(W)
