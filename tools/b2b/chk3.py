import sys,importlib; sys.path.insert(0,'gen')
from shot import run
J=[]
for k in ('obra','ind','host','tien'):
    M=importlib.import_module('plat_'+k)
    J+=[(f'pz-{k}-{p}',M.DC,M.vals('presu',p),1280,None) for p in (0,1)]+[(f'pzm-{k}',M.DC,M.vals('presu',1),390,None)]
run(J,'out')
