import json,sys,numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
SR=48000;D=json.load(open('data.json'));rg=np.random.default_rng(4)
hz=lambda m:440*2**((m-69)/12)
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(t/a,1)*np.exp(-t/d)
def lp(x,f,o=2):return sosfilt(butter(o,f,fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def pluck(m,dur=.9,br=.55):  # cuerda tipo ukelele
    f=hz(m);N=int(SR/f);n=int(SR*dur);x=np.zeros(n);x[:N]=lp(rg.uniform(-1,1,N),br*9000,1)
    a=np.zeros(N+2);a[0]=1;a[N]=-.4975;a[N+1]=-.4975;y=lfilter([1],a,x);y=hp(y,110)*np.minimum(1,np.arange(n)[::-1]/600);return y/max(1e-6,abs(y).max())
def marimba(m,dur=.7):
    f=hz(m);n=int(SR*dur);t=np.arange(n)/SR;return (np.sin(2*np.pi*f*t)*np.exp(-t/.22)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t/.06)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t/.02))*np.minimum(t/.002,1)
def glock(m,dur=1.2):
    f=hz(m);n=int(SR*dur);t=np.arange(n)/SR;return (np.sin(2*np.pi*f*t)*np.exp(-t/.4)+.4*np.sin(2*np.pi*f*2.756*t)*np.exp(-t/.16)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.06))*np.minimum(t/.001,1)
def bass(m,dur=.34):
    f=hz(m);n=int(SR*dur);t=np.arange(n)/SR;return np.tanh(1.6*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)))*np.exp(-t/.2)*np.minimum(t/.004,1)*np.minimum(1,(dur-t)/.02)
def kick():
    n=int(.25*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(48*t+ 3.2*(1-np.exp(-t/.022))))*np.exp(-t/.09)
def clap():
    n=int(.22*SR);x=rg.normal(size=n);t=np.arange(n)/SR;e=sum(np.where(t>=d,np.exp(-(t-d)/.008),0) for d in(0,.011,.022))*.5+np.where(t>.026,np.exp(-(t-.026)/.05),0);return hp(lp(x,6500),900)*e*.5
def shk():
    n=int(.07*SR);return hp(rg.normal(size=n),6000)*env(n,.008,.018)*.4
def put(b,x,t,g=1):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    if i>=len(b):return
    x=x[:len(b)-i];b[i:i+len(x)]+=x*g
