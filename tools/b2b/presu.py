"""Presupuestador: la misma cuenta en JS (lienzo) y en Python (capturas).
Las fórmulas valen en los dos: n = unidades, a/b/c = respuestas, q = cantidad de la línea."""
from lib import *
import math
Z={
'obra':dict(
 h='Cuéntanos la obra. Te damos el precio.',sub='Con tu Tarifa B, a cualquier hora y sin esperar al comercial.',ph='28 viviendas en Galdakao. Un baño por vivienda, caldera de gas individual y 6 radiadores en cada una.',
 up='Adjuntar mediciones',go='Hacer el presupuesto',num='P-26-0418',cli='Instalaciones Arrieta, Tarifa B',val='Válido hasta el 12 de enero',tit='28 viviendas en Galdakao',
 ex=[('Un chalet con aerotermia','Un chalet con aerotermia, dos baños y 8 radiadores.',(1,1,2,8)),('Promoción de 64 viviendas','64 viviendas con dos baños, caldera individual y 6 radiadores en cada una.',(64,0,2,6))],
 n=('Viviendas',28,1,300,1),qs=[('a','Calefacción',[('Caldera de gas',0),('Aerotermia',1)],0),('b','Baños por vivienda',[('1',1),('2',2)],1),('c','Radiadores por vivienda',[('5',5),('6',6),('8',8)],6)],
 cap=[('Calefacción',[('Caldera mural de condensación 24 kW','CM-24C','n*(a==0)','962'),('Bomba de calor aire-agua 8 kW','BC-08A','n*(a==1)','2874.3'),('Depósito de agua caliente 200 l','AC-200','n*(a==1)','742'),('Vaso de expansión 18 l','VE-18','n*(a==1)','21.45'),('Radiador panel 600 × 1000','RP-61','n*c','97.9'),('Llave termostática y detentor','LT-15','n*c','18.6'),('Termostato programable','TP-02','n','62.4')]),
  ('Fontanería',[('Tubo multicapa 20 × 2, rollo 100 m','MC-20','ceil(n*(1+b*0.5))','79'),('Racores de prensar 20 mm, bolsa de 10','RC-20','n*(2+b*2)','23')]),
  ('Baño',[('Lavabo e inodoro completos','SB-40','n*b','256'),('Monomando de lavabo','GR-110','n*b','48.95'),('Monomando de ducha','GR-140','n*b','71.2')])],
 rule=(30000,4,'Descuento de obra, desde 30.000 €'),iva=21,
 sup=['Por vivienda, un rollo de tubo y 2 bolsas de racores. Por baño, medio rollo y 2 bolsas más.','Entrega por plantas: el material no llega todo el mismo día.'],
 fal='Salida de humos: depende de la cubierta. La mide Iker si aceptas.',ok='Iker revisa hoy el presupuesto y te confirma las entregas por plantas.',who='Iker'),
'ind':dict(
 h='Describe lo que quieres automatizar.',sub='Sale el material completo, con vuestras condiciones de 2027.',ph='Automatizar 12 cintas transportadoras con motor de 2,2 kW. Una pantalla para todas y el armario montado.',
 up='Adjuntar esquema o lista',go='Hacer el presupuesto',num='OF-2631',cli='Conservas Ría Norte, condiciones 2027',val='Válido hasta el 28 de enero',tit='12 cintas transportadoras',
 ex=[('Una cinta de prueba','Una cinta de prueba con pantalla, solo el material.',(1,0,0,0)),('Nave nueva, 40 cintas','40 cintas transportadoras, armarios montados y una pantalla por armario.',(40,0,1,1))],
 n=('Cintas',12,1,200,1),qs=[('a','Cómo detecta la pieza',[('Fotocélula',0),('Sensor inductivo',1)],0),('b','Pantallas',[('Una para todas',0),('Una por armario',1)],0),('c','Armario',[('Montado y probado',1),('Solo material',0)],1)],
 cap=[('Control',[('Autómata compacto, 24 E/S','LG-PLC24','ceil(n/4)','312'),('Pantalla HMI 7"','LG-HMI07','1+b*(ceil(n/4)-1)','428'),('Fuente de alimentación 24 V, 10 A','LG-FA24','ceil(n/4)','96')]),
  ('En cada cinta',[('Variador de frecuencia 2,2 kW','LG-VF22','n','386-(q>=5)*23.2-(q>=10)*19.3'),('Contactor tripolar 25 A','LG-CT25','n','34.9'),('Fotocélula réflex 4 m','LG-FR04','n*2*(a==0)','61.5'),('Sensor inductivo M12, PNP','LG-SI12P','n*2*(a==1)','27.4'),('Seta de emergencia en caja','LG-SE40','n','29.8')]),
  ('Armarios',[('Armario metálico con placa de montaje','LG-AR80','ceil(n/4)','284'),('Montaje, cableado y prueba','LG-MO01','ceil(n/4)*c','640')])],
 rule=(20000,3,'Descuento por volumen, desde 20.000 €'),iva=21,
 sup=['Un autómata de 24 entradas y salidas lleva hasta 4 cintas.','El precio del variador baja a partir de 5 y de 10 unidades.'],
 fal='Programación y puesta en marcha: la valora Marta después de ver la línea.',ok='Marta revisa hoy la lista y te propone fecha para ver la línea.',who='Marta'),
'host':dict(
 h='¿Montas algo grande? Dinos para cuántos.',sub='Fiestas, bodas o una apertura. Bebida, frío y grifos, con tu precio.',ph='Barra de la fiesta mayor. 1.500 personas por noche, dos noches y tres barras.',
 up='Adjuntar una lista',go='Hacer el presupuesto',num='E-26-077',cli='Bar La Marina, Badalona',val='Válido hasta el 12 de enero',tit='Fiesta mayor, 1.500 personas por noche',
 ex=[('Una boda','Barra libre de una boda para 200 personas, una noche y una barra.',(200,1,1,0)),('Festival de tres noches','Festival de tres noches, 4.000 personas por noche y cuatro barras.',(4000,3,4,1))],
 n=('Personas por noche',1500,50,10000,50),qs=[('a','Noches',[('1',1),('2',2),('3',3)],2),('b','Barras',[('1',1),('3',3),('4',4)],3),('c','Vasos',[('Reutilizables',1),('Los pones tú',0)],1)],
 cap=[('Bebida',[('Barril de cerveza, 30 litros','CE-30','ceil(n*a/60)','78.5'),('Refresco de cola, caja de 24','RE-24','ceil(n*a/40)','17.8'),('Tónica 20 cl, caja de 24','TO-24','ceil(n*a/160)','15.6'),('Agua mineral 1,5 l, pack de 6','AG-06','ceil(n*a/45)','2.4')]),
  ('Frío y servicio',[('Grifo portátil con CO₂, alquiler','GP-02','b*2','65'),('Arcón frigorífico, alquiler','AF-01','b','110'),('Hielo, saco de 2 kg','HI-02','ceil(n*a/8)','1.1')]),
  ('Vasos',[('Vaso reutilizable de 40 cl','VR-40','n*a*c','0.32')])],
 rule=(5000,3,'Descuento de evento, desde 5.000 €'),iva=0,
 sup=['Medio litro de cerveza por persona y noche, y un refresco para seis de cada diez.','Las cajas y los barriles que vuelvan cerrados se abonan.'],
 fal='Fianza de barriles y arcones: se paga al cargar y se devuelve al recoger.',ok='Núria revisa hoy el pedido y te confirma el camión y las horas de carga.',who='Núria'),
'tien':dict(
 h='¿Abres tienda? Te la llenamos.',sub='Dinos los metros y qué vas a vender. Sale el pedido entero, con tu precio.',ph='Abro una tienda de chuches y fiesta de 60 metros. Necesito también los expositores.',
 up='Adjuntar una lista',go='Hacer el presupuesto',num='T-26-152',cli='Kiosco Pepi, segunda tienda',val='Válido hasta el 12 de enero',tit='Tienda nueva de 60 m²',
 ex=[('Un rincón de 10 m²','Un rincón de chuches de 10 metros en mi papelería.',(10,0,1,0)),('Local de 150 m²','Local de 150 metros con chuches, fiesta y campaña de carnaval.',(150,1,1,1))],
 n=('Metros de tienda',60,5,500,5),qs=[('a','Qué vendes',[('Chuches',0),('Chuches y fiesta',1)],1),('b','Expositores',[('Sí',1),('Ya tengo',0)],1),('c','Campaña de carnaval',[('Sí',1),('No',0)],1)],
 cap=[('Chuches y picoteo',[('Gominolas surtidas, cubo de 2 kg','GO-02','ceil(n*1.2)','9.8'),('Caramelos, 10 bolsas de 1 kg','CA-10','ceil(n*0.3)','24'),('Piruletas redondas, expositor de 100','PI-100','ceil(n*0.3)','11.5'),('Patatas fritas 150 g, caja de 12','PA-12','ceil(n*0.8)','12.6'),('Monedas de chocolate, 24 mallas','MO-24','ceil(n*0.15)','20.4')]),
  ('Fiesta y carnaval',[('Globos surtidos, 10 bolsas de 25','GL-10','ceil(n*0.4)*a','13.5'),('Platos y vasos de fiesta, 6 juegos','PL-06','ceil(n*0.4)*a','10.8'),('Antifaces de carnaval, caja de 12','AN-12','ceil(n*0.25)*c','15'),('Cañón de confeti, caja de 12','CO-12','ceil(n*0.15)*c','16.2')]),
  ('Mobiliario',[('Expositor de 24 cubetas con pinzas','EX-24','ceil(n/12)*b','420'),('Gancho y balda para bolsas, módulo','GB-01','ceil(n/8)*b','96')])],
 rule=(3000,5,'Descuento de apertura, desde 3.000 €'),iva=0,
 sup=['Las cajas por metro salen de tiendas parecidas que ya nos compran.','Lo de carnaval que siga cerrado se cambia hasta el 28 de febrero.'],
 fal='Rótulo y montaje de los muebles: no los vendemos, así que no están en el precio.',ok='Rafa revisa hoy el pedido y te llama para fijar el día de la entrega.',who='Rafa'),
}
CSS='''.zg{display:grid;grid-template-columns:minmax(0,1fr) 64px 92px 108px;gap:2px 12px}
@container (max-width:520px){.zg{grid-template-columns:auto 1fr auto}.zg>:first-child{grid-column:1/-1}.zg>:nth-child(2)::after{content:' ×'}.zg.zh{display:none}}
'''
def comp(k,v=None):
    z=Z[k]; v=v or (z['n'][1],)+tuple(q[3] for q in z['qs']); d=dict(n=v[0],a=v[1],b=v[2],c=v[3],ceil=math.ceil)
    L=[];C=[]
    for _,ls in z['cap']:
        s=0
        for _,_,q,p in ls:
            Q=int(eval(q,{},d)); P=float(eval(p,{},dict(d,q=Q))); L.append((Q,P,round(Q*P,2))); s+=L[-1][2]
        C.append(s)
    s=sum(C); dt=round(s*z['rule'][1]/100,2) if s>=z['rule'][0] else 0; b=s-dt; iv=round(b*z['iva']/100,2)
    return dict(L=L,C=C,s=s,d=dt,b=b,iv=iv,t=b+iv,v=v)
