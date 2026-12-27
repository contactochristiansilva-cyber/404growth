import sys; sys.path.insert(0,'gen')
import movil,panel; from shot import run
J=[]
for k in ('obra','ind','host','tien'):
    J+= [(f'mv-{k}',movil.DCS[k],movil.V,390,844),(f'mv2-{k}',movil.DCS[k],movil.V2,390,844),(f'pn-{k}',panel.DCS[k],{},1280,None)]
run(J,'out')
import cv2,numpy as np
cv2.imwrite('out/m-mv.jpg',np.vstack([np.hstack([cv2.copyMakeBorder(cv2.imread(f'out/{p}-{k}.jpg'),0,8,0,8,cv2.BORDER_CONSTANT,value=(120,0,120)) for k in ('obra','ind','host','tien')]) for p in('mv','mv2')]))
a=[cv2.imread(f'out/pn-{k}.jpg') for k in ('obra','ind','host','tien')]; h=max(i.shape[0] for i in a); a=[cv2.copyMakeBorder(i,0,h-i.shape[0],0,8,cv2.BORDER_CONSTANT,value=(120,0,120)) for i in a]
cv2.imwrite('out/m-pn.jpg',cv2.resize(np.vstack([np.hstack(a[:2]),np.hstack(a[2:])]),None,fx=.77,fy=.77,interpolation=cv2.INTER_AREA))
