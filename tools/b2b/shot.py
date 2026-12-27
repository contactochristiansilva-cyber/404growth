import sys,re,json,os,importlib
sys.path.insert(0,'/home/claude/b2b/gen')
from lib import twin,A
from playwright.sync_api import sync_playwright
inv={v.replace('/_blob/','ASSET/'):'file:///home/claude/b2b/img/'+n for n,v in A.items()}
def fix(h):
    for a,b in inv.items(): h=h.replace(a,b)
    return h
def run(jobs,out,scale=1,q=80):
    """jobs: (nombre, dc, vals, w, h|None)"""
    with sync_playwright() as p:
        b=p.chromium.launch(); 
        for n,d,v,w,h in jobs:
            f=f'/tmp/tw_{n}.html'; open(f,'w').write(fix(twin(d,v)))
            c=b.new_context(viewport={'width':w,'height':h or 900},device_scale_factor=scale); pg=c.new_page(); pg.goto('file://'+f); pg.wait_for_timeout(250)
            H=pg.evaluate('document.documentElement.scrollHeight'); sw=pg.evaluate('document.documentElement.scrollWidth')
            miss=re.findall(r'\?\?\w+',pg.content())
            print(n,w,'alto',H,'ancho',sw,'FALTA' if miss else '',miss[:3])
            pg.screenshot(path=f'{out}/{n}.jpg',type='jpeg',quality=q,full_page=h is None)
            c.close()
        b.close()
if __name__=='__main__':
    J=[]
    for m in sys.argv[1:]:
        M=importlib.import_module('plat_'+m)
        for s in M.SC: J.append((f'{m}-{s}',M.DC,M.vals(s),M.W,None))
    run(J,'/home/claude/b2b/out')