def es(q): return f'{q:,}'.replace(',','.')
def onc(k): return '#1C1A17' if k=='tien' else T[k]['dk']
def html(k,kind='p'):
    t=T[k]; z=Z[k]; R=t['r']; card=lambda x,st='': f'<div style="background: #fff; border: 1px solid {t["line"]}; border-radius: {R}px; min-width: 0; {st}">{x}</div>'
    main=lambda l,go,st='': btn(t,l,go,'d' if k=='tien' else 'p',st+('; border-radius: 99px' if k=='tien' else ''))
    A=f'''<div style="display: flex; flex-direction: column; gap: 22px; max-width: 860px; padding: 26px 0 60px">
<div><h1 style="margin: 0; font-size: 42px; line-height: 1.05; letter-spacing: -0.035em">{z['h']}</h1><p style="margin: 10px 0 0; font-size: 19px; line-height: 1.45; color: {t['mut']}">{z['sub']}</p></div>
{card(f'<label style="display: block"><span style="position: absolute; width: 1px; height: 1px; overflow: hidden">Describe lo que necesitas</span><textarea rows="4" onInput="{{{{zTx}}}}" style="display: block; width: 100%; box-sizing: border-box; border: 0; resize: vertical; font: inherit; font-size: 20px; line-height: 1.5; color: {t["ink"]}; background: transparent; padding: 22px 24px; min-height: 130px; border-radius: {R}px" value="{{{{zt}}}}"></textarea></label><div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: space-between; padding: 12px 16px 16px">{btn(t,z["up"],None,"s",icon="doc")}{main(z["go"],"zGo","min-height: 48px; font-size: 16px")}</div>','border: 2px solid '+onc(k))}
<div style="display: flex; gap: 10px; flex-wrap: wrap; align-items: center"><span style="font-size: 16px; color: {t['mut']}">O prueba con:</span>{''.join(btn(t,e[0],f'zE{i}','s','background: #fff'+('; border-radius: 99px' if k in ('host','tien') else '')) for i,e in enumerate(z['ex']))}</div></div>'''
    nl=z['n'][0]
    stp=f'''<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px"><span style="font-size: 16px; font-weight: 600">{nl}</span><span style="display: inline-flex; align-items: center; border: 1px solid #A9AFB6; border-radius: {min(R,14)}px; background: #fff"><button type="button" onClick="{{{{zM}}}}" aria-label="Menos {nl.lower()}" style="width: 44px; height: 44px; border: 0; background: none; color: {t['ink']}; cursor: pointer; display: grid; place-items: center">{ic('minus',18)}</button><b style="min-width: 52px; text-align: center; font-size: 18px; font-variant-numeric: tabular-nums">{{{{zN}}}}</b><button type="button" onClick="{{{{zP}}}}" aria-label="Más {nl.lower()}" style="width: 44px; height: 44px; border: 0; background: none; color: {t['ink']}; cursor: pointer; display: grid; place-items: center">{ic('plus',18)}</button></span></div>'''
    def ask(q): 
        v,l,o,_=q
        return f'<div role="group" aria-label="{l}" style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 16px; font-weight: 600">{l}</span><div style="display: flex; gap: 8px; flex-wrap: wrap">'+''.join(f'<button type="button" onClick="{{{{z{v}{j}}}}}" aria-pressed="{{{{zs{v}{j}}}}}" style="flex: 1 1 auto; min-height: 44px; padding: 0 14px; font: inherit; font-size: 15px; font-weight: 600; cursor: pointer; border-radius: {min(R,14)}px; border: 1px solid {{{{zl{v}{j}}}}}; background: {{{{zb{v}{j}}}}}; color: {{{{zc{v}{j}}}}}">{a}</button>' for j,(a,_) in enumerate(o))+'</div></div>'
    num='text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap'
    rows='';i=0
    for ci,(cn,ls) in enumerate(z['cap']):
        r=''
        for d,ref,_,_ in ls:
            r+=sc(f'zv{i}',f'<div role="row" class="zg" style="padding: 8px 0; border-top: 1px solid {t["line"]}; font-size: 15px; line-height: 1.35"><span role="cell">{d} <span style="color: {t["mut"]}; font-size: 13px; white-space: nowrap">{ref}</span></span><span role="cell" style="{num}">{{{{zq{i}}}}}</span><span role="cell" style="{num}">{{{{zu{i}}}}}</span><b role="cell" style="{num}; font-weight: 600">{{{{zi{i}}}}}</b></div>'); i+=1
        rows+=sc(f'zk{ci}',f'<div role="rowgroup" style="padding-top: 14px"><div role="row" style="display: flex; justify-content: space-between; gap: 12px; padding-bottom: 7px; font-size: 17px; font-weight: 700"><span role="cell">{cn}</span><span role="cell" style="{num}">{{{{zg{ci}}}}}</span></div>{r}</div>')
    tl=lambda a,b,st='': f'<div style="display: flex; justify-content: space-between; gap: 14px; font-size: 16px; padding: 4px 0; {st}"><span>{a}</span><span style="{num}">{b}</span></div>'
    tot=sc('zD',tl(z['rule'][2]+f' (−{z["rule"][1]} %)','−{{zd}}',f'color: {OK[1]}; font-weight: 600'))
    if z['iva']: tot+=tl('Base','{{zB}}')+tl(f'IVA {z["iva"]} %','{{zI}}')
    big='Total' if z['iva'] else 'Total, sin IVA'
    doc=f'''<div style="display: flex; justify-content: space-between; gap: 18px; flex-wrap: wrap; align-items: flex-start"><div style="flex: 1 1 260px"><h2 style="margin: 0; font-size: 25px; line-height: 1.15; letter-spacing: -0.025em">{{{{zT}}}}</h2><p style="margin: 5px 0 0; font-size: 15px; color: {t['mut']}">{z['cli']}</p></div><div style="text-align: right; font-size: 14px; line-height: 1.5; color: {t['mut']}">Presupuesto <b style="color: {t['ink']}">{z['num']}</b><br>{z['val']}</div></div>
<div role="table" aria-label="Detalle del presupuesto"><div role="row" class="zg zh" style="padding: 16px 0 0; font-size: 13px; font-weight: 600; color: {t['mut']}"><span role="columnheader">{"Material" if k in ("obra","ind") else "Producto"}</span><span role="columnheader" style="text-align: right">Cantidad</span><span role="columnheader" style="text-align: right">Tu precio</span><span role="columnheader" style="text-align: right">Importe</span></div>{rows}</div>
<div style="border-top: 2px solid {t['ink']}; margin-top: 16px; padding-top: 12px">{tot}<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 14px; padding-top: 6px"><b style="font-size: 20px">{big}</b><b style="font-size: clamp(30px, 6.6cqw, 38px); letter-spacing: -0.04em; line-height: 1.1; {num}">{{{{zX}}}}</b></div></div>
<div style="display: flex; gap: 12px; flex-wrap: wrap; padding-top: 18px">{main('Aceptar presupuesto','zOk','flex: 1 1 210px; min-height: 52px; font-size: 17px')}{btn(t,'Bajar en PDF',None,'s','min-height: 52px'+('; border-radius: 99px' if k=='tien' else ''),icon='down')}</div>'''
    lst=lambda L: '<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 9px">'+''.join(f'<li style="font-size: 15px; line-height: 1.42">{x}</li>' for x in L)+'</ul>'
    B=f'''<div style="display: flex; flex-wrap: wrap; gap: 24px; align-items: flex-start"><div style="flex: 1 1 320px; min-width: 0; display: flex; flex-direction: column; gap: 16px">
<div style="background: {onc(k)}; color: #fff; border-radius: {R}px; padding: 18px 20px"><p style="margin: 0; font-size: 17px; line-height: 1.45">{{{{zt}}}}</p><button type="button" onClick="{{{{zBack}}}}" style="margin: 8px 0 -8px; padding: 0; min-height: 44px; border: 0; background: none; color: #fff; font: inherit; font-size: 15px; font-weight: 600; text-decoration: underline; text-underline-offset: 4px; cursor: pointer">Cambiar la descripción</button></div>
{card(f'<div style="display: flex; flex-direction: column; gap: 17px"><b style="font-size: 18px; letter-spacing: -0.01em">Ajusta y se recalcula</b>{stp}{"".join(map(ask,z["qs"]))}</div>','padding: 20px')}
<div style="padding: 2px 4px; display: flex; flex-direction: column; gap: 8px"><b style="font-size: 16px">Qué hemos supuesto</b>{lst(z['sup'])}<b style="font-size: 16px; padding-top: 8px">Qué queda fuera</b>{lst([z['fal']])}</div></div>
<div style="flex: 999 1 540px; min-width: 0">{card(doc,'padding: 26px clamp(18px, 4%, 28px) 28px; container-type: inline-size')}</div></div>'''
    C=f'''<div style="max-width: 640px; margin: 50px auto; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 16px"><span style="width: 76px; height: 76px; border-radius: 99px; background: {t['ac']}; display: grid; place-items: center">{ic('check',38,t['aci'],2.4)}</span><h1 style="margin: 0; font-size: 36px; letter-spacing: -0.03em">Aceptado, {{{{zX}}}}.</h1><p style="margin: 0; font-size: 18px; line-height: 1.5; color: {t['mut']}">{z['ok']}</p>{btn(t,'Hacer otro presupuesto','zNew','s')}</div>'''
    return sc('zA',A)+sc('zBb',B)+sc('zC',C)
