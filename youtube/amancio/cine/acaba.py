"""Acabado de cine: grano fino, viñeta y un poco de halo. python3 acaba.py"""
import cv2,numpy as np,subprocess,glob
W,H=1920,1080;r=np.random.default_rng(3)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);vi=1-.20*np.clip((((xx-W/2)/(W/2))**2*.75+((yy-H/2)/(H/2))**2*.55),0,1.3)**1.6;vi=cv2.merge([vi]*3)
GR=[cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),.75)*2 for _ in range(12)]
def fin(f,k):
    f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    q=cv2.resize(np.clip(f-170,0,85),(W//4,H//4),interpolation=cv2.INTER_AREA);f+=cv2.resize(cv2.GaussianBlur(q,(0,0),14),(W,H))*.30
    f*=vi;l=f.mean(2);g=GR[k*7%12]*(2.6*(1-np.abs(l/255-.42)))[...]
    return np.clip(f+g[:,:,None]+.5,0,255).astype(np.uint8)
def sale(it,o):
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','9','-video_track_timescale','12800',o],stdin=subprocess.PIPE);n=0
    for k,f in enumerate(it):e.stdin.write(fin(f,k).tobytes());n+=1
    e.stdin.close();e.wait();print(o,n)
def v1():
    p=subprocess.run(['ffmpeg','-v','error','-i','plano1_raw.mp4','-vf','scale=in_color_matrix=bt709:flags=accurate_rnd+full_chroma_int','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    for i in range(len(p)//(W*H*3)):yield np.frombuffer(p,np.uint8,W*H*3,i*W*H*3).reshape(H,W,3)
if not __import__('os').path.exists('plano1.mp4'):sale(v1(),'plano1.mp4')
def sombra(f,k):   # deja leer el subtítulo mientras el panel blanco del móvil pasa por debajo
    a=min(1,max(0,(k-49)/5))*min(1,max(0,(78-k)/8))
    if a<=0:return f
    h=f.shape[0];g=np.clip((np.arange(h)/h-.50)/.48,0,1);g=1-.60*a*(g*g*(3-2*g));return (f*g[:,None,None]).astype(np.uint8)
sale((sombra(cv2.imread(f'f2/{k:03d}.png' if k<45 else f'r2m/{k:03d}.png'),k) for k in range(84)),'plano2.mp4')
