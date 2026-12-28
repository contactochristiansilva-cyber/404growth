import os,shutil,sys,glob
sys.path.insert(0,'/home/claude/b2b/web'); sys.path.insert(0,'/home/claude/b2b')
import demo,empresas
S='/home/claude/b2b/site/'; C=S+'b2b/comun/'
def comunes():
    for d in (C+'cat',C+'img'): os.makedirs(d,exist_ok=True)
    D='/home/claude/b2b/demo/'
    for f in ('motor.js','motor.css'): shutil.copy(D+f,C)
    for f in glob.glob(D+'cat/*.js'): shutil.copy(f,C+'cat/')
    shutil.copy('/home/claude/404growth/tools/agenda/agenda.js',S)
    shutil.copy('/home/claude/b2b/img/christian.jpg',S+'christian-hola.jpg')
    for f in glob.glob(D+'img/*.jpg'):
        b=os.path.basename(f)
        if b in ('christian.jpg','souv9.jpg') or b in ('ext8.jpg','ext4.jpg','ext11.jpg'): continue
        shutil.copy(f,C+'img/')
def demos(L):
    for e in L:
        d=f"{S}b2b/{e['slug']}/demo/"; os.makedirs(d,exist_ok=True); open(d+'index.html','w',encoding='utf-8').write(demo.pagina(e))
if __name__=='__main__':
    comunes(); L=empresas.todas(); demos(L); print(len(L),os.popen('du -sh '+S).read())
