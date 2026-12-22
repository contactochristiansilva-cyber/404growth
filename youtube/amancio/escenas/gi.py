import sys, concurrent.futures as cf, am
from esc16 import S, STYLE
ids=sys.argv[1:] or list(S)
b0=am.balance(); print('antes',b0,flush=True)
def one(k):
    m,refs,p,_=S[k]
    try: return k, am.run('gemini-3-pro-image-preview', p+STYLE, ['refs/%s.jpg'%r for r in refs], '16:9','2K','img/%s.png'%k)
    except Exception as e: return k,'ERROR',str(e)[:200]
with cf.ThreadPoolExecutor(5) as ex:
    for r in ex.map(one, ids): print(r,flush=True)
b=am.balance(); print('después',b,'gastado',b0-b)
