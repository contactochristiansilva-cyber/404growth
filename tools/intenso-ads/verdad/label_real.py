"""Pone la etiqueta REAL (foto de estudio) sobre la que pintó la IA, con la luz de la escena."""
import cv2,numpy as np,sys
L={'n':cv2.imread('real/nicho.png')[436:847,149:389],'e':cv2.imread('real/ext.png')[453:849,161:387]}
def put(im,kind,box,sm=(0.4,1.9)):
    t0=L[kind]; X0,Y0,X1,Y1=box; R=cv2.cvtColor(im[Y0:Y1,X0:X1],cv2.COLOR_BGR2GRAY); best=(-1,)
    g=cv2.cvtColor(t0,cv2.COLOR_BGR2GRAY)
    for s in np.arange(sm[0],sm[1],.01):
        for ax in (.96,.98,1,1.02,1.04):
            w,h=int(t0.shape[1]*s*ax),int(t0.shape[0]*s)
            if h>=R.shape[0] or w>=R.shape[1]: continue
            r=cv2.matchTemplate(R,cv2.resize(g,(w,h),interpolation=cv2.INTER_AREA),cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r)
            if v>best[0]: best=(v,p[0]+X0,p[1]+Y0,w,h)
    v,x,y,w,h=best; lab=cv2.resize(t0,(w,h),interpolation=cv2.INTER_AREA if w<t0.shape[1] else cv2.INTER_CUBIC).astype(np.float32)
    old=im[y:y+h,x:x+w].astype(np.float32); k=int(max(w,h)*.5)|1
    # luz de la escena: cociente de bajas frecuencias por canal
    g1=cv2.GaussianBlur(old,(k,k),0)+4; g2=cv2.GaussianBlur(lab,(k,k),0)+4; new=np.clip(lab*(g1/g2),0,255)
    m=np.zeros((h,w),np.float32); b=max(2,w//40); m[b:-b,b:-b]=1; m=cv2.GaussianBlur(m,(2*b+1,2*b+1),0)[...,None]
    im[y:y+h,x:x+w]=(new*m+old*(1-m)).astype(np.uint8); print(kind,box[:2],'corr',round(float(v),3),(x,y,w,h)); return (x,y,w,h)
if __name__=='__main__':
    import json
    out={}
    for k,src,kd in (('B1','B1c','n'),('B2','B2c','e'),('B3','B3','e'),('B4','B4','e'),('B5','B5','n')):
        im=cv2.imread(f'img/{src}.png'); out[k]=put(im,kd,(450,600,1100,1700)); cv2.imwrite(f'img/{k}r.png',im)
    im=cv2.imread('img/G2.png'); W=[]
    for i,kd in enumerate('neeen'):
        cx=int((106+84*i)/540*1536); W.append(put(im,kd,(cx-120,1450,cx+120,1780),(.3,.75)))
    out['G']=W; cv2.imwrite('img/G2r.png',im); json.dump(out,open('labels.json','w'))
