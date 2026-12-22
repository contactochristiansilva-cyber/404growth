"""Bufandas colgadas de la mano. aplica(f,t) dibuja sobre el fotograma original (sin zoom)."""
import json,os,numpy as np,cv2
D='/home/claude/amancio/buf/';TR=json.load(open(D+'track.json'));T0=519.
SP={'lv':np.load(D+'s_lv.npy'),'ro':np.load(D+'s_ro.npy')}
#      sprite, lado, entra, sale, ancho en px, punto de agarre del sprite (0-1)
EV=[('lv','i',519.6,524.35,330,(.5,.0)),('ro','d',522.1,524.35,310,(.6,.0)),('lv','i',525.6,532.5,330,(.5,.0)),('ro','d',531.1,532.5,310,(.6,.0)),('lv','i',533.72,537.6,330,(.5,.0))]
def raw(side,k):
    if not 0<=k<len(TR):return None
    c=[h for h in TR[k] if (np.mean([p[0] for p in h])<960)==(side=='i')]
    if not c:return None
    h=np.array(max(c,key=lambda h:np.ptp([p[1] for p in h])));m=h[[5,9,13,17]].mean(0);p=h[[6,10,14,18]].mean(0);w=h[0]
    return np.array([m[0]*.85+w[0]*.15,m[1]*.55+p[1]*.45])
PA={}
def path(e):
    if e[2:4]+(e[0],) in PA:return PA[e[2:4]+(e[0],)]
    a,b=int((e[2]-T0)*25)-6,int((e[3]-T0)*25)+7;ks=np.arange(a,b);P=[raw(e[1],k) for k in ks]
    ok=[i for i,p in enumerate(P) if p is not None];Q=np.array([[np.interp(i,ok,[P[j][d] for j in ok]) for d in(0,1)] for i in range(len(ks))])
    Q=np.array([np.median(Q[max(0,i-2):i+3],0) for i in range(len(Q))]);g=np.exp(-.5*(np.arange(-3,4)/1.2)**2);g/=g.sum()
    E=np.pad(Q,((3,3),(0,0)),'edge');Q=np.stack([np.convolve(E[:,d],g,'valid') for d in(0,1)],1)
    # péndulo: la bufanda se inclina con el movimiento de la mano
    th=om=0.;TH=[];vx=np.gradient(Q[:,0]);ac=np.gradient(vx)
    for i in range(len(Q)):om+=-.10*th-.24*om-.0045*ac[i]*1.;om=float(np.clip(om,-.06,.06));th+=om;TH.append(float(np.clip(th,-.2,.2)))
    PA[e[2:4]+(e[0],)]=(ks,Q,TH);return PA[e[2:4]+(e[0],)]
eo=lambda x:1-(1-min(1,max(0,x)))**3
def aplica(f,t):
    for e in EV:
        if not e[2]<=t<e[3]:continue
        ks,Q,TH=path(e);k=(t-T0)*25-ks[0];x,y=[np.interp(k,range(len(Q)),Q[:,d]) for d in(0,1)];th=np.interp(k,range(len(Q)),TH)
        s=SP[e[0]];p=eo((t-e[2])/.28);q=eo((e[3]-t)/.2);z=e[4]/s.shape[1]*(.55+.45*p)*(.7+.3*q);o=min(1,p*1.6)*min(1,q*1.4)
        ax,ay=e[5][0]*s.shape[1],e[5][1]*s.shape[0]+8;c,n=np.cos(th)*z,np.sin(th)*z
        M=np.float32([[c,-n,x-c*ax+n*ay],[n,c,y-n*ax-c*ay]])
        r=cv2.resize(s,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) if z<.62 else s
        if r is not s:M=M@np.float32([[2,0,.5],[0,2,.5],[0,0,1]]);
        im=cv2.warpAffine(r,M[:2].astype(np.float32),(1920,1080),flags=cv2.INTER_LINEAR)*o
        sh=cv2.GaussianBlur(cv2.resize(im[:,:,3],(480,270)),(0,0),4);sh=cv2.resize(cv2.warpAffine(sh,np.float32([[1,0,3],[0,1,3]]),(480,270)),(1920,1080))*.34
        f=f.astype(np.float32)*(1-sh*(1-im[:,:,3]))[...,None];f=(im[:,:,:3]*.96+f*(1-im[:,:,3:4])).clip(0,255).astype(np.uint8)
    return f
if __name__=='__main__':
    import sys;O=[]
    for t in map(float,sys.argv[1:]):
        v=cv2.VideoCapture(D+'tramo.mp4');v.set(1,round((t-T0)*25));O.append(cv2.resize(aplica(v.read()[1],t),(960,540),interpolation=cv2.INTER_AREA))
    cv2.imwrite(D+'mt.jpg',np.vstack([np.hstack(O[i:i+3]) for i in range(0,len(O),3)]))
