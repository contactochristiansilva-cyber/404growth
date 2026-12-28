"""Monta las propuestas: capturas → webp, miniatura del enlace y la página."""
import sys,json,os,glob,shutil
sys.path[:0]=['/home/claude/b2b/web','/home/claude/b2b']
from PIL import Image
import empresas,prop
S='/home/claude/b2b/site/'
def hace(solo=None):
    D={}
    for f in glob.glob('/tmp/cap/datos-*.json'): D.update(json.load(open(f)))
    shutil.copy('propuesta.js',S+'b2b/comun/propuesta.js')
    n=0
    for e in empresas.todas():
        s=e['slug']
        if solo and s not in solo: continue
        if s not in D: print('sin capturas',s); continue
        o=f'{S}b2b/{s}/i/'; os.makedirs(o,exist_ok=True)
        for j in glob.glob(f'/tmp/cap/{s}/*.jpg'):
            im=Image.open(j); nm=os.path.basename(j)[:-4]; w=o+nm+'.webp'
            if not os.path.exists(w) or os.path.getmtime(w)<os.path.getmtime(j): im.save(w,quality=76,method=5)
        open(f'{S}b2b/{s}/index.html','w').write(prop.pagina(e,D[s])); n+=1
    print(n,'propuestas')
if __name__=='__main__': hace(sys.argv[1:] or None)
