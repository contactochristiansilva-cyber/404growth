import cv2,numpy as np
def nopink(im):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); H,S,V=h[...,0],h[...,1],h[...,2]
    m=np.clip((H-135)/12,0,1)*np.clip((179.5-H)/3,0,1)*np.clip((S-45)/40,0,1)   # magenta/rosa
    H2=np.where(m>0,H*(1-m)+179*m,H); S2=S+m*(255-S)*.45; V2=V*(1-.22*m)
    o=np.dstack([np.clip(H2,0,179),np.clip(S2,0,255),V2]).astype(np.uint8); return cv2.cvtColor(o,cv2.COLOR_HSV2BGR)
if __name__=='__main__':
    for k,o in(('A2b','A2c'),('B2','B2c'),('A1','A1c'),('B1','B1c')): cv2.imwrite(f'img/{o}.png',nopink(cv2.imread(f'img/{k}.png')))
    cv2.imwrite('s6.jpg',np.hstack([cv2.resize(cv2.imread(f'img/{k}.png'),(480,860)) for k in('A1c','B1c','A2c','B2c')]))
