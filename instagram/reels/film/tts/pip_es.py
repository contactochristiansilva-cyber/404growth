import numpy as np,json,glob,onnxruntime as ort,re
from kokoro_onnx.tokenizer import Tokenizer
import phonemizer,espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path());EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
class Piper:
    def __init__(s,n,sid=0):
        d=f'vits-piper-es_ES-{n}/';o=glob.glob(d+'*.onnx')[0];s.j=json.load(open(o+'.json'));s.m=ort.InferenceSession(o);s.sid=sid;s.sr=s.j['audio']['sample_rate'];s.map=s.j['phoneme_id_map'];s.n=s.j['num_speakers']
    def ph(s,t):return phonemizer.phonemize(t,'es',preserve_punctuation=True,with_stress=True)
    def __call__(s,t,ls=.9,ns=.7,nw=.9,p=None):
        p=p or s.ph(t);ids=[1,0]
        for c in p:
            if c in s.map:ids+=[*s.map[c],0]
        ids+=[2];q={'input':np.array([ids],np.int64),'input_lengths':np.array([len(ids)],np.int64),'scales':np.array([ns,ls,nw],np.float32)}
        if s.n>1:q['sid']=np.array([s.sid],np.int64)
        return s.m.run(None,q)[0].squeeze().astype('float32'),s.sr
