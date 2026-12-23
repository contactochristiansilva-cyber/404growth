import sherpa_onnx as s,soundfile as sf,numpy as np,time
M='sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=M+'duration_predictor.int8.onnx',text_encoder=M+'text_encoder.int8.onnx',vector_estimator=M+'vector_estimator.int8.onnx',vocoder=M+'vocoder.int8.onnx',tts_json=M+'tts.json',unicode_indexer=M+'unicode_indexer.bin',voice_style=M+'voice.bin'),num_threads=2))
T=s.OfflineTts(c);print('voces',T.num_speakers,T.sample_rate)
def say(t,sid,sp=1.0,steps=16,seed=None):
    g=s.GenerationConfig();g.sid=sid;g.speed=sp;g.num_steps=steps;g.extra={'lang':'es'};a=T.generate(t,g);return np.array(a.samples,dtype='float32')
if __name__=='__main__':
    from scipy.signal import resample_poly
    tx='En esta oficina sonaba una campana cada vez que vendían un libro. Aquella oficina era Amazon.'
    for i in range(T.num_speakers):
        t=time.time();a=say(tx,i);sf.write(f't{i}.wav',a,T.sample_rate)
        x=a-a.mean();f=[];n=int(.04*T.sample_rate)
        for k in range(0,len(x)-n,n//2):
            w=x[k:k+n]
            if np.sqrt((w**2).mean())<.03:continue
            r=np.correlate(w,w,'full')[n-1:];lo,hi=int(T.sample_rate/320),int(T.sample_rate/65);p=lo+r[lo:hi].argmax()
            if r[p]>.5*r[0]:f.append(T.sample_rate/p)
        print(i,round(len(a)/T.sample_rate,2),'s','f0',round(np.median(f)),'rango',np.round(np.percentile(f,[10,90])),round(time.time()-t,1))
