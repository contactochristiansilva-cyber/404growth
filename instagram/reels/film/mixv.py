"""python3 mixv.py A|B : mezcla del arranque"""
import sys,json,re;src=open('mix.py').read();q=sys.argv[1];F=sys.argv[2:];sys.argv=['x']+F
src=src.replace("open('voz.json')",f"open('v{q}.json')").replace('DUR=46.0','DUR=17.2').replace("load('voz.wav')",f"load('v{q}.wav')").replace("'mix.wav'",f"'mixv{q}.wav'").replace("'sin_musica.wav'","'/tmp/sm.wav'")
a=src.index("OFF=W(2");b=src.index("v=load('v")
VA=json.load(open('vA.json'));w=lambda s,x:next(y[1] for y in VA['s'][s]['w'] if y[0]==x)
OFF=w(2,'apagarla')+.14;KP=w(5,'abre')+.12
ev=f'''OFF={OFF};KP={KP}
put(big,.0,.5);put(big,2.3,.3)
t=3.35;k=0
while t<OFF-.08:put(big,t,.06+.1*min(1,k/12),OFF);t+=max(.15,.42-.022*k);k+=1
put(sw,OFF-.02,.36)
[put(door,KP+a,g) for a,g in((0,.3),(.3,.16),(.55,.09))]
rnd=lambda i:(lambda v:v-np.floor(v))(np.sin(i*127.1+11.7)*43758.5453)
put(door,13.3,.14)
for i in range(17):
    t=14.0+.09*i+.12*rnd(i+3);r=[1,1.1225,1.26,1.4983,1.6818,.8909,.7492][i%7];put(fin(pitch(ding,r),1),t,(.045 if t<15.5 else .09)+.03*rnd(i+8))
'''
src=src[:a]+ev+src[b:]
src=re.sub(r"au=np\.interp\(tt,\[.*?\],\[.*?\]\)",f"au=np.interp(tt,[0,.6,OFF-.03,OFF,7.1,7.5,12.9,14,16.3,17.15],[.6,1,1,0,0,.85,.85,.9,1.3,0])",src)
src=src.replace("else 12.;m=load","else 60.;m=load")
exec(compile(src,'mixv','exec'))
