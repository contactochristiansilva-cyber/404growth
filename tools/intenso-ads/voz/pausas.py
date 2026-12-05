import numpy as np, soundfile as sf, sys
x, sr = sf.read(sys.argv[1]); x = x if x.ndim == 1 else x.mean(1)
keep = float(sys.argv[3]) if len(sys.argv) > 3 else 0.12
h = int(sr*0.01); n = len(x)//h
rms = np.array([np.sqrt(np.mean(x[i*h:(i+1)*h]**2)+1e-12) for i in range(n)]); db = 20*np.log10(rms)
sil = db < -42
out = []; i = 0
while i < n:
    if sil[i]:
        j = i
        while j < n and sil[j]: j += 1
        L = j - i; k = min(L, int(keep*100))
        if i == 0: k = min(L, 3)
        a = i*h; out.append(x[a + (L-k)//2*h: a + (L-k)//2*h + k*h]); i = j
    else:
        j = i
        while j < n and not sil[j]: j += 1
        out.append(x[i*h:j*h]); i = j
y = np.concatenate(out); sf.write(sys.argv[2], y, sr); print(len(x)/sr, '->', len(y)/sr)
