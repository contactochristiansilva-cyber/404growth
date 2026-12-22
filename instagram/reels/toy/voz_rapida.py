# voz seguida y rápida: quita silencios (deja 0,05-0,09 s) y acelera; guarda tiempos por palabra
import json,base64,subprocess,sherpa_onnx,soundfile as sf,numpy as np,sys
SP=1.22
d="/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/"
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",joiner=d+"joiner.int8.onnx",tokens=d+"tokens.txt",num_threads=2,model_type="nemo_transducer",decoding_method="greedy_search")
def tr(f):
    subprocess.run(f'ffmpeg -v error -y -i {f} -ac 1 -ar 16000 _t.wav',shell=True,check=True);a,sr=sf.read('_t.wav',dtype='float32');s=r.create_stream();s.accept_waveform(sr,a);r.decode_stream(s);w=[]
    for t,q in zip(s.result.tokens,s.result.timestamps):
        if t.startswith((' ','▁')) or not w:w.append([t.strip(' ▁'),round(float(q),2)])
        else:w[-1][0]+=t
    return w
J=[x for x in json.load(open('/mnt/user-data/uploads/Downloads/voces404b-22dic.json'))+json.load(open('/mnt/user-data/uploads/Downloads/voces404d-22dic.json')) if x['b'][:3]=='SUQ' and x['n'] in('daniB','v2','v3','v4')]
c={}
for x in J:
    n={'daniB':'v1'}.get(x['n'],x['n']);c[n]=c.get(n,0)+1;k=f'{n}_{c[n]}';open(k+'.mp3','wb').write(base64.b64decode(x['b']));subprocess.run(f'ffmpeg -v error -y -i {k}.mp3 -ac 1 -ar 48000 {k}.wav',shell=True,check=True)
    a,sr=sf.read(k+'.wav');h=240;e=np.sqrt(np.array([(a[i:i+h]**2).mean() for i in range(0,len(a)-h,h)]));e=np.convolve(e,np.ones(3)/3,'same');sil=e<.0035
    out=[];i=0
    while i<len(sil):
        j=i
        while j<len(sil) and sil[j]==sil[i]:j+=1
        seg=a[i*h:j*h]
        if sil[i]:
            m=int((.12 if (j-i)*h/sr>.28 else .09)*sr) if 0<i and j<len(sil) else int(.03*sr)
            if len(seg)>m:
                q=m//2;f=np.linspace(1,0,min(240,q));A=seg[:q].copy();B=seg[-q:].copy();A[-len(f):]*=f;B[:len(f)]*=f[::-1];seg=np.concatenate([A,B])
        out.append(seg);i=j
    y=np.concatenate(out);sf.write('_c.wav',y,sr);subprocess.run(f'ffmpeg -v error -y -i _c.wav -af "rubberband=tempo={SP}:pitchq=quality:transients=crisp" {k}_f.wav || ffmpeg -v error -y -i _c.wav -af atempo={SP} {k}_f.wav',shell=True,check=True)
    w=tr(k+'_f.wav');z,_=sf.read(k+'_f.wav');json.dump(w,open(k+'.json','w'),ensure_ascii=False)
    print(k,f'{len(a)/sr:.1f}->{len(y)/sr:.1f}->{len(z)/sr:.1f}s, {len(w)/(len(z)/sr):.1f} pal/s |',' '.join(b for b,_ in w))
