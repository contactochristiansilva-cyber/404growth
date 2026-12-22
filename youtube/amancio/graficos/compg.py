import cv2,numpy as np,sys,subprocess,os
from segs import S,win
W,H=1920,1080
cl=lambda x:max(0.,min(1.,x))
def eio(x):
    x=cl(x);return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
BG=np.full((H,W,3),242,np.uint8)
def blend(a,b,m):
    m3=cv2.merge([m]*3);return cv2.add(cv2.multiply(a,255-m3,scale=1/255),cv2.multiply(b,m3,scale=1/255))
MC={}
def card(f,p):
    x0,y0,x1,y1=60*p,60*p,W+(920-W)*p,H-60*p;s=1-.111*p
    v=cv2.warpAffine(f,np.float32([[s,0,(x0+x1)/2-(960+5*p)*s],[0,s,(y0+y1)/2-540*s]]),(W,H),flags=cv2.INTER_AREA if p>.02 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    k=round(p,4)
    if k not in MC:
        X0,Y0,X1,Y1=[int(round(q*4)) for q in(x0,y0,x1,y1)];r=max(1,int(160*p));z=np.zeros((H*4,W*4),np.uint8)
        cv2.rectangle(z,(X0+r,Y0),(X1-r,Y1),255,-1);cv2.rectangle(z,(X0,Y0+r),(X1,Y1-r),255,-1)
        for cx in(X0+r,X1-r):
            for cy in(Y0+r,Y1-r):cv2.circle(z,(cx,cy),r,255,-1)
        MC[k]=cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA)
    return blend(BG,v,MC[k])
SC='scale=%s:flags=accurate_rnd+full_chroma_int+bicubic'
def run(n,ps):
    a,z=win(ps);N=175 if n==5 else round((z-a)*25);src=f'/mnt/user-data/uploads/404growth-subir/amancio/seg/{n:02d}.mp4'
    d=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-vf',SC%'in_color_matrix=bt709:in_range=tv','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    tmp=f'out/_{n:02d}.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-i',src,'-map','0:v','-map','1:a','-vf',(SC%'out_color_matrix=bt709:out_range=tv')+',format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','16','-c:a','aac','-b:a','192k','-t',f'{N/25}',tmp],stdin=subprocess.PIPE)
    for i in range(N):
        b=d.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        f=np.frombuffer(b,np.uint8).reshape(H,W,3);t=a+i/25+1e-6
        for k,(m,x,y) in enumerate(ps):
            if m=='A' and x<=t<y:
                q=1. if (k+1<len(ps) or n==5) else 1-eio((t-(y-.44))/.44)
                f=card(f,min(eio((t-x)/.6),q))
        pn=f'ov/{n:02d}/{i:04d}.png'
        if os.path.exists(pn):
            o=cv2.imread(pn,-1);f=o if o.shape[2]==3 else blend(f,o[:,:,:3],o[:,:,3])
        e.stdin.write(f.tobytes())
    e.stdin.close();e.wait();d.stdout.close();d.wait();os.replace(tmp,f'out/{n:02d}.mp4');print(n,i+1,N,flush=True)
os.makedirs('out',exist_ok=True)
for n,p in S:
    if n in map(int,sys.argv[1].split(',')):run(n,p)
