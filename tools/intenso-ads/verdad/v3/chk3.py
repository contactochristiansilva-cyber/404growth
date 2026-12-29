import montar3 as M,cv2,numpy as np
o=[]
for n,a,b in M.CUT:
    if n[0]=='B':
        for t in np.arange(a+.3,b-.1,(b-a-.4)/4)[:4]:
            f=M.frame(t); o.append(cv2.resize(f[200:1300,200:880],(255,412)))
while len(o)%10: o.append(o[-1]*0)
cv2.imwrite('z.jpg',np.vstack([np.hstack(o[i:i+10]) for i in range(0,len(o),10)]))
