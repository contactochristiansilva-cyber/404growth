import sys,os,time,requests,concurrent.futures as cf,threading
import am,vidlib
from mov16 import M,FIX
B0=float(os.environ.get('B0') or am.balance()); MAX=5.5; EST=.2544; L=threading.Lock(); n=[0]
ids=sys.argv[1:]; print('saldo',am.balance(),'inicio',B0,flush=True)
def one(k):
    try:
        with L:
            if B0-am.balance()+EST*(n[0]+1)>MAX+.001: return k,'TOPE'
            n[0]+=1
        u=requests.post(am.B+'/uploads/images',headers=am.H,files={'file':(k+'.jpg',open(f'jpg/{k}.jpg','rb'),'image/jpeg')},timeout=120).json()['url']
        r=requests.post(am.B+'/videos/generations',json={'model':'MiniMax-Hailuo-2.3-Fast','prompt':M[k]+FIX,'duration':6,'resolution':'1080P','first_frame_image':u},headers=am.H,timeout=180); j=r.json()
        if r.status_code!=200: raise RuntimeError(str(j)[:300])
        d=j['data']; d=d[0] if isinstance(d,list) else d
        return k,vidlib.vwait(d['task_id'],f'vid/{k}.mp4',500)
    except Exception as e: return k,'ERROR',str(e)[:300]
    finally: 
        with L: n[0]=max(0,n[0]-1)
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(one,ids): print(r,flush=True)
b=am.balance(); print('saldo',b,'gastado',round(B0-b,4))
