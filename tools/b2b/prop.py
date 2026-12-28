from lib import *
import presu as PZ
PS={'obra': ('Un presupuesto de 75.133,91 €, sin llamar a nadie', 'El instalador escribe «28 viviendas, un baño, caldera y 6 radiadores» y sale el material completo con su Tarifa B.'), 'ind': ('Doce cintas presupuestadas mientras Marta está en otra planta', 'El técnico cuenta lo que quiere automatizar y sale la lista completa, con sus condiciones y los descuentos por cantidad.'), 'host': ('La barra de una fiesta mayor, presupuestada el domingo por la noche', 'El bar dice cuánta gente, cuántas noches y cuántas barras. Salen la bebida, el frío y los grifos, con su precio.'), 'tien': ('Una tienda entera, presupuestada en la primera visita', 'Quien va a abrir dice los metros y lo que quiere vender. Sale el pedido completo, con los expositores.')}
MAX='max-width: 1240px; margin: 0 auto; box-sizing: border-box; padding: %s 32px'
PD='50px'
BOOK='https://404growth.com/book'
X={
'obra':dict(n='Termalde',pre='Obra',quien='el instalador',cli='instaladores',
 h1='El instalador pide desde la obra. A las 7:30 lo tiene en el muelle.',
 sub='Una plataforma solo para vuestros profesionales, con su tarifa, el stock de Zamudio, Bilbao y Vitoria y sus facturas. Abierta también cuando el mostrador cierra a las 18:30.',
 hoyT='El mismo pedido, antes y después',
 hoy=[('19:40','El instalador apunta lo que falta en un papel. El mostrador ya ha cerrado.'),('7:35','Llama, pregunta precio y stock, y espera a que lo miréis.'),('7:45','Alguien teclea el pedido en el programa.'),('8:10','Llega al mostrador y faltan los racores.')],
 man=[('19:40','Abre la obra en el móvil, repite el pedido y elige recoger en Zamudio.'),('19:41','Sale el albarán, con su tarifa y su crédito comprobados. Nadie lo teclea.'),('7:30','Está en el muelle 2. Enseña el código, carga y se va.')],
 s=[('catalogo','Su precio y el stock, sin llamar','Cada profesional ve su tarifa neta y cuánto queda en Zamudio, Bilbao y Vitoria. Son las dos preguntas que más hacen sonar el teléfono.'),
    ('obras','Cada compra, en su obra','El instalador ve lo que lleva gastado en cada obra y junta albaranes y garantías para su cliente. Cuando os usa para eso, le cuesta irse a otro almacén.')],
 mov=('Pedir con una mano, en la furgoneta','Escanea el código de barras de la caja vacía o repite un pedido. Al confirmar recibe un código para recoger sin pasar por el mostrador.'),
 pan='Cuánto falta por preparar en cada almacén, qué pedidos hay que revisar y qué clientes han dejado de comprar.',
 f=[['Su tarifa y sus descuentos por familia','Presupuesto de una obra al momento','Stock de los tres almacenes','Pedidos agrupados por obra','Repetir o escanear en un toque','Recogida con código o entrega','Un límite de compra por persona','Facturas y garantías en PDF'],
    ['Albarán preparado en cada pedido','Presupuestos sin calcular a mano','Aviso si se pasa del crédito','Lista de preparación por muelle','Productos que sustituyen a los que faltan','Alta de clientes con validación vuestra'],
    ['Clientes que compran menos que antes','Lo que buscan y no tenéis','Ventas por comercial y por almacén','Presupuestos aceptados y perdidos']],
 rol=[('Mostrador','Coge el teléfono y teclea albaranes','Atiende a quien necesita consejo'),('Comercial','Da precios y calcula presupuestos','Entra cuando el cliente ya ha aceptado'),('Almacén','Prepara cuando llega el papel','Prepara por la tarde lo de la mañana'),('Administración','Reenvía facturas y albaranes','El cliente se los baja')],
 calc=dict(q=160,p=2600,t=190,o=40,m=24,x=4,min=8,ce=35),pr=(200,8000,100),tr=(40,600,10),
 mk=[('45 %','de lo que vende Sonepar en Europa ya entra por canales digitales.','Digital Commerce 360, datos de 2025'),('Saltoki','ya deja pedir, ver precios y stock y bajar facturas desde su app.','App Store, Saltoki Online 2.0'),('62 %','de los compradores profesionales de EE. UU. ya compra online material eléctrico, de clima o industrial.','Digital Commerce 360, 2025')],
 fam='Empezamos por calefacción y fontanería, que son las familias que más se repiten.',cie='¿Vemos cómo quedaría con vuestras tarifas?'),
'ind':dict(n='M. Lago',pre='Industria',quien='el técnico de mantenimiento',cli='clientes industriales',
 h1='Se para una máquina. El repuesto ya está pedido.',
 sub='Una plataforma para mantenimiento y compras: buscan por referencia, bajan la ficha y el certificado, y reponen los repuestos de cada máquina.',
 hoyT='Una avería, antes y después',
 hoy=[('10:05','Se para la llenadora. El técnico lee una referencia medio borrada.'),('10:20','Manda una foto por WhatsApp y pregunta si hay algo equivalente.'),('11:15','Buscáis la ficha, el precio y el plazo, y le escribís.'),('12:30','Compras pide una oferta por correo para poder hacer el pedido.')],
 man=[('10:05','Escanea la etiqueta de la máquina y ve sus repuestos, con stock.'),('10:07','Pide el sensor. No llega a 500 €, así que no necesita permiso.'),('10:08','Sale el albarán con su número interno y el material se va hoy de A Grela.')],
 s=[('catalogo','Busca como habla el taller','Por vuestra referencia, por la del fabricante o por la que tenía montada. Con stock, plazo y su precio en la misma línea.'),
    ('maquinas','La lista de repuestos de cada máquina','El cliente guarda sus máquinas y sabe qué le falta en su nave. Cuando la lista vive en vuestra plataforma, la reposición también.')],
 mov=('Un QR pegado en la máquina','El técnico lo escanea y pide lo que falta, sin saber la referencia. Si pasa de su límite, Compras lo aprueba desde el móvil.'),
 pan='Qué ofertas están vistas y sin contestar, qué fichas se bajan y qué clientes han dejado de reponer.',
 f=[['Búsqueda por referencia y por equivalencia','Fichas, manuales, certificados y planos CAD','Precio por cantidad y condiciones propias','Repuestos guardados por máquina','QR para pegar en cada máquina','Presupuesto desde una descripción o un Excel','Presupuestos que se aceptan con un botón','Permisos y número de pedido interno'],
    ['Albarán preparado en cada pedido','Presupuestos sin calcular a mano','Aviso de ofertas a punto de caducar','Consulta técnica con la referencia delante','Plazos del fabricante a la vista','Alta de clientes con validación vuestra'],
    ['Clientes que han dejado de reponer','Lo que buscan y no tenéis','Ofertas ganadas, perdidas y por qué','Promociones por sector']],
 rol=[('Técnico comercial','Calcula ofertas que a veces no salen','Entra cuando el cliente ya ha aceptado'),('Administración','Teclea pedidos y reenvía facturas','Revisa solo lo que avisa la plataforma'),('Almacén','Recibe el pedido a media mañana','Lo recibe al momento, con la hora límite'),('Dirección','Sabe lo que se ha vendido','Sabe también lo que se ha buscado y no se ha vendido')],
 calc=dict(q=120,p=900,t=340,o=35,m=28,x=4,min=8,ce=60),pr=(100,4000,50),tr=(60,1500,20),
 mk=[('62 %','de los compradores profesionales de EE. UU. ya compra online material eléctrico, de clima o industrial.','Digital Commerce 360, 2025'),('30 %','de todo lo que compran, más o menos, ya lo hacen por internet.','Digital Commerce 360, 2025'),('45 %','de lo que vende Sonepar en Europa ya entra por canales digitales.','Digital Commerce 360, datos de 2025')],
 fam='Empezamos por componentes e instrumentación, que es lo que más se repone.',cie='¿Lo probamos con las máquinas de un cliente vuestro?'),
'host':dict(n='Vidico',pre='Hosteleria',quien='el bar',cli='bares y restaurantes',
 h1='El bar pide cuando cierra. Vidico carga al amanecer.',
 sub='El pedido de siempre, ya apuntado en el móvil. Se confirma en dos toques, con el día de reparto, los envases vacíos y la fianza al día.',
 hoyT='Un domingo por la noche, antes y después',
 hoy=[('23:50','Cierra el bar y se acuerda de que no quedan tercios.'),('0:05','Manda un audio de WhatsApp: «lo de siempre y dos barriles».'),('7:30','Alguien escucha 60 audios y teclea los pedidos.'),('9:15','El camión ya ha salido. «Lo de siempre» no era eso.')],
 man=[('21:34','Le llega el aviso con su pedido habitual.'),('21:35','Cambia dos cantidades y pulsa «Sí, lo de siempre».'),('6:00','La ruta 4 está cerrada, con su carga y los envases por recoger.')],
 s=[('pedido','El pedido ya está escrito','La plataforma propone la media de sus últimos pedidos. El bar corrige en vez de empezar de cero y ve hasta qué hora puede pedir.'),
    ('ofertas','Las ofertas, a quien le sirven','Quien compra barril ve la del barril. Y antes de una fecha fuerte le recuerda lo que pidió el año pasado.')],
 mov=('Dos toques, con la persiana bajada','Sin instalar nada: el aviso llega por WhatsApp y abre su pedido. El nuevo camarero también sabe hacerlo.'),
 pan='Las rutas de mañana con su carga, los pedidos que han entrado de noche y los bares que han dejado de pedir.',
 f=[['Pedido habitual ya preparado','Hora límite y día de reparto de su ruta','Envases retornables y fianzas al día','Precio y promociones de cada local','Presupuesto de eventos al momento','Aviso cuando el camión está cerca','Reclamar una falta con una foto','Facturas y recibos en PDF'],
    ['Pedidos sin audios y con su albarán','Presupuestos sin calcular a mano','Reparto por rutas y carga del camión','Envases por recoger en cada parada','Entrega firmada en el móvil del repartidor','Tope de crédito por cliente'],
    ['Bares que llevan días sin pedir','Quién ha dejado de comprar una familia','Consumo por marca, para negociar rápeles','Previsión de fechas fuertes']],
 rol=[('Oficina','Escucha audios y teclea','Revisa solo lo que se sale de lo normal'),('Comercial','Toma nota y prepara presupuestos','Abre locales y cierra lo que ya está aceptado'),('Reparto','Descubre los envases al llegar','Sabe qué recoge en cada parada'),('Dirección','Ve las ventas a fin de mes','Ve cada mañana quién ha dejado de pedir')],
 calc=dict(q=30,p=6000,t=165,o=50,m=22,x=3,min=4,ce=18),pr=(500,15000,250),tr=(40,600,5),
 mk=[('SERHS','abrió su tienda online para hostelería, con pedidos a cualquier hora, albaranes y facturas.','Etailers, caso SERHS Distribució, 2026'),('Más veces','es como crecieron los mayoristas con tienda online: sus clientes compraban más a menudo, no pedidos más grandes.','Adobe, informe B2B 2024, 22 mayoristas'),('59 %','de las empresas españolas gastaba más online que antes de la pandemia.','Sana Commerce, 2021')],
 fam='Empezamos por una ruta entera, por ejemplo la de Badalona.',cie='¿Empezamos por una ruta?'),
'tien':dict(n='Almacenes Moyano',pre='Tiendas',quien='el kiosco',cli='kioscos y tiendas',
 h1='Cada kiosco, con su pedido hecho y su margen calculado.',
 sub='El Cash & Carry que abristeis en 1985, ahora también en el móvil de cada tienda. Compran por cajas, ven lo que ganan y reservan las campañas a tiempo.',
 hoyT='Preparar un carnaval, antes y después',
 hoy=[('Lunes','El kiosco cierra una mañana para ir al Cash.'),('En el pasillo','Calcula de cabeza cuánto llevar y a cuánto venderlo.'),('El jueves','Se queda sin confeti y no puede volver a por más.'),('En marzo','A vosotros os sobran globos y os faltaron antifaces.')],
 man=[('En enero','Recibe su propuesta con lo que vendió el año pasado.'),('Esa noche','Ajusta las cajas, ve su margen y reserva.'),('El día elegido','Recoge en su Cash o se lo mandáis desde Córdoba.')],
 s=[('campanas','El calendario vende por vosotros','Reyes, San Valentín, carnaval, comuniones, Halloween. Cada tienda ve la siguiente fecha con su propuesta ya hecha.'),
    ('pedido','Compra sabiendo lo que gana','Coste, precio recomendado y margen de cada caja. Es más fácil llevarse 15 cajas cuando se ve el beneficio.')],
 mov=('Reponer sin cerrar la tienda','Pide entre cliente y cliente. Al llegar al Cash está preparado, y quien está lejos lo recibe en su puerta.'),
 pan='Lo que las tiendas ya han reservado frente a lo que tenéis en Córdoba, antes de comprar al proveedor.',
 f=[['Campañas con propuesta propia','Coste, precio recomendado y margen','Compra por cajas, displays y mínimos','Reposición de cada semana en un toque','Recogida en su Cash o envío','Catálogo por edades, fiestas y temáticas','Presupuesto para abrir tienda','Facturas en PDF'],
    ['Albarán y pedido listos antes de que lleguen','Presupuestos sin calcular a mano','Stock de los seis Cash y de Córdoba','Reservas de campaña con anticipo','Cambios de lo que no se vende','Alta de tiendas con validación vuestra'],
    ['Reservado frente a comprado','Tiendas que han dejado de reponer','Qué provincia compra qué','Marcas propias: vuestras patatas en cada pedido']],
 rol=[('Cash','Atiende, da precios y cobra a la vez','Entrega pedidos preparados y enseña novedades'),('Compras','Calcula la campaña con el año pasado','Compra con las reservas en la mano'),('Almacén de Córdoba','Reparte a los Cash','Reparte a los Cash y envía a tiendas lejanas'),('Dirección','Sabe lo que se vendió','Sabe lo que se va a vender')],
 calc=dict(q=40,p=1400,t=260,o=45,m=25,x=5,min=8,ce=25),pr=(100,6000,50),tr=(40,1000,10),
 mk=[('Más veces','es como crecieron los mayoristas con tienda online: sus clientes compraban más a menudo, no pedidos más grandes.','Adobe, informe B2B 2024, 22 mayoristas'),('59 %','de las empresas españolas gastaba más online que antes de la pandemia.','Sana Commerce, 2021'),('8 a 12 min','se va en cada pedido que se apunta y se teclea a mano.','Hobson & Company, vía TradeCentric, 2026')],
 fam='Empezamos por una campaña, con los 20 clientes que más compran en un Cash.',cie='¿Llegamos a tiempo para comuniones?'),
}
CH,EPP,RED=26.42,.02,.75
QA,QM=.7,25
def calc(c):
    on=c['p']*c['o']/100; h=on*c['min']/60; a=h*CH; b=on*EPP*c['ce']*RED; e=on*c['t']*c['x']/100*c['m']/100
    hq=c['q']*QA*QM/60; g=hq*CH; m=a+b+e+g; return dict(hq=hq,g=g,on=on,h=h,a=a,b=b,e=e,m=m,y=m*12)
