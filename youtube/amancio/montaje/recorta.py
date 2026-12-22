import cv2,numpy as np
def feather(m,s=1.2): return cv2.GaussianBlur(m,(0,0),s)
def spl(p,h,w,sc):
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32(np.array(p)*sc*16)],255,cv2.LINE_AA,4);return m
# --- Louis Vuitton: tira izquierda (coordenadas de la vista de 1600 px)
c=cv2.imread('lvc.png');h,w=c.shape[:2];sc=h/1600
P=[(150,78),(140,110),(133,190),(142,240),(152,290),(165,340),(176,395),(184,450),(190,510),(188,560),(180,620),(174,680),(168,740),(163,800),(156,860),(149,930),(145,990),(141,1050),(140,1110),(143,1160),(146,1212),
(200,1168),(262,1122),(318,1084),(319,1000),(320,930),(323,850),(326,760),(328,660),(326,560),(323,470),(319,390),(310,320),(297,255),(280,205),(255,160),(225,125),(200,96),(185,74)]
m=spl(P,h,w,sc)
# borde fino con grabCut en una banda
gm=np.full((h,w),cv2.GC_BGD,np.uint8);k=lambda r:np.ones((r,r),np.uint8)
gm[cv2.dilate(m,k(13))>0]=cv2.GC_PR_BGD;gm[m>127]=cv2.GC_PR_FGD;gm[cv2.erode(m,k(21))>0]=cv2.GC_FGD
# flecos: claros sobre oscuro
fr=np.zeros((h,w),np.uint8);cv2.fillPoly(fr,[np.int32(np.array([(146,1205),(262,1118),(322,1080),(322,1130),(292,1225),(262,1210),(255,1330),(245,1395),(215,1385),(204,1440),(160,1432),(118,1395),(104,1330)])*sc)],255)
hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);lum=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY).astype(np.float32)
R=c[:,:,2].astype(np.float32);B=c[:,:,0].astype(np.float32)
fa=np.clip(((R-B*.55)-42)/45,0,1);yel=(hsv[:,:,1]>150)&(hsv[:,:,2]>140);fa[yel]=0
fa=(fa*255*(fr>0)).astype(np.uint8)
a=np.maximum(feather(cv2.erode(m,k(3)),1.1),feather(fa,.8))
np.save('lv_a.npy',a);o=np.dstack([c,a]);ys,xs=np.where(a>20);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite('lv.png',o);print(o.shape)
# --- roja, sin marca
i=cv2.imread('bufanda-roja.jpg');k2=3900/1100;x0,y0=850-733,360
c=i[int(y0*k2):int(1045*k2),int(x0*k2):int((1050-733)*k2)];h,w=c.shape[:2]
hs=cv2.cvtColor(c,cv2.COLOR_BGR2LAB).astype(np.float32);al=np.clip((hs[:,:,1]-150)/14,0,1)
cv2.imwrite('rojav.jpg',cv2.resize(c,None,fx=1300/h,fy=1300/h));cv2.imwrite('rojac.png',c);np.save('roja_al.npy',al)
bg=np.full((h,w,3),(90,200,90),np.uint8);print(c.shape)
cv2.imwrite('rojam.jpg',cv2.resize((c*al[...,None]+bg*(1-al[...,None])).astype(np.uint8),None,fx=1300/h,fy=1300/h))
O=o;H=1300;z=cv2.resize(O,None,fx=H/O.shape[0],fy=H/O.shape[0],interpolation=cv2.INTER_AREA);al=z[:,:,3:]/255.
v=(z[:,:,:3]*al+np.array([200,205,205])*(1-al)).astype(np.uint8)
r1,r2=cv2.imread('rojav.jpg'),cv2.imread('rojam.jpg');cv2.imwrite('cut.jpg',np.hstack([v,r1,r2]))
