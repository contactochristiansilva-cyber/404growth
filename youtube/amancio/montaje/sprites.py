import cv2,numpy as np
def pre(o): a=o[:,:,3:4].astype(np.float32)/255;return np.dstack([o[:,:,:3].astype(np.float32)*a,a])
def over(d,s,x,y):
    h,w=s.shape[:2];r=d[y:y+h,x:x+w];r[:]=s+r*(1-s[:,:,3:4])
def shade(s,g): s=s.copy();s[:,:,:3]*=g if np.isscalar(g) else g[...,None];return s
# --- LV: quita el borde amarillo y monta dos caídas
o=cv2.imread('lv.png',-1);a=o[:,:,3].astype(np.float32)
hsv=cv2.cvtColor(o[:,:,:3],cv2.COLOR_BGR2HSV)
y=((hsv[:,:,0]>12)&(hsv[:,:,0]<32)&(hsv[:,:,1]>125)&(hsv[:,:,2]>110)).astype(np.uint8)
y[1040:]=cv2.morphologyEx(((hsv[1040:,:,0]>14)&(hsv[1040:,:,0]<32)&(hsv[1040:,:,1]>185)&(hsv[1040:,:,2]>185)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8));y[:1040]=cv2.dilate(y[:1040],np.ones((5,5),np.uint8));e=cv2.erode((a>40).astype(np.uint8),np.ones((15,15),np.uint8));e[1040:]=0
a[(y>0)&(e==0)]=0;a[:1040]=np.minimum(a[:1040],cv2.GaussianBlur(cv2.erode(a[:1040],np.ones((5,5),np.uint8)),(0,0),1))
yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];a[(yy>1330)&(xx>60)]=0;a[(yy>1100)&(yy<1125)&(xx>200)]=0
o[:,:,3]=a.astype(np.uint8);S=pre(o)
S=S[640:];h,w=S.shape[:2]
def top(s,r,l=0.,rr=0.):   # arriba, redondeada y más oscura, como doblada sobre los dedos
    h,w=s.shape[:2];s=s.copy();yy,xx=np.mgrid[:h,:w].astype(np.float32);u=(xx-w*.47)/(w*.5)
    lim=np.clip(r*np.abs(u)**2.4+l*np.clip(-u,0,1)+rr*np.clip(u,0,1),0,None);m=np.clip((yy-lim)/2,0,1);s*=m[...,None]
    s[:,:,:3]*=(.5+.5*np.clip((yy-lim)/150,0,1)**.7)[...,None];return s
W=np.zeros((h+60,int(w*2.25),4),np.float32)
def capa(s,x,y,so=.5):
    sh=np.zeros_like(W);over(sh,s[:W.shape[0]-y-12],min(x+8,W.shape[1]-s.shape[1]),y+12);q=cv2.GaussianBlur(sh[:,:,3],(0,0),16)*so;W[:,:,:3]*=(1-q)[...,None];over(W,s[:W.shape[0]-y],x,y)
capa(shade(top(S,40,120),.8),0,34,0);capa(shade(top(S,40,0,120),.8),int(w*1.24),40);capa(top(S,46),int(w*.62),0)
np.save('s_lv.npy',W);print(W.shape)
# --- roja: cuerpo opaco, sin etiqueta
c=cv2.imread('rojac.png');al=np.load('roja_al.npy');h,w=c.shape[:2];k=h/1300
B=[(330,32),(300,30),(268,45),(215,85),(160,133),(118,200),(95,255),(78,340),(70,400),(60,500),(55,560),(48,660),(45,760),(43,840),(34,960),(70,968),(118,938),(130,870),(148,812),(200,828),(284,872),(296,800),(303,640),(310,480),(322,330),(334,200),(340,110),(341,34)]
g=(al>.45).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(g);g=(lb==1+st[1:,4].argmax()).astype(np.uint8)
m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32(np.array(B)*k)],255)
tg=[int(v*k) for v in(43,745,95,810)];g2=g.copy();g2[tg[1]:tg[3],tg[0]:tg[2]]=1
f=np.zeros((h,w),np.uint8)
for y_ in range(h):   # rellena entre el primer y el último rojo de cada fila
    q=np.where(g2[y_]>0)[0]
    if len(q):f[y_,q[0]:q[-1]+1]=1
m=cv2.GaussianBlur(((m>0)&(f>0)).astype(np.uint8)*255,(0,0),1.2)/255.
al[:int(30*k)]=0;A=np.maximum(al*(cv2.dilate(g,np.ones((9,9)))>0),m).astype(np.float32);A[int(1150*k):,int(208*k):]=0
x0,y0,x1,y1=[int(v*k) for v in(40,748,92,808)];d=int(68*k);p=c[y0-d:y1-d,x0:x1].copy();mm=np.zeros((y1-y0,x1-x0),np.float32);mm[int(6*k):-int(6*k),:-int(6*k)]=1;mm=cv2.GaussianBlur(mm,(0,0),6)[...,None]
c[y0:y1,x0:x1]=(p*mm+c[y0:y1,x0:x1]*(1-mm)).astype(np.uint8);A[y0:y1,x0:x1]=np.maximum(A[y0:y1,x0:x1],np.minimum(m[y0:y1,x0:x1],1))
R=pre(np.dstack([c,(A*255).astype(np.uint8)]));ys,xs=np.where(A>.1);R=R[ys.min():ys.max()+1,xs.min():xs.max()+1]
R=cv2.resize(R,(620,930),interpolation=cv2.INTER_AREA);np.save('s_ro.npy',R);print(R.shape)
z=[]
for s in(W,R):
    s=cv2.resize(s,None,fx=1100/s.shape[0],fy=1100/s.shape[0],interpolation=cv2.INTER_AREA);z.append((s[:,:,:3]+np.array([205,210,205])*(1-s[:,:,3:])).astype(np.uint8))
cv2.imwrite('sp.jpg',np.hstack(z))