def i0(x): return f'{round(x):,}'.replace(',','.')
def round_(y): return round(y/100)*100
def vals(k):
    c=X[k]['calc']; r=calc(c); mx=max(r['a'],r['b'],r['e'],r['g'])
    return dict(q=c['q'],fq=i0(c['q']),hq=i0(r['hq']),g=i0(r['g']*12)+' €',wg=f"{max(r['g']/mx*100,2):.0f}%",p=c['p'],t=c['t'],o=c['o'],m=c['m'],x=c['x'],fp=i0(c['p']),ft=i0(c['t'])+' €',fo=f"{c['o']} %",fm=f"{c['m']} %",fx=f"{c['x']} %",h=i0(r['h']),a=i0(r['a']*12)+' €',b=i0(r['b']*12)+' €',e=i0(r['e']*12)+' €',wa=f"{r['a']/mx*100:.0f}%",wb=f"{max(r['b']/mx*100,2):.0f}%",we=f"{r['e']/mx*100:.0f}%",y=i0(round_(r['y']))+' €',y1=i0(round_(r['y']*.5))+' €',y3=i0(round_(r['y']*2.5))+' €',on=i0(r['on']))
def im(n,alt,st=''): return f'<img src="{src(n)}" alt="{alt}" style="display: block; width: 100%; height: auto; {st}">'
def build(k):
    t=T[k]; x=X[k]; R=t['r']; plat=f"{x['pre']}-Plataforma.dc.html"
    H=lambda s,c='',mw=900: f'<h2 style="margin: 0; font-size: clamp(32px, 4vw, 54px); line-height: 1.03; letter-spacing: -0.038em; font-weight: 700; max-width: {mw}px; text-wrap: balance; {c}">{s}</h2>'
    Pp=lambda s,c='',mw=620: f'<p style="margin: 0; font-size: 19px; line-height: 1.5; max-width: {mw}px; {c}">{s}</p>'
    cta=lambda l,h,bg,fg,ex='': f'<a href="{h}" style="display: inline-flex; align-items: center; gap: 10px; background: {bg}; color: {fg}; text-decoration: none; font-weight: 600; font-size: 17px; padding: 0 26px; min-height: 56px; border-radius: {R if k!="tien" else 99}px; {ex}">{l}</a>'
    frame='border-radius: %dpx; box-shadow: 0 1px 0 rgba(0,0,0,.06), 0 30px 60px -28px rgba(0,0,0,.38); overflow: hidden; background: #fff'%max(R,8)
    phone='border-radius: 38px; border: 9px solid #14161A; overflow: hidden; box-shadow: 0 34px 60px -26px rgba(0,0,0,.55); background: #14161A; box-sizing: border-box'
    head=lambda fg,mu: f'<div style="display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; font-size: 16px; color: {fg}"><b>404 Growth</b><span style="color: {mu}">Propuesta para {x["n"]}</span></div>'
    h1=lambda c,sz='clamp(42px, 6.2vw, 88px)': f'<h1 style="margin: 0; font-size: {sz}; line-height: .98; letter-spacing: -0.045em; font-weight: 700; text-wrap: balance; {c}">{x["h1"]}</h1>'
    S0=x['s'][0][0]
    # ---- portada, distinta en cada sector
    if k=='obra':
        hero=f'''<section style="background: {t['dk']}; color: #fff; overflow: hidden"><div style="{MAX%'28px'}; padding-bottom: 0; display: flex; flex-direction: column; gap: 48px">{head('#fff',t['dkm'])}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(440px, 100%), 1fr)); gap: 36px 56px; align-items: end">{h1('','clamp(42px, 5vw, 70px)')}<div style="display: flex; flex-direction: column; gap: 26px; align-items: flex-start">{Pp(x['sub'],'color: '+t['dkm'])}<div style="display: flex; gap: 12px; flex-wrap: wrap">{cta('Reservar 30 minutos',BOOK,t['ac'],t['aci'])}{cta('Probar la plataforma',plat,'transparent','#fff','border: 1px solid rgba(255,255,255,.4); box-sizing: border-box')}</div></div></div>
<div style="position: relative; height: clamp(300px, 36vw, 500px)"><div style="position: absolute; left: 0; right: 12%; top: 0; {frame}">{im(f's-{k}-inicio.jpg','Pantalla de inicio de la plataforma del instalador')}</div><div style="position: absolute; right: 0; top: 9%; width: clamp(130px, 24%, 290px); {phone}">{im(f's-{k}-m1.jpg','La misma plataforma en el móvil, con un pedido para una obra')}</div></div></div></section>'''
    elif k=='ind':
        hero=f'''<section style="background: {t['dk']}; color: #fff"><div style="{MAX%'28px'}; padding-bottom: 88px; display: flex; flex-direction: column; gap: 52px">{head('#fff',t['dkm'])}
{h1('max-width: 1080px')}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(340px, 100%), 1fr)); gap: 40px; align-items: end"><div style="display: flex; flex-direction: column; gap: 26px; align-items: flex-start">{Pp(x['sub'],'color: '+t['dkm'])}<div style="display: flex; gap: 12px; flex-wrap: wrap">{cta('Reservar 30 minutos',BOOK,t['ac'],t['aci'])}{cta('Probar la plataforma',plat,'transparent','#fff','border: 1px solid rgba(255,255,255,.4); box-sizing: border-box')}</div></div>
<div style="position: relative; padding-bottom: 34px"><img src="{src('h-ind.jpg')}" alt="Una técnica de mantenimiento delante de un cuadro eléctrico, con una tableta en la mano" style="display: block; width: 100%; aspect-ratio: 16 / 10; object-fit: cover; object-position: 80% 50%; border-radius: 4px"><div style="position: absolute; left: 20px; bottom: 0; background: {t['ac']}; color: {t['ink']}; border-radius: 3px; padding: 14px 18px; font-size: 16px; line-height: 1.35; display: flex; gap: 12px; align-items: center">{ic('scan',28)}<span><b>Línea 2, llenadora</b><br>Faltan 2 repuestos. Salen hoy.</span></div></div></div></div></section>'''
    elif k=='host':
        hero=f'''<section style="background: #0B0A08 url('{src('h-host.jpg')}') 72% 30% / cover no-repeat; color: #fff"><div style="background: linear-gradient(90deg, rgba(8,8,6,.82) 0%, rgba(8,8,6,.6) 48%, rgba(8,8,6,.05) 78%)"><div style="{MAX%'28px'}; padding-bottom: 92px; min-height: 760px; display: flex; flex-direction: column; justify-content: space-between; gap: 80px">{head('#fff','#E6E1D6')}
<div style="display: flex; flex-direction: column; gap: 28px; align-items: flex-start; max-width: 700px">{h1('','clamp(42px, 5.8vw, 82px)')}{Pp(x['sub'],'color: #ECE8DE',580)}<div style="display: flex; gap: 12px; flex-wrap: wrap">{cta('Reservar 30 minutos',BOOK,'#fff',t['dk'])}{cta('Probar la plataforma',plat,'rgba(8,8,6,.35)','#fff','border: 1px solid rgba(255,255,255,.55); box-sizing: border-box')}</div></div></div></div></section>'''
    else:
        hero=f'''<section style="background: {t['ac']}; color: {t['ink']}; overflow: hidden"><div style="{MAX%'28px'}; padding-bottom: 72px; display: flex; flex-direction: column; gap: 52px">{head(t['ink'],t['ink'])}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 44px 60px; align-items: center"><div style="display: flex; flex-direction: column; gap: 28px; align-items: flex-start">{h1('','clamp(42px, 5.5vw, 78px)')}{Pp(x['sub'])}<div style="display: flex; gap: 12px; flex-wrap: wrap">{cta('Reservar 30 minutos',BOOK,t['ink'],'#fff')}{cta('Probar la plataforma',plat,'transparent',t['ink'],'border: 2px solid '+t['ink']+'; box-sizing: border-box')}</div></div>
<div style="position: relative; padding: 0 0 40px 0"><img src="{src('h-tien.jpg')}" alt="La dueña de una tienda de chuches revisa lo que falta con una tableta" style="display: block; width: 100%; aspect-ratio: 1 / 1.05; object-fit: cover; object-position: 82% 50%; border-radius: 36px"><div style="position: absolute; left: -14px; bottom: 0; background: #C81E2B; color: #fff; border-radius: 26px; padding: 20px 26px"><span style="font-size: 17px">Carnaval, si lo vende todo</span><div style="font-size: 50px; font-weight: 800; letter-spacing: -0.05em; line-height: 1.05">gana 191,35 €</div></div></div></div></div></section>'''
    # ---- antes y después
    def steps(L,c1,c2): return '<ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 22px">'+''.join(f'<li style="display: grid; grid-template-columns: clamp(64px, 9vw, 112px) minmax(0, 1fr); gap: 16px; font-size: 19px; line-height: 1.42"><b style="color: {c1}; font-variant-numeric: tabular-nums">{a}</b><span style="color: {c2}">{b}</span></li>' for a,b in L)+'</ol>'
    antes=f'''<section style="background: #fff"><div style="{MAX%PD}; display: flex; flex-direction: column; gap: 32px">{H(x['hoyT'])}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 28px"><div style="padding: 34px 0; border-top: 3px solid {t['line']}; display: flex; flex-direction: column; gap: 26px"><h3 style="margin: 0; font-size: 24px; letter-spacing: -0.02em; color: {t['mut']}">Hoy</h3>{steps(x['hoy'],t['mut'],t['mut'])}</div>
<div style="padding: 34px 36px; background: {t['soft']}; border-radius: {R}px; border-top: 3px solid {t['ac']}; box-sizing: border-box; display: flex; flex-direction: column; gap: 26px"><h3 style="margin: 0; font-size: 24px; letter-spacing: -0.02em">Con la plataforma</h3>{steps(x['man'],t['ink'],t['ink'])}</div></div></div></section>'''
    # ---- la plataforma
    a,b=x['s']
    def cap(h,p): return f'<div style="display: flex; flex-direction: column; gap: 12px"><h3 style="margin: 0; font-size: clamp(25px, 2.6vw, 34px); line-height: 1.1; letter-spacing: -0.03em; text-wrap: balance">{h}</h3><p style="margin: 0; font-size: 18px; line-height: 1.5; color: {t["mut"]}">{p}</p></div>'
    big=lambda s,alt: f'<div style="{frame}; flex: 999 1 620px; min-width: 0"><img src="{src(f"s-{k}-{s}.jpg")}" alt="{alt}" style="display: block; width: 100%; aspect-ratio: 1280 / 700; object-fit: cover; object-position: 50% 0"></div>'
    duo=lambda *L: '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 40px 36px; align-items: start">'+''.join(f'<div style="display: flex; flex-direction: column; gap: 22px"><div style="{frame}"><img src="{src(f"s-{k}-{s_}.jpg")}" alt="{h_}" style="display: block; width: 100%; aspect-ratio: 1280 / 760; object-fit: cover; object-position: 50% 0"></div>{cap(h_,p_)}</div>' for s_,h_,p_ in L)+'</div>'
    plata=f'''<section style="background: {t['bg']}"><div style="{MAX%PD}; display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; justify-content: space-between; align-items: end; gap: 28px; flex-wrap: wrap">{H('Así quedaría la plataforma de '+x['n'],'',760)}{cta('Probarla ahora '+ic('arrow',20),plat,t['dk'],'#fff')}</div>
{duo((a[0],a[1],a[2]),(b[0],b[1],b[2]))}
<div style="background: {t['dk'] if k!='tien' else '#C81E2B'}; color: #fff; border-radius: {max(R,8)+8}px; padding: 0 clamp(20px, 4vw, 64px); box-sizing: border-box; display: flex; flex-wrap: wrap; gap: 32px 64px; align-items: center; overflow: hidden"><div style="flex: 1 1 340px; padding: 52px 0; display: flex; flex-direction: column; gap: 14px"><h3 style="margin: 0; font-size: clamp(28px, 3.2vw, 42px); line-height: 1.05; letter-spacing: -0.035em; text-wrap: balance">{x['mov'][0]}</h3><p style="margin: 0; font-size: 19px; line-height: 1.5; color: {t['dkm'] if k!='tien' else '#fff'}">{x['mov'][1]}</p></div>
<div style="flex: 1 1 420px; display: flex; gap: 24px; justify-content: center; padding-top: 44px; height: clamp(340px, 30vw, 420px); box-sizing: border-box"><div style="flex: 0 1 270px; min-width: 0; align-self: flex-start; {phone}">{im(f's-{k}-m1.jpg','Pedido en el móvil')}</div><div style="flex: 0 1 270px; min-width: 0; align-self: flex-start; margin-top: 56px; {phone}">{im(f's-{k}-m2.jpg','Pedido confirmado en el móvil')}</div></div></div>
{duo(('albaran','El albarán, ya hecho','Con su tarifa, su crédito y el hueco de cada artículo. Se imprime o pasa a vuestro programa.'),('panel','Y por dentro, lo que hoy no veis',x['pan']))}
<p style="margin: -16px 0 0; font-size: 15px; color: {t['mut']}">Clientes, precios, referencias y cifras de las pantallas son de ejemplo.</p></div></section>'''
    # ---- presupuestos
    pq=PS[k]; dark=k=='tien'
    pt=[('Lo describe o adjunta su lista','Y ajusta cuatro preguntas. El importe cambia al momento.'),('Exacto porque el precio es vuestro','Sale de su tarifa, con vuestros descuentos. Lo que falta en el catálogo se marca, no se inventa.'),('Vuestro comercial entra al final','Cuando el cliente acepta. Los que no se aceptan no le han costado nada.')]
    pre=f'''<section style="background: {t['soft']}"><div style="{MAX%PD}; display: flex; flex-direction: column; gap: 36px"><div style="display: flex; flex-direction: column; gap: 14px">{H(pq[0].replace(' €','&nbsp;€'),'',1176)}{Pp(pq[1],'',760)}</div>
<div style="display: flex; flex-wrap: wrap; gap: 32px 48px; align-items: center"><div style="{frame}; flex: 999 1 640px; min-width: 0"><img src="{src(f's-{k}-presu.jpg')}" alt="Presupuesto hecho en la plataforma, con cada artículo, su precio y el total" style="display: block; width: 100%; height: auto"></div><div style="flex: 1 1 280px; display: flex; flex-direction: column; gap: 26px">'''+''.join(f'<div><h3 style="margin: 0 0 6px; font-size: 24px; line-height: 1.12; letter-spacing: -0.028em; text-wrap: balance">{h}</h3><p style="margin: 0; font-size: 18px; line-height: 1.48">{d}</p></div>' for h,d in pt)+f'''{cta('Probarlo '+ic('arrow',20),plat,t['dk'],'#fff','align-self: flex-start; box-sizing: border-box')}</div></div></div></section>'''
    # ---- funciones
    li=lambda L: '<ul style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column">'+''.join(f'<li style="display: flex; gap: 12px; font-size: 18px; line-height: 1.35; padding: 9px 0; border-bottom: 1px solid {t["line"]}"><span style="color: {t["lk"]}; padding-top: 1px">{ic("check",20,w=2.4)}</span>{z}</li>' for z in L)+'</ul>'
    fun=f'''<section style="background: #fff"><div style="{MAX%PD}; display: flex; flex-direction: column; gap: 34px">{H('Todo lo que hace')}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(310px, 100%), 1fr)); gap: 40px 48px; align-items: start">'''+''.join(f'<div><h3 style="margin: 0 0 10px; font-size: 24px; letter-spacing: -0.025em">{h}</h3>{li(L)}</div>' for h,L in zip((f'Para vuestros {x["cli"]}','Para vuestro equipo','Para dirección'),x['f']))+'</div></div></section>'
    # ---- organización
    ps=[('user','Pide',x['quien'][0].upper()+x['quien'][1:]+', a cualquier hora'),('check','Se comprueba','Su tarifa y su crédito, sin que nadie lo mire'),('doc','Sale el albarán','Hecho, con sus precios y su hueco de almacén'),('box','Se prepara','El almacén confirma lo que hay y lo que falta'),('truck','Se entrega y se factura','Con el albarán y la factura en su cuenta')]
    org=f'''<section style="background: {t['bg']}"><div style="{MAX%PD}; display: flex; flex-direction: column; gap: 42px">{H('Cómo se organiza')}
<ol style="list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(200px, 100%), 1fr)); gap: 28px 22px">'''+''.join(f'<li style="display: flex; flex-direction: column; gap: 12px"><div style="display: flex; align-items: center; gap: 14px"><span style="width: 56px; height: 56px; flex: none; border-radius: {min(R*2,99) if k!="ind" else 4}px; background: {t["ac"]}; color: {t["aci"]}; display: grid; place-items: center">{ic(i,27)}</span><span style="flex: 1; height: 2px; background: {t["line"] if n<4 else "transparent"}"></span></div><b style="font-size: 20px; letter-spacing: -0.02em">{h}</b><span style="font-size: 17px; line-height: 1.42; color: {t["mut"]}">{d}</span></li>' for n,(i,h,d) in enumerate(ps))+f'''</ol>
<div style="overflow-x: auto"><div style="min-width: 640px; background: #fff; border: 1px solid {t['line']}; border-radius: {R}px; padding: 10px 14px">{table(t,[('Quién',22),('Hoy',39),('Con la plataforma',39)],[(f'<span style="font-size: 19px">{a}</span>',f'<span style="color: {t["mut"]}">{b}</span>',f'<b style="font-weight: 600">{c}</b>') for a,b,c in x['rol']],fs=18,pad='13px 14px')}</div></div>
<div style="display: flex; flex-direction: column; gap: 22px; padding-top: 6px"><div style="display: flex; flex-direction: column; gap: 10px"><h3 style="margin: 0; font-size: 28px; letter-spacing: -0.03em">El stock, con el programa que ya tenéis</h3>{Pp('Nadie paga en la web: cada pedido sale como albarán y vuestro almacén lo confirma. Por eso el stock no tiene que cuadrar al segundo, y no hay que cambiar de programa.','color: '+t['mut'],820)}</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(280px, 100%), 1fr)); gap: 24px 32px">'''+''.join(f'<div style="border-top: 3px solid {t["ac"] if j==0 else t["line"]}; padding-top: 14px; font-size: 17px; line-height: 1.45"><b style="font-size: 19px; letter-spacing: -0.015em">{h}</b><br><span style="color: {t["mut"]}">{d}</span></div>' for j,(h,d) in enumerate((('Un fichero al día','Así empezamos, con cualquier programa: catálogo, tarifas y stock de esa mañana.'),('Un fichero cada hora','Lo mismo, sin que nadie lo exporte. El stock se ve casi al momento.'),('Conectada','Si vuestro programa lo permite, el albarán entra solo y el stock baja al servir.'))))+f'''</div></div></div></section>'''
    # ---- retorno
    c=x['calc']; dk=t['dk']; dkm=t['dkm']; ac=t['ac'] if k!='host' else '#8FE0A9'
    def sl(l,key,mn,mx,st): return f'<label style="display: flex; flex-direction: column; gap: 6px; font-size: 17px"><span style="display: flex; justify-content: space-between; gap: 14px"><span>{l}</span><b style="font-variant-numeric: tabular-nums; white-space: nowrap">{{{{f{key}}}}}</b></span><input type="range" min="{mn}" max="{mx}" step="{st}" value="{{{{{key}}}}}" onInput="{{{{s{key}}}}}" onChange="{{{{s{key}}}}}" style="width: 100%; height: 30px; accent-color: {ac}; cursor: pointer; margin: 0"></label>'
    def ln(l,d,v,w): return f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px; font-size: 18px"><b style="font-weight: 600">{l}</b><b style="font-size: 24px; letter-spacing: -0.025em; font-variant-numeric: tabular-nums; white-space: nowrap">{{{{{v}}}}}</b></div><div style="height: 8px; border-radius: 9px; background: rgba(255,255,255,.16)"><div style="height: 8px; border-radius: 9px; background: {ac}; width: {{{{{w}}}}}"></div></div><span style="font-size: 16px; line-height: 1.4; color: {dkm}">{d}</span></div>'
    ret=f'''<section style="background: {dk}; color: #fff"><div style="{MAX%PD}; display: flex; flex-direction: column; gap: 42px"><div style="display: flex; flex-direction: column; gap: 14px">{H('Lo que vuelve al año')}{Pp('Poned vuestros números. Los que veis los hemos supuesto nosotros.','color: '+dkm,760)}</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 52px 72px; align-items: start"><div style="display: flex; flex-direction: column; gap: 24px">{sl('Pedidos al mes por teléfono, WhatsApp o comercial','p',*x['pr'])}{sl('Presupuestos que hacéis a mano cada mes','q',0,600,10)}{sl('Importe medio de cada pedido','t',*x['tr'])}{sl('Pedidos que pasan a la plataforma','o',5,80,5)}{sl('Vuestro margen bruto','m',5,50,1)}{sl('Lo que compra de más quien pide online','x',0,15,1)}</div>
<div style="display: flex; flex-direction: column; gap: 30px"><div><span style="font-size: 18px; color: {dkm}">Cada año, con la plataforma en marcha</span><div style="font-size: clamp(56px, 7.4vw, 104px); font-weight: 800; letter-spacing: -0.06em; line-height: 1; color: {ac}; font-variant-numeric: tabular-nums">{{{{y}}}}</div></div>
{ln('Tiempo que deja de irse en teclear','{{h}} horas al mes para vender o preparar','a','wa')}{ln('Presupuestos que ya no se calculan a mano','{{hq}} horas de comercial al mes','g','wg')}{ln('Margen de lo que compran de más','{{on}} pedidos online al mes, algo más grandes o más frecuentes','e','we')}{ln('Errores que no hay que arreglar','Portes, abonos y devoluciones','b','wb')}</div></div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(300px, 100%), 1fr)); gap: 1px; background: rgba(255,255,255,.2); border-radius: {R}px; overflow: hidden">'''+''.join(f'<div style="background: {t["dk2"]}; padding: 26px 28px"><span style="font-size: 17px; color: {dkm}">{l}</span><div style="font-size: 38px; font-weight: 700; letter-spacing: -0.04em; margin-top: 4px; font-variant-numeric: tabular-nums">{v}</div></div>' for l,v in (('Primer año, mientras se van pasando','{{y1}}'),('A partir del segundo','{{y}}'),('Suma de tres años','{{y3}}')))+f'''</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr)); gap: 20px 72px; font-size: 16px; line-height: 1.5; color: {dkm}"><p style="margin: 0"><b style="color: #fff">De dónde salen las cuentas.</b> {c['min']} minutos menos por pedido{' (un pedido manual lleva de 8 a 12, según Hobson & Company)' if c['min']==8 else ', la mitad de lo que se suele medir, porque aquí los pedidos son cortos'}. La hora de trabajo, a 26,42 €, la media del INE en el tercer trimestre de 2026. Un 2 % de pedidos con error (APQC, citada por Conexiom, da entre el 1 y el 3 %), a {c['ce']} € cada uno, y tres de cada cuatro evitados. Los presupuestos, a 25 minutos cada uno, y 7 de cada 10 sin ayuda. El coste del error y los presupuestos son cálculos nuestros.</p><p style="margin: 0"><b style="color: #fff">Lo que conviene saber.</b> El tiempo solo es dinero si se dedica a vender o evita una contratación. El primer año contamos la mitad. No está restado lo que cuesta la plataforma: os damos el precio cerrado en la llamada, para compararlo con esta cifra.</p></div></div></section>'''
    # ---- mercado + puesta en marcha + dudas + cierre
    mk=f'''<section style="background: #fff"><div style="{MAX%PD}; display: flex; flex-direction: column; gap: 34px">{H('Los demás ya han empezado')}<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(300px, 100%), 1fr)); gap: 40px 48px">'''+''.join(f'<div style="display: flex; flex-direction: column; gap: 10px"><b style="font-size: 58px; letter-spacing: -0.055em; line-height: 1">{a}</b><span style="font-size: 19px; line-height: 1.45">{b}</span><span style="font-size: 15px; color: {t["mut"]}">{c_}</span></div>' for a,b,c_ in x['mk'])+'</div></div></section>'
    ph=[('Semanas 1 y 2','Datos','Un fichero con catálogo, tarifas, clientes y stock, y vuestros presupuestos más repetidos.'),('Semanas 3 a 6','Montaje','La plataforma con vuestra marca, el presupuestador y el primer albarán.'),('Semanas 7 y 8','Prueba con 20 clientes',x['fam']),('Semanas 9 y 10','Apertura','Alta del resto por WhatsApp, con un QR en cada albarán.')]
    pm=f'''<section style="background: {t['bg']}"><div style="{MAX%PD}; display: flex; flex-direction: column; gap: 36px">{H('En diez semanas, abierta')}
<ol style="list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(250px, 100%), 1fr)); gap: 32px 28px">'''+''.join(f'<li style="border-top: 4px solid {t["ac"]}; padding-top: 18px; display: flex; flex-direction: column; gap: 8px"><span style="font-size: 16px; color: {t["mut"]}">{a}</span><b style="font-size: 23px; letter-spacing: -0.025em">{b}</b><span style="font-size: 17px; line-height: 1.45; color: {t["mut"]}">{c_}</span></li>' for a,b,c_ in ph)+f'''</ol>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(250px, 100%), 1fr)); gap: 32px 28px; padding-top: 16px">'''+''.join(f'<div style="display: flex; flex-direction: column; gap: 8px"><h3 style="margin: 0; font-size: 21px; line-height: 1.2; letter-spacing: -0.02em">{q}</h3><p style="margin: 0; font-size: 17px; line-height: 1.45; color: {t["mut"]}">{r}</p></div>' for q,r in (('¿Y nuestros comerciales?','Cada cliente sigue siendo de su comercial, y lo que pide online cuenta para él. Deja de calcular presupuestos que quizá no salgan y visita a quien compra menos.'),('¿Y si un presupuesto sale mal?','La inteligencia artificial entiende lo que piden. Los precios y las sumas salen de vuestra tarifa. Si algo no está en el catálogo, lo marca, y nada se sirve hasta que lo confirma una persona.'),('¿Verán los precios los demás?','No. Sin usuario no se ve ningún precio, y cada cliente ve solo el suyo.'),('¿Qué necesitáis de nosotros?','Una persona que conozca el catálogo, dos horas a la semana. Con ella escribimos qué lleva cada tipo de presupuesto.')))+'</div></div></section>'
    fg=t['aci']; 
    ci=f'''<section style="background: {t['ac']}; color: {fg}; flex: 1 0 auto"><div style="{MAX%PD}; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: end; gap: 36px"><div style="display: flex; flex-direction: column; gap: 18px; max-width: 800px">{H(x['cie'])}<p style="margin: 0; font-size: 20px; line-height: 1.45">30 minutos por videollamada con Christian Silva, de 404 Growth. Salís con la cuenta hecha y el precio cerrado.</p></div>{cta('Reservar 30 minutos',BOOK,t['dk'],'#fff')}</div></section>'''
    body=f'<div style="font-family: {F}; color: {t["ink"]}; background: #fff; min-height: 100vh; display: flex; flex-direction: column; -webkit-font-smoothing: antialiased">{hero}{antes}{plata}{pre}{fun}{org}{ret}{pm}{ci}</div>'
    st=', '.join(f'{q}:{c[q]}' for q in 'qptomx')
    logic=f"""class Component extends DCLogic {{
state = {{ {st} }};
renderVals() {{
const s=this.state, MIN={c['min']}, HORA=26.42, ERR=0.02, COSTE={c['ce']}, EVITA=0.75;
const f=(n)=>String(Math.round(n)).replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,'.');
const r=(n)=>f(Math.round(n/100)*100)+' €';
const on=s.p*s.o/100, h=on*MIN/60, a=h*HORA, hq=s.q*0.7*25/60, g=hq*HORA, b=on*ERR*COSTE*EVITA, e=on*s.t*s.x/100*s.m/100, y=(a+b+e+g)*12, mx=Math.max(a,b,e,g,1);
const set=(k)=>(ev)=>this.setState({{[k]:Number(ev.target.value)}});
return {{
q:s.q, sq:set('q'), fq:f(s.q), hq:f(hq), g:f(g*12)+' €', wg:Math.max(2,Math.round(g/mx*100))+'%', p:s.p, t:s.t, o:s.o, m:s.m, x:s.x, sp:set('p'), st:set('t'), so:set('o'), sm:set('m'), sx:set('x'),
fp:f(s.p), ft:f(s.t)+' €', fo:s.o+' %', fm:s.m+' %', fx:s.x+' %',
h:f(h), on:f(on), a:f(a*12)+' €', b:f(b*12)+' €', e:f(e*12)+' €',
wa:Math.round(a/mx*100)+'%', wb:Math.max(2,Math.round(b/mx*100))+'%', we:Math.round(e/mx*100)+'%',
y:r(y), y1:r(y*0.5), y3:r(y*2.5)
}};
}}
}}"""
    return body,logic
W=1440
HH={}
try: HH=json.load(open('/home/claude/b2b/heights.json'))
except Exception: pass
DCS={}
for k in X:
    b,l=build(k); DCS[k]=dc('Propuesta para '+X[k]['n'],T[k],b,l,W,HH.get(k,8000))
if __name__=='__main__':
    import sys
    from shot import run
    for k in X: print(k,vals(k))
    ks=sys.argv[1:] or list(X)
    run([(f'pr-{k}',DCS[k],vals(k),1440,None) for k in ks],'out',1,82)
    run([(f'prm-{k}',DCS[k],vals(k),390,None) for k in ks],'out',1,80)