def state(k):
    z=Z[k]; return f"zp:0, zt:{json.dumps(z['ph'],ensure_ascii=False)}, zTi:{json.dumps(z['tit'],ensure_ascii=False)}, zz:{{n:{z['n'][1]}, "+', '.join(f"{q[0]}:{q[3]}" for q in z['qs'])+'}'
def pre(k):
    z=Z[k]; on=onc(k); L=[l for _,ls in z['cap'] for l in ls]; J=lambda x: json.dumps(x,ensure_ascii=False)
    s="const zz=this.state.zz, {n,a,b,c}=zz, ceil=Math.ceil;\n"
    s+="const ze=(x)=>x.toFixed(2).replace('.',',').replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.')+' €', zi=(x)=>String(x).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.');\n"
    s+="const zF=["+', '.join(f"[{q}, (q)=>{p}]" for _,_,q,p in L)+"].map(([q,p])=>{const u=p(q); return {q, u, t:Math.round(q*u*100)/100};});\n"
    s+="const zc="+json.dumps([len(ls) for _,ls in z['cap']])+"; let zo=0; const zG=zc.map((m)=>{const r=zF.slice(zo,zo+m).reduce((x,y)=>x+y.t,0); zo+=m; return r;});\n"
    s+=f"const zS=zG.reduce((x,y)=>x+y,0), zDt=zS>={z['rule'][0]}?Math.round(zS*{z['rule'][1]})/100:0, zBa=zS-zDt, zIv=Math.round(zBa*{z['iva']})/100;\n"
    s+=f"const zSet=(o)=>this.setState({{zz:Object.assign({{}},zz,o)}}), zLim=(x)=>Math.min({z['n'][3]},Math.max({z['n'][2]},x));\n"
    s+="const zV={};\nzF.forEach((l,i)=>{zV['zv'+i]=l.q>0; zV['zq'+i]=zi(l.q); zV['zu'+i]=ze(l.u); zV['zi'+i]=ze(l.t);});\nzG.forEach((g,i)=>{zV['zk'+i]=g>0; zV['zg'+i]=ze(g);});\n"
    s+="["+', '.join(f"['{q[0]}',{json.dumps([o[1] for o in q[2]])}]" for q in z['qs'])+f"].forEach(([k,o])=>o.forEach((x,j)=>{{const y=zz[k]===x; zV['z'+k+j]=()=>zSet({{[k]:x}}); zV['zs'+k+j]=y?'true':'false'; zV['zl'+k+j]=y?'{on}':'#A9AFB6'; zV['zb'+k+j]=y?'{on}':'#FFFFFF'; zV['zc'+k+j]=y?'#FFFFFF':'{T[k]['ink']}';}}));\n"
    s+="".join(f"zV.zE{i}=()=>this.setState({{zt:{J(e[1])}, zTi:{J(e[0])}, zz:{{n:{e[2][0]},a:{e[2][1]},b:{e[2][2]},c:{e[2][3]}}}, zp:1}});\n" for i,e in enumerate(z['ex']))
    unit=TI[k]
    s+=f"const zTit=(m)=>{unit};\n"
    s+="const zNum=(x)=>{const m=zLim(x); this.setState({zz:Object.assign({},zz,{n:m}), zTi:zTit(m)});};\n"
    return s
