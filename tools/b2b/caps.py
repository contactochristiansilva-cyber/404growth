import sys; sys.path.insert(0,'gen')
import movil,panel,importlib; from shot import run
J=[];JM=[]
main=dict(obra=('inicio','obras','catalogo'),ind=('catalogo','maquinas'),host=('pedido','ofertas'),tien=('campanas','pedido'))
hh=dict(obra=(986,842,735),ind=(800,800),host=(792,700),tien=(808,640))
for k,ss in main.items():
    M=importlib.import_module('plat_'+k)
    for s,h in zip(ss,hh[k]): J.append((f's-{k}-{s}',M.DC,M.vals(s),1280,h))
    J.append((f's-{k}-panel',panel.DCS[k],{},1280,908))
    JM+=[(f's-{k}-m1',movil.DCS[k],movil.V,390,844),(f's-{k}-m2',movil.DCS[k],movil.V2,390,844)]
run(J,'img',1.6,84); run(JM,'img',2,86)
