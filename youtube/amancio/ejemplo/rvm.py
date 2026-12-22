import cv2,numpy as np,onnxruntime as ort,time
s=ort.InferenceSession('rvm.onnx',providers=['CPUExecutionProvider'])
c=cv2.VideoCapture('clip.mp4');r=[np.zeros((1,1,1,1),np.float32)]*4;i=0;t=time.time()
while 1:
    ok,f=c.read()
    if not ok:break
    x=cv2.cvtColor(f,cv2.COLOR_BGR2RGB).transpose(2,0,1)[None].astype(np.float32)/255
    o=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=np.array([.25],np.float32)))
    r=o[2:6];cv2.imwrite(f'mask/{i:04d}.png',(o[1][0,0]*255).astype(np.uint8));i+=1
print(i,time.time()-t)
