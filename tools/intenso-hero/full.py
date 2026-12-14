import torch, numpy as np, time
from PIL import Image
from spandrel import ModelLoader
torch.set_num_threads(2)
m=ModelLoader().load_from_file('w/x4v3.pth').eval()
src=Image.open('src.jpg').convert('RGB'); a=np.asarray(src).astype(np.float32)/255
H,W,_=a.shape; s=4; TR=260; PR=13; TC=256; PC=16; FW,FH=3840,2560
out=np.zeros((FH,FW,3),np.uint8); t=time.time()
with torch.no_grad():
  for y in range(0,H,TR):
    ya,yb=max(0,y-PR),min(H,y+TR+PR); hs=yb-ya
    strip=np.zeros((hs*s,W*s,3),np.float32)
    for x in range(0,W,TC):
      xa,xb=max(0,x-PC),min(W,x+TC+PC)
      r=m(torch.from_numpy(a[ya:yb,xa:xb].transpose(2,0,1).copy())[None])[0].clamp(0,1).numpy().transpose(1,2,0)
      cx=(x-xa)*s; ww=min(TC,W-x)*s
      strip[:,x*s:x*s+ww]=r[:,cx:cx+ww]
    im=Image.fromarray((strip*255+.5).astype(np.uint8)).resize((FW,hs*20//13),Image.LANCZOS)
    o=np.asarray(im); oy=(y-ya)*20//13; hh=min(TR,H-y)*20//13
    out[y*20//13:y*20//13+hh]=o[oy:oy+hh]
    print(y,round(time.time()-t),flush=True)
es=Image.fromarray(out)
lz=src.resize((FW,FH),Image.LANCZOS)
fin=Image.blend(lz,es,0.7)
fin.save('final_3840.png')
print('done',time.time()-t)