CH={'1':(128,[(60,64,67),(55,59,62,67),(57,60,64),(53,57,60,65)],0),'2':(132,[(62,66,69),(59,62,66),(55,59,62,67),(57,61,64)],0),'3':(126,[(65,69,72),(62,65,69),(58,62,65),(60,64,67)],0),'4':(130,[(55,59,62,67),(60,64,67),(62,66,69),(55,59,62,67)],0)}
ME={'1':[7,None,4,7,None,9,7,None,4,None,2,4,None,0,None,None],'2':[0,4,None,7,None,4,9,None,7,None,4,None,2,None,4,None],'3':[4,None,4,5,None,7,None,4,None,2,None,0,2,None,None,None],'4':[7,7,None,4,None,7,9,None,11,None,9,7,None,4,None,2]}
def music(v,dur):
    bpm,ch,_=CH[v];s8=30/bpm;n=int((dur+1)*SR);uk=np.zeros(n);ma=np.zeros(n);dr=np.zeros(n);ba=np.zeros(n);key=ch[0][0];K,C,S=kick(),clap(),shk();pat=[1,0,.7,.6,0,.7,.9,.6]
    for i in range(int(dur/s8)+1):
        t=i*s8+(.018 if i%2 else 0);c=ch[(i//8)%4];st=i%8
        if pat[st]:
            up=st in(3,5,7)
            for k,m in enumerate(c if not up else c[::-1]):put(uk,pluck(m+12,.5 if up else .8),t+k*.009,.2*pat[st])
        if st in(0,3,6):put(ba,bass(c[0]-24 if c[0]>58 else c[0]-12),t,.55)
        if st in(0,4) or st==7 and (i//8)%2:put(dr,K,t,.6)
        if st in(2,6):put(dr,C,t,.42)
        put(dr,S,t,.28 if i%2 else .16)
        o=ME[v][i%16]
        if o is not None and (i//32)%2==0:put(ma,marimba(key+12+o),t,.26)
        if (i//32)%2==1 and i%2==0:put(ma,glock(c[(i//2)%len(c)]+24,.7),t,.08)
    x=uk+ma+ba+dr*.8;L=x+.35*np.roll(uk,int(.011*SR))+.1*np.roll(ma,int(.19*SR));R=x+.35*np.roll(ma,int(.013*SR))+.1*np.roll(uk,int(.17*SR))
    return np.stack([L,R],1)[:int(dur*SR)]
# efectos
def fpop(f0=380,f1=900,d=.09):
    n=int(d*2.2*SR);t=np.arange(n)/SR;f=f0+(f1-f0)*np.minimum(t/d,1)**.6;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(t/.002,1)*np.exp(-t/(d*.5))
def boing(f=170,d=.4):
    n=int(d*SR);t=np.arange(n)/SR;ff=f*(1+.9*np.exp(-t/.06))*(1+.16*np.sin(2*np.pi*17*t)*np.exp(-t/.15));p=2*np.pi*np.cumsum(ff)/SR;return (np.sin(p)+.3*np.sin(2*p))*np.exp(-t/.12)*np.minimum(t/.003,1)
def thud(f=85):
    n=int(.28*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(f*t+1.6*(1-np.exp(-t/.02))))*np.exp(-t/.075)+.25*lp(rg.normal(size=n),900)*np.exp(-t/.02)
def coin():return (np.r_[glock(95,.09),glock(100,.7)])*.8
def bellS(f=1050,d=1.6):
    n=int(d*SR);t=np.arange(n)/SR;return sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t/(d*q)) for i,(r,a,q) in enumerate([(1,.8,.32),(1.003,.4,.3),(2.01,.6,.2),(2.74,.45,.14),(3.76,.3,.09),(5.4,.2,.05),(8.1,.1,.02)]))*.4*np.minimum(t/.001,1)
def spark():
    o=np.zeros(int(.9*SR))
    for i,m in enumerate([91,95,98,103]):put(o,glock(m,.5),i*.045,.4)
    return o
def tada(k):
    o=np.zeros(int(1.4*SR))
    for i,m in enumerate([0,4,7,12]):
        put(o,marimba(72+k+m,.6),i*.065,.55);put(o,glock(84+k+m,1.0),i*.065,.25)
    return o
def key():
    n=int(.03*SR);return hp(rg.normal(size=n),1800)*env(n,.0008,.004)
def buzz():
    n=int(.28*SR);t=np.arange(n)/SR;return lp(np.sign(np.sin(2*np.pi*130*t))+np.sign(np.sin(2*np.pi*138*t)),1500)*.25*np.minimum(1,(n/SR-t)/.03)
F=dict(pop=(fpop,.32),popa=(lambda:fpop(520,1300,.07),.26),popb=(lambda:fpop(260,620,.11),.34),boing=(boing,.3),thud=(thud,.6),coin=(coin,.2),bell=(bellS,.34),bellp=(lambda:bellS(1650,1.0),.24),spark=(spark,.24),key=(key,.25),buzz=(buzz,.3),tada=(lambda:tada(0),.34),click=(lambda:np.r_[key(),np.zeros(2600),key()],.4))
def ev(v):
    w=lambda a,n=1:[t for x,t in D[v]['w'] if x==a][n-1];E=[];a=lambda t,k,g=1:E.append((t,k,g))
    run=lambda t,n,dt,k,g=1:[a(t+i*dt,k,g*(1-.02*i)) for i in range(n)]
    if v=='1':
        a(w('venta')-.03,'pop');a(w('roto'),'boing',1.2);a(w('roto')+.02,'popb');run(w('14')-.4,7,.07,'coin',.6);a(w('14'),'thud');a(w('alucinado')+.03,'popb');a(w('pero'),'pop');a(w('claro'),'popa');a(w('claro')+.55,'pop');a(w('rotos'),'boing',.7)
        a(w('ebay'),'tada',.9);a(w('ebay'),'thud');t=w('cada')-.3;run(t,4,.09,'popa',.7);run(w('alguien',2),4,.1,'pop',.8);a(w('casi'),'popa',.6);a(w('calle'),'thud',.5);a(w('escucha'),'boing',.8)
        for c in('vigo','murcia','cáceres'):a(w(c),'pop');a(w(c)+.06,'bellp',.5)
        run(w('así')+.05,10,.055,'popa',.55);a(w('10'),'thud');a(w('luz'),'spark');a(w('talla'),'pop');a(w('envío'),'popb');a(w('claros'),'spark',.7);run(w('y',6)+.3,6,.075,'popa',.6);a(w('online'),'tada');a(w('qué',1)+.02,'boing',.7)
    if v=='2':
        a(w('zapatos'),'pop');a(w('sin'),'boing');run(w('sin'),5,.05,'popa',.6);a(w('uno'),'thud',.7);a(w('déjame'),'pop');a(w('fotos'),'spark',.7);run(w('si'),8,.055,'key',.8);a(w('compra'),'click');a(w('compra')+.05,'bellp',.8);run(w('pago')-.1,6,.07,'coin',.7)
        run(w('y',3),16,.09,'thud',.22);a(w('pedidos'),'tada',.8);a(w('diez')+.02,'pop');run(w('amazon'),20,.075,'coin',.3);a(w('1200'),'tada');a(w('1200'),'thud');a(w('quién'),'popb');a(w('quién')+.1,'popa');a(w('la')-.02,'thud',.8);run(w('la')+.08,5,.05,'popa',.5);run(w('y',4)+.2,6,.06,'pop',.5);a(w('fotos',2),'spark')
        a(w('tú'),'popa',.6);a(w('difícil'),'popb');run(w('producto'),8,.03,'popa',.45);a(w('producto'),'tada',.6);a(w('fotos',3),'spark',.7);a(w('web'),'boing',.7);run(w('empieza')+.05,10,.055,'popa',.5);a(w('diez',2),'thud');a(w('luz'),'spark',.7);run(w('y',6)+.25,6,.075,'popa',.5);a(w('públicalos')+.05,'tada',.7)
    if v=='3':
        run(.12+.14,9,.21,'thud',.4);run(.14+.14,9,.21,'popa',.45);a(w('una')+.12,'boing');a(w('72'),'thud');a(w('72'),'spark',.8);run(w('1984')-.02,4,.12,'thud',.8);a(w('móvil'),'buzz');a(w('ordenador'),'buzz');run(w('con')+.1,6,.16,'bellp',.3)
        for c in('margarina','cereales','huevos'):a(w(c),'thud',.9);a(w(c)+.03,'popa',.7)
        a(w('llevaron'),'thud');a(w('llevaron')+.05,'bellp');a(w('llevaron')+.25,'bellp');a(w('puerta'),'tada',.8);a(w('por'),'popb');a(w('más'),'spark',.8);run(w('gente'),4,.06,'pop',.6);a(w('compra',2),'popa');a(w('moderna')-.3,'pop');a(w('moderna')+.12,'buzz',.8);a(w('fácil',2),'thud');a(w('fácil',2),'tada');a(w('crees'),'popb');a(w('fácil',3),'click',1.2);a(w('fácil',3)+.03,'tada',.9);a(w('claras'),'spark',.8);run(w('pocos')+.12,3,.16,'boing',.5);run(w('pago'),5,.06,'coin',.6);a(w('bisum'),'bellp',.9)
    if v=='4':
        a(.04,'bell',1.3);a(w('campana'),'bell');a(w('libro'),'bell',.8);a(w('libro'),'thud',.8);run(w('y')+.05,8,.09,'thud',.2);a(w('conocían'),'popb');run(w('a',2)+.1,9,.17,'bell',.5);a(w('apagarla'),'thud',1.1);a(w('apagarla')+.03,'boing',.8);a(w('amazon'),'tada');a(w('campana',2),'popa');a(w('campana',2)+.05,'bellp');a(w('puerta'),'bellp',1.2);a(w('pasa'),'bellp',.8);a(w('8'),'popb');run(w('8')+.05,9,.06,'key',.7);a(w('calla'),'thud',.9)
        a(w('campana',3),'bell',.9)
        for n in(2,3,4):a(w('suena',n)+.12,'bellp',1.3);a(w('suena',n)+.12,'pop',.8)
        run(w('quieres')+.1,3,.16,'bellp',.7);a(w('estrella'),'spark');run(w('cada',2)-.08,7,.07,'popa',.5);a(w('enlace'),'click')
    k=w('tienda',3 if v in'14' else 2);run(k-.1,6,.055,'thud',.5);a(k+.2,'tada',1.1);a(w('comenta')+.08,'pop');return E
for v in sys.argv[1:] or '1234':
    vo,_=sf.read(f"/home/claude/voz/f/{dict(zip('1234',['v1_2','v2_2','v3_1','v4_2']))[v]}_f.wav");dur=D[v]['dur']+.55;n=int(round(dur*30))*1600
    V=np.zeros(n);V[:min(n,len(vo))]=vo[:n];V=hp(V,75);V*=10**(-15/20)/np.sqrt(np.mean(V[abs(V)>.02]**2))*1.0
    V=np.tanh(V*1.1)/1.1
    M=music(v,n/SR+.01)[:n];M*=10**(-35/20)/np.sqrt(np.mean(M**2));e=np.convolve(np.abs(V),np.ones(4800)/4800,'same');e=e/np.percentile(e,95);M*=(1.45-.45*np.clip(e,0,1))[:,None]
    fo=np.ones(n);fo[-14400:]=np.linspace(1,0,14400);fi=np.minimum(1,np.arange(n)/2000)
    X=np.zeros(n)
    for t,k,g in ev(v):
        f,G=F[k];put(X,f(),max(0,t-.02),G*g*.42)
    X=np.tanh(X*1.2)/1.2
    ir=np.exp(-np.arange(int(.25*SR))/SR/.05)*rg.normal(size=int(.25*SR));wet=fftconvolve(X,ir)[:n]*.02
    o=np.stack([V+X+wet,V+X-wet],1)+M*(fo*fi)[:,None];sf.write(f'a/m{v}.wav',o*.7,SR,subtype='FLOAT')
    I=float(subprocess.run(['ffmpeg','-hide_banner','-i',f'a/m{v}.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('I:')[-1].split('LUFS')[0])
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'a/m{v}.wav','-af',f'volume={-14-I+.3}dB,alimiter=limit=0.84:attack=3:release=60:level=false','-ar','48000','-c:a','pcm_s16le',f'a/f{v}.wav'])
    db=lambda x:round(20*np.log10(np.sqrt(np.mean(x**2))+1e-9),1);print(v,n/SR,'voz',db(V),'mus',db(M),'fx',db(X),'pico fx',round(abs(X).max(),2),len(ev(v)))