TI=dict(obra="m===1?'Una vivienda':zi(m)+' viviendas'",ind="m===1?'Una cinta transportadora':zi(m)+' cintas transportadoras'",host="'Evento para '+zi(m)+' personas por noche'",tien="'Tienda nueva de '+zi(m)+' m²'")
def js(k):
    st=Z[k]['n'][4]
    return (f"...zV, zA:this.state.zp===0, zBb:this.state.zp===1, zC:this.state.zp===2, zt:this.state.zt, zT:this.state.zTi, zN:zi(n), zM:()=>zNum(n-{st}), zP:()=>zNum(n+{st}), "
     "zD:zDt>0, zd:ze(zDt), zB:ze(zBa), zI:ze(zIv), zX:ze(zBa+zIv), zGo:()=>this.setState({zp:1}), zOk:()=>this.setState({zp:2}), zBack:()=>this.setState({zp:0}), zNew:()=>this.setState({zp:0}), "
     f"zTx:(ev)=>{{const x=ev.target.value, m=x.replace(/(\\d)\\.(\\d{{3}})/g,'$1$2').match(/\\d+/), o={{zt:x}}; if(m){{const u=zLim(Number(m[0])); o.zz=Object.assign({{}},zz,{{n:u}}); o.zTi=zTit(u);}} this.setState(o);}}")
