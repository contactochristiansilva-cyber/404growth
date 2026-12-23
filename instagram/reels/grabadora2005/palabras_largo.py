import sherpa_onnx,soundfile as sf,json,subprocess,numpy as np,re,difflib,collections
d="/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/"
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",joiner=d+"joiner.int8.onnx",tokens=d+"tokens.txt",num_threads=2,model_type="nemo_transducer",decoding_method="greedy_search")
N=lambda s:re.sub(r'[^\wáéíóúüñ]','',s.lower())
J=json.load(open('a.wav.json'));ref=[N(w) for w,_,_ in J];T0=[a for _,a,_ in J]
def go(a):
  s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s);q=s.result;W=[]
  for t,x in zip(q.tokens,q.timestamps):
    if t[0] in ' ▁' or not W: W.append([t.strip(' ▁'),x])
    else: W[-1][0]+=t
  return [[N(w),x] for w,x in W if N(w)]
col=collections.defaultdict(list);alt=collections.Counter()
segs=[(max(0,s-.0),min(60.92,s+9)) for s in np.arange(0,56,5)]
for v in (1,.85,.72):
  subprocess.run(['ffmpeg','-v','error','-y','-i','a.wav','-ac','1','-ar','16000','-af',f'volume=14dB,atempo={v}','x.wav'],check=True);a,_=sf.read('x.wav',dtype='float32')
  for (s,e) in segs:
    for k in range(6):
      p=.3+.0133*k;W=go(np.concatenate([np.zeros(int(p*16000),np.float32),a[int(s/v*16000):int(e/v*16000)],np.zeros(8000,np.float32)]))
      W=[[w,(x-p)*v+s] for w,x in W]
      idx=[i for i,t in enumerate(T0) if s-.3<=t<=e+.2];R=[ref[i] for i in idx]
      for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,R,[w for w,_ in W],autojunk=False).get_opcodes():
        if op=='equal':
          for i,j in zip(range(i1,i2),range(j1,j2)):
            if (j>0 or s==0) and abs(W[j][1]-T0[idx[i]])<.6: col[idx[i]].append(W[j][1])
        elif W and i1>1 and i2<len(R)-1: alt[(idx[i1],' '.join(R[i1:i2]),' '.join(w for w,_ in W[j1:j2]))]+=1
out=[]
for i,w in enumerate(ref):
  c=np.array(col[i]) if col[i] else np.array([T0[i]]);out.append([J[i][0].strip('.,').lower() if J[i][0].strip('.,') not in('TikTok','Instagram') else J[i][0].strip('.,'),round(float(np.median(c)),3),round(float(c.std()),3),len(col[i])])
json.dump(out,open('w.json','w'),ensure_ascii=False)
print([(i,a,b,n) for (i,a,b),n in alt.most_common(60) if n>3])
print('flojas',[(i,)+tuple(o) for i,o in enumerate(out) if o[2]>.05 or o[3]<8])
