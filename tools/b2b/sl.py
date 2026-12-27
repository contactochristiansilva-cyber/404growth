import cv2,numpy as np,sys
def sl(n,o,parts,w,a=0,b=1):
    i=cv2.imread(f'out/{n}.jpg'); H=i.shape[0]; i=i[int(H*a):int(H*b)]; H=i.shape[0]; h=-(-H//parts)
    c=[cv2.copyMakeBorder(i[j*h:(j+1)*h],0,max(0,h-i[j*h:(j+1)*h].shape[0]),0,12,cv2.BORDER_CONSTANT,value=(120,0,120)) for j in range(parts)]
    m=np.hstack(c); cv2.imwrite(f'out/{o}.jpg',cv2.resize(m,None,fx=w/m.shape[1],fy=w/m.shape[1],interpolation=cv2.INTER_AREA))
for k in sys.argv[1:]: sl('pr-'+k,'v-'+k,4,2000)
