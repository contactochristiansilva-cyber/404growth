# El «si» del principio casi no tiene «s» en la grabación: se cambia por el suyo de «si es que las conseguimos» (40,748–40,900 s), mismo tono. python3 si.py a.wav a_si.wav
import sys,numpy as np,soundfile as sf
v,_=sf.read(sys.argv[1]);S=48000;q=int(11.93*S);a=v[int(40.748*S):int(40.9*S)].copy();a*=min(max(np.sqrt((v[q:q+1920]**2).mean()/(a[-1920:]**2).mean()),.5),1.6)
c=int(.012*S);t=np.linspace(0,1,c);a[:240]*=np.linspace(0,1,240);o=v.copy();o[:q]=0;o[q+c-len(a):q]=a[:-c];o[q:q+c]=a[-c:]*(1-t)+v[q:q+c]*t;sf.write(sys.argv[2],o,S)
