import sys,os,json,time,requests
A='/home/claude/404growth/tools/intenso-ads'; sys.path[:0]=[A,A+'/ad1']
import am
def task(tid,path='/tasks/',limit=600,every=4):
    t0=time.time()
    while time.time()-t0<limit:
        time.sleep(every); d=requests.get(am.B+path+tid,headers=am.H,timeout=60).json().get('data',{})
        if d.get('status')=='completed': return d
        if d.get('status')=='failed': raise RuntimeError(json.dumps(d)[:400])
    raise RuntimeError('timeout')
def post(p,j):
    r=requests.post(am.B+p,json=j,headers=am.H,timeout=180); 
    if r.status_code!=200: raise RuntimeError(r.text[:400])
    return r
def save(u,f):
    open(f,'wb').write(requests.get(u,timeout=300).content)
