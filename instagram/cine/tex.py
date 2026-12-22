import numpy as np, cv2
rng=np.random.default_rng(4)
def fbm(n,o=7,b=4,p=.55):
    a=np.zeros((n,n),np.float32);am=1
    for k in range(o):
        c=b*2**k
        if c>n:break
        g=rng.random((c,c)).astype(np.float32);g=np.pad(g,2,mode='wrap')
        u=cv2.resize(g,None,fx=n/c,fy=n/c,interpolation=cv2.INTER_CUBIC);q=int(2*n/c);a+=am*u[q:q+n,q:q+n];am*=p
    a-=a.min();return a/a.max()
def nrm(h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s
    n=np.dstack([-dx,dy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return ((n*.5+.5)*255).astype(np.uint8)
def sv(f,rgb):cv2.imwrite(f,cv2.cvtColor(rgb,cv2.COLOR_RGB2BGR) if rgb.ndim==3 else rgb)
u8=lambda a:(np.clip(a,0,1)*255).astype(np.uint8)
N=1024
# revoco
h=fbm(N,8,4,.6);st=cv2.resize(rng.random((1,96)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)*fbm(N,4,3)
sv('t_wall_n.png',nrm(h*.6+fbm(N,9,64,.7)*.25,9))
al=.72+.34*(h-.5)-.42*np.clip(st-.28,0,1);sv('t_wall_c.png',np.dstack([u8(al),u8(al*.985),u8(al*.955)]));sv('t_wall_r.png',u8(.62+.35*h))
# adoquín mojado: 8x16 piezas
H=np.zeros((N,N),np.float32);tone=np.zeros_like(H);r=16;c=8;yy,xx=np.mgrid[0:N,0:N].astype(np.float32)
row=(yy//(N/r)).astype(int);x2=(xx+(row%2)*(N/c/2))%N;col=(x2//(N/c)).astype(int)
fx=np.minimum(x2%(N/c),N/c-x2%(N/c));fy=np.minimum(yy%(N/r),N/r-yy%(N/r));e=np.clip(np.minimum(fx,fy)/5.5,0,1)
t=rng.random((r,c)).astype(np.float32);tl=rng.random((r,c,2)).astype(np.float32)-.5
tone=t[row,col];H=(e**.5)*.75+fbm(N,8,16,.7)*.3+tone*.1+tl[row,col,0]*(x2%(N/c))/(N/c)*.25+tl[row,col,1]*(yy%(N/r))/(N/r)*.2
sv('t_floor_n.png',nrm(H,4.2));a=(.17+.1*tone+.12*(fbm(N,8,8,.7)-.5))*(.45+.55*e);sv('t_floor_c.png',np.dstack([u8(a*1.02),u8(a),u8(a*.97)]))
p=fbm(N,5,3,.5);p=np.clip((p-.47)/.16,0,1);sv('t_pud.png',u8(p*.85+(1-e)*.3))
# metal rayado
m=fbm(N,8,4,.6);s=cv2.blur(rng.random((N,N)).astype(np.float32),(1,61));s=(s-s.min())/(s.max()-s.min());dr=cv2.resize(rng.random((1,160)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)
g=.62+.2*(m-.5)+.18*(s-.5)-.35*np.clip(dr*fbm(N,3,2)-.35,0,1);sv('t_met_c.png',np.dstack([u8(g),u8(g*1.0),u8(g*.98)]));sv('t_met_r.png',u8(.3+.45*m+.2*(s-.5)))
# madera
q=fbm(N,6,3,.5);w=np.sin((xx/N*9+q*2.2)*6.283*2)*.5+.5;f=cv2.blur(rng.random((N,N)).astype(np.float32),(3,121));f=(f-f.min())/(f.max()-f.min())
W=.55+.2*w+.45*(f-.5);sv('t_wood_c.png',np.dstack([u8(W*.62),u8(W*.38),u8(W*.22)]));sv('t_wood_n.png',nrm(f*.6+w*.15,3));sv('t_wood_r.png',u8(.28+.3*f))
# tela
k=(np.sin(xx*6.283*128/N)*.5+.5)*(np.sin(yy*6.283*128/N)*.5+.5);sv('t_cloth_n.png',nrm(k*.35+fbm(N,5,6)*1.2,3))
