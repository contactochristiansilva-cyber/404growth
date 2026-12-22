import cv2,numpy as np,sys,subprocess,os
W,H=1920,1080;IN,OUT=.62,12.36
cl=lambda x:max(0.,min(1.,x));eo=lambda x:1-(1-cl(x))**4
eio=lambda x:(lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2)(cl(x))
BG=np.full((H,W,3),242,np.uint8)
def blend(a,b,m):   # m uint8 1c: b sobre a
    m3=cv2.merge([m]*3);return cv2.add(cv2.multiply(a,255-m3,scale=1/255),cv2.multiply(b,m3,scale=1/255))
def over(a,o):      # overlay RGBA (no premultiplicado)
    return blend(a,o[:,:,:3],o[:,:,3])
def aff(img,s,tx,ty,border=cv2.BORDER_REPLICATE):return cv2.warpAffine(img,np.float32([[s,0,tx],[0,s,ty]]),(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=border)
grad=np.clip(np.interp(np.arange(W),[0,900,1500],[.30,.42,.55]),0,1);GR=(np.tile(grad,(H,1))*255).astype(np.uint8);GR=cv2.merge([GR]*3)
LU=np.uint8(np.clip(255*(np.arange(256)/255)**.86*1.07-4,0,255))
def frame(m,i,f,mk):
    t=i/25
    if t<IN or t>=OUT:return f
    o=cv2.imread(f'ov{m}/{i:04d}.png',-1);p=eio((t-IN)/.6)
    if m=='A':
        x0,y0,x1,y1=60*p,60*p,W+(920-W)*p,H-60*p;s=1-.111*p
        v=aff(f,s,(x0+x1)/2-(960+5*p)*s,(y0+y1)/2-540*s);z=np.zeros((H,W),np.uint8);r=int(40*p);a=[round(v_) for v_ in(x0,y0,x1,y1)]
        S=2;zz=np.zeros((H*S,W*S),np.uint8);rr=max(1,r*S);X0,Y0,X1,Y1=[q*S for q in a]
        cv2.rectangle(zz,(X0+rr,Y0),(X1-rr,Y1),255,-1);cv2.rectangle(zz,(X0,Y0+rr),(X1,Y1-rr),255,-1)
        for cx,cy in((X0+rr,Y0+rr),(X1-rr,Y0+rr),(X0+rr,Y1-rr),(X1-rr,Y1-rr)):cv2.circle(zz,(cx,cy),rr,255,-1)
        return over(blend(BG,v,cv2.resize(zz,(W,H),interpolation=cv2.INTER_AREA)),o)
    if m=='B':
        e=eo((t-IN)/.36);c=over(BG,o);k=round((1-e)*H)
        if k<=0:return c
        r=f.copy();r[k:]=c[:H-k];return r
    if m=='C':
        g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);g=cv2.LUT(g,LU);g=cv2.addWeighted(f,1-p,g,p,0)
        s=1-.16*p;tx=960*(1-s)-5*p;ty=(1080-1080*s)+110*p
        him=aff(g,s,tx,ty);ma=cv2.warpAffine(mk,np.float32([[s,0,tx],[0,s,ty]]),(W,H),flags=cv2.INTER_AREA)
        b=cv2.addWeighted(him,1-p,BG,p,0);return blend(over(b,o),him,ma)
    if m=='D':
        s=1+.12*p;tx=0;ty=-46*p
        v=aff(f,s,tx,ty);ma=cv2.warpAffine(mk,np.float32([[s,0,tx],[0,s,ty]]),(W,H),flags=cv2.INTER_LINEAR)
        g=cv2.cvtColor(cv2.cvtColor(v,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);g=cv2.multiply(g,GR,scale=1/255);b=cv2.addWeighted(v,1-p,g,p,0)
        return blend(over(b,o),v,ma)
m=sys.argv[1];still=[int(round(float(x)*25)) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
c=cv2.VideoCapture('clip.mp4');i=0
if not still:ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 25 -i - -i clip.mp4 -map 0:v -map 1:a -vf scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bicubic,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -ar 48000 -shortest {m}.mp4'.split(),stdin=subprocess.PIPE)
while 1:
    ok,f=c.read()
    if not ok:break
    if not still or i in still:
        r=frame(m,i,f,cv2.imread(f'mask/{i:04d}.png',0))
        if still:cv2.imwrite(f'st_{m}_{i:04d}.png',r)
        else:ff.stdin.write(r.tobytes())
    i+=1
if not still:ff.stdin.close();ff.wait()