def vals(k,p=0):
    z=Z[k]; r=comp(k); on=onc(k); e=dict(zA=p==0,zBb=p==1,zC=p==2,zt=z['ph'],zT=z['tit'],zN=es(r['v'][0]),zD=r['d']>0,zd=eur(r['d']),zB=eur(r['b']),zI=eur(r['iv']),zX=eur(r['t']))
    for i,(q,u,t_) in enumerate(r['L']): e.update({f'zv{i}':q>0,f'zq{i}':es(q),f'zu{i}':eur(u),f'zi{i}':eur(t_)})
    for i,g in enumerate(r['C']): e.update({f'zk{i}':g>0,f'zg{i}':eur(g)})
    for v,_,o,d in z['qs']:
        for j,(_,x) in enumerate(o): e.update({f'zs{v}{j}':'true' if x==d else 'false',f'zl{v}{j}':on if x==d else '#A9AFB6',f'zb{v}{j}':on if x==d else '#FFFFFF',f'zc{v}{j}':'#FFFFFF' if x==d else T[k]['ink']})
    return e
if __name__=='__main__':
    for k in Z:
        r=comp(k); print(k,[(l[0],q[0],q[1],q[2]) for (l,q) in zip([l for _,ls in Z[k]['cap'] for l in ls],r['L'])]); print('  ',r['C'],r['s'],r['d'],r['b'],r['t'])
        for e in Z[k]['ex']: print('  ',e[0],comp(k,e[2])['t'])
