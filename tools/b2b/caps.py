import sys; sys.path.insert(0,'gen')
import movil,panel,importlib; from shot import run
J=[];JM=[]
main=dict(obra=('inicio','obras','catalogo','presu'),ind=('catalogo','maquinas','presu'),host=('pedido','ofertas','presu'),tien=('campanas','pedido','presu'))
hh=dict(obra=(986,842,735,1000),ind=(800,800,960),host=(792,700,925),tien=(808,640,965))
for k,ss in main.items():
    M=importlib.import_module('plat_'+k)
    for s,h in zip(ss,hh[k]): J.append((f's-{k}-{s}',M.DC,M.vals(s,1) if s=='presu' else M.vals(s),1280,h))
    J.append((f's-{k}-panel',panel.DCS[k],panel.vals(k),1280,908))
    J.append((f's-{k}-albaran',panel.DCS[k],panel.vals(k,'albs'),1280,908))
    JM+=[(f's-{k}-m1',movil.DCS[k],movil.V,390,844),(f's-{k}-m2',movil.DCS[k],movil.V2,390,844)]
run(J,'img',1.6,84); 0 and run(JM,'img',2,86)
