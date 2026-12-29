# Variables de productSet para los Extractos nuevos (29/12/2026). Uso: python3 productos.py > vars.json
import json
G='gid://shopify/MediaImage/'
LOC='gid://shopify/Location/117049164103'
def prod(titulo,handle,alt,img,familia,salida,corazon,fondo,notas):
    fotos=[63844502274375,63844502307143,img,63844502339911,63844502438215,63844502372679,63844502405447,63844502470983,64084541112647]
    mf=lambda k,v,t='single_line_text_field':dict(namespace='custom',key=k,type=t,value=v)
    var=[]
    for t,p,q in [('30 ml','14.95',16),('50 ml','19.95',10),('100 ml','29.95',5),('500 ml','135.00',1)]:
        v=dict(optionValues=[dict(optionName='Tamaño',name=t)],price=p,taxable=True,inventoryPolicy='DENY',
               inventoryItem=dict(tracked=True,requiresShipping=True),
               inventoryQuantities=[dict(locationId=LOC,name='available',quantity=q)])
        if t=='500 ml': v['file']=dict(id=G+'63844502470983')
        var.append(v)
    return dict(title=titulo,handle=handle,status='DRAFT',vendor='Intenso',productType='Extractos',
      tags=['Unisex','para-el','para-ella','Extractos','stock-ml','Ámbar y especiada']+['Nota: '+n for n in notas],
      productOptions=[dict(name='Tamaño',values=[dict(name=n) for n in ('30 ml','50 ml','100 ml','500 ml')])],
      files=[dict(id=G+str(f),**({'alt':alt} if f==img else {})) for f in fotos],
      metafields=[mf('grupo','Ámbar y especiada'),mf('genero','Unisex'),mf('familia',familia),mf('salida',salida),mf('corazon',corazon),mf('fondo',fondo),
        mf('momento','Tarde y noche'),mf('duracion','8 a 12 horas'),mf('intensidad','5','number_integer'),mf('ml_stock','500','number_integer')],
      variants=var)
P=dict(
 a=prod('Nº (pendiente) Flamenco','pendiente-flamenco','Notas olfativas',65099571888455,'Ámbar especiada','frambuesa, azafrán, rosa','iris, cedro, jazmín, azahar','oud, cuero, ámbar, almizcle',
   ['Frambuesa','Azafrán','Rosa','Iris','Cedro','Jazmín','Azahar','Oud','Cuero','Ámbar','Almizcle']),
 b=prod('Nº (pendiente) Babycat','pendiente-babycat','Notas olfativas',65099571855687,'Ámbar especiada','pimienta negra, pimienta rosa, elemí','incienso, azafrán','vainilla bourbon, ante, cedro',
   ['Pimienta','Incienso','Azafrán','Vainilla','Cedro']),
 c=prod('Nº (pendiente) Oud Cadenza','pendiente-cadenza','Notas olfativas',65099571822919,'Ámbar amaderada','azafrán, canela, nuez moscada, cardamomo, jengibre, pimienta rosa','dátiles, oud, caramelo, caña de azúcar, incienso, amberwood, mirra, davana','vainilla de Madagascar, manteca de cacao, haba tonka, cuero, benjuí, almizcle, pachulí, ládano, yerba mate',
   ['Azafrán','Canela','Nuez moscada','Cardamomo','Jengibre','Pimienta','Oud','Caramelo','Incienso','Vainilla','Haba tonka','Cuero','Benjuí','Almizcle','Pachulí','Ládano']))
print(json.dumps(P,ensure_ascii=False,separators=(',',':')))
