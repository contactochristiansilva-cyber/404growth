import numpy as np,soundfile as sf,json,sys
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
from full import S,say,trim,asr,f0,SR
SID=int(sys.argv[1]) if len(sys.argv)>1 else 9
norm=lambda t:''.join(c for c in t.lower() if c.isalnum() or c==' ')
o=[np.zeros(int(.25*SR))];pos=.25;D=[]
for i,(t,p) in enumerate(S):
    best=None
    for k in range(4):
        a=trim(say(t,SID,.95,32));r=asr(np.r_[np.zeros(int(.25*SR)),a,np.zeros(int(.5*SR))]);ok=norm(r.text)==norm(t);f=f0(a);rg=12*np.log2(np.percentile(f,90)/np.percentile(f,10))
        sc=(ok*10)-abs(rg-6.5)*.4
        if best is None or sc>best[0]:best=(sc,a,r,ok,rg)
    sc,a,r,ok,rg=best;W=[]
    for tk,ts in zip(r.tokens,r.timestamps):
        if tk.startswith((' ','▁')) or not W:W.append([tk.replace('▁',' ').strip(),max(0,ts-.25)])
        else:W[-1][0]+=tk
    D.append(dict(t0=round(pos,3),t1=round(pos+len(a)/SR,3),txt=t,w=[[norm(x),round(pos+s,2)] for x,s in W]));print(ok,round(rg,1),D[-1]['t0'],D[-1]['t1'],r.text)
    a=a*(.1/np.sqrt((a[abs(a)>.01]**2).mean()));o+=[a,np.zeros(int(p*SR))];pos+=len(a)/SR+int(p*SR)/SR
x=np.concatenate(o+[np.zeros(int(2.2*SR))])
x=resample_poly(x,160,147);sr=48000
x=sosfilt(butter(2,70,'high',fs=sr,output='sos'),x)
lo=sosfilt(butter(1,180,fs=sr,output='sos'),x);x=x+.22*lo           # cuerpo
hi=sosfilt(butter(1,5000,'high',fs=sr,output='sos'),x);x=x+.12*hi      # aire
e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')+1e-9);g=np.minimum(1,(.11/e))**.45;g=np.convolve(g,np.ones(1440)/1440,'same');x=x*g
rng=np.random.default_rng(2);n=int(.35*sr);ir=rng.normal(size=n)*np.exp(-np.arange(n)/sr/.07);ir[:300]=0;ir/=np.sqrt((ir**2).sum());w=sosfilt(butter(2,[300,4500],'band',fs=sr,output='sos'),fftconvolve(x,ir)[:len(x)]);x=x+.05*w
x=np.tanh(x/abs(x).max()*1.05)*.9
sf.write('voz.wav',x,sr);json.dump(dict(dur=round(len(x)/sr,3),s=D),open('voz.json','w'),ensure_ascii=False,indent=0);print('dur',len(x)/sr)
