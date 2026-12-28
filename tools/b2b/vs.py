import cv2,numpy as np,sys
def vs(n,o,parts,f):
    i=cv2.imread(n); H=i.shape[0]; h=-(-H//parts)
    c=[cv2.copyMakeBorder(i[j*h:(j+1)*h],0,max(0,h-i[j*h:(j+1)*h].shape[0]),0,12,cv2.BORDER_CONSTANT,value=(120,0,120)) for j in range(parts)]
    cv2.imwrite(o,cv2.resize(np.hstack(c),None,fx=f,fy=f,interpolation=cv2.INTER_AREA))
vs(sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]))
