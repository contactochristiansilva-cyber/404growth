import json,re,numpy as np,soundfile as sf
F={'1':'v1_2','2':'v2_2','3':'v3_1','4':'v4_2'}
fix={'1':{'y@11.44':'¿Y','que@11.6':'qué','demostró@11.76':'demostró?','¿Pero':'«¿Pero','funciona?':'funciona?»','roto@1.92':'¡roto!','14':'14 $','dólares':'','online.':'online!','escucha.':'¡escucha!'},
'2':{'sin@1.52':'¡sin','uno.':'uno!','pedidos.':'¡pedidos!','1200':'1.200','El@17.6':'¡El','fotos.@18.08':'fotos!','públicalos.':'publícalos'},
'3':{'una@2.16':'¡una','años,':'años!','Con':'¡Con','tele,':'tele!','puerta.':'¡puerta!','pónselo':'¡pónselo','fácil.@21.76':'fácil!','Bisum.':'Bizum'},
'4':{'Y@3.04':'¡Y','comprador.':'comprador!','tanto':'tanto…','que@6.64':'¡que','apagarla.':'apagarla!','8':'ocho','comes.':'¡comes!'}}
out={}
for k,f in F.items():
    W=json.load(open(f'/home/claude/voz/f/{f}.json'));a,sr=sf.read(f'/home/claude/voz/f/{f}_f.wav');h=int(sr/60)
    e=np.sqrt(np.array([(a[i:i+h]**2).mean() for i in range(0,len(a)-h,h)]));e=np.convolve(e,[.25,.5,.25],'same');e=np.clip((e/np.percentile(e,92)-.12)*1.15,0,1)
    CH={'1':"Un hombre puso|a la venta|un puntero láser|¡roto!|Y alguien pagó|14 dólares por él|Alucinado|le escribió:|¿Pero sabes que|no funciona?|Y el comprador|le contestó:|¡Claro!|Es que los|colecciono rotos|Aquella web|acabó siendo|eBay|¿Y qué demostró?|Que para cada cosa|hay alguien|que la quiere|El problema es|que casi nunca|vive en tu calle|Por eso|si tienes una tienda|¡escucha!|Por tu puerta|solo pasa tu barrio|Y quien busca|lo que vendes|puede estar en Vigo|en Murcia|o en Cáceres|Así que haz esto|Coge tus 10|productos más vendidos|Hazles fotos con luz|Pon la talla|y el precio del envío|claros|¡Y súbelos a|tu tienda online!|Si alguien vendió|un puntero roto…|¿qué no vas a|vender tú?|Comenta TIENDA|y te enseño|cómo sería la tuya",
    '2':"Este chico|vendía zapatos|¡sin tener ni uno!|Entró en una zapatería|y le dijo al dueño:|Déjame hacerles fotos|Si alguien los compra|por internet|vengo y te los pago|¡Y empezaron|a llegar pedidos!|Diez años después|Amazon compró|su empresa por|1.200 millones|de dólares|Ahora piensa|¿Quién tenía|los zapatos?|La zapatería|¿Y quién se quedó|con los clientes?|¡El de las fotos!|Si tienes una tienda|tú ya tienes|lo difícil:|el producto|Te faltan las fotos|y la web|Empieza hoy:|diez productos|buena luz|y publícalos|Comenta TIENDA|y te enseño|cómo sería la tuya",
    '3':"La primera compra|online desde casa|la hizo…|¡una abuela|de 72 años!|En 1984|Sin móvil|y sin ordenador|¡Con el mando|de la tele!|Pidió margarina|cereales|y huevos|¡Y se los llevaron|a la puerta!|¿Por qué lo hizo?|Se había roto|la cadera|y así era más fácil|Quédate con eso:|la gente no compra|online por moderna|Compra porque|es fácil|Así que si tienes|una tienda|y crees que|tus clientas|no compran|por internet…|¡Pónselo fácil!|Fotos claras|pocos pasos|y pago con Bizum|Comenta TIENDA|y te enseño|cómo sería la tuya",
    '4':"En esta oficina|sonaba una campana|cada vez que|vendían un libro|¡Y todos corrían|a ver si conocían|al comprador!|A las pocas semanas|sonaba tanto…|¡que tuvieron|que apagarla!|Aquella oficina|era Amazon|Tu tienda también|tiene campana:|la de la puerta|Pero solo suena|si alguien pasa|por tu calle|Y a las ocho|se calla|Una tienda online|es otra campana|Suena el domingo|suena de noche|¡suena mientras|comes!|¿Quieres que suene?|Elige tu producto|estrella|y enséñalo cada día|en tus historias|con el enlace|Comenta TIENDA|y te enseño|cómo sería la tuya"}[k].split('|')
    end=len(a)/sr;ch=[];p=0
    for c in CH:
        n=len(c.split());st=W[p][1];p+=n;ch.append([st,round(W[p][1],2) if p<len(W) else round(end,2),re.sub(r'[:]$','',c)])
    assert p==len(W),(k,p,len(W))
    D=[(x[0],x[1]) for x in W]
    out[k]=dict(w=[[re.sub(r'[^\wáéíóúñü]','',x[0]).lower(),x[1]] for x in D],env=[round(float(x),2) for x in e],ch=ch,dur=round(end,2));print(k,out[k]['dur'],' | '.join(c[2] for c in ch))
json.dump(out,open('data.json','w'),ensure_ascii=False)
