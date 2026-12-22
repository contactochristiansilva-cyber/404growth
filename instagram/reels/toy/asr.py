import sherpa_onnx,soundfile as sf,sys
from scipy.signal import resample_poly
d='/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=2,model_type='nemo_transducer')
for v in '1234':
    a,sr=sf.read(f'a/f{v}.wav');a=resample_poly(a.mean(1),1,3).astype('float32');s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s);print(v,s.result.text)
