import sys,os,cv2,asyncio
sys.path.insert(0,'/home/claude/404growth/youtube/amancio')
from lista import B
from playwright.sync_api import sync_playwright
A=[b for b in B if b[5]=='A']
os.makedirs('j',exist_ok=True)
pg=''
for p in range(4):
    c=''
    for n in range(p*4,p*4+4):
        k='%02d'%(n+1); i=cv2.resize(cv2.imread(f'final/{k}.png'),(1400,781),interpolation=cv2.INTER_AREA); cv2.imwrite(f'j/{k}.jpg',i,[1,90])
        c+=f'<figure><img src="j/{k}.jpg"><figcaption><b>{n+1}</b><span>{A[n][0].split(".")[0]}</span><em>«{A[n][2]}»</em></figcaption></figure>'
    pg+=f'<section>{c}</section>'
open('hoja.html','w').write('''<meta charset=utf8><style>@page{size:1600px 1000px;margin:0}*{box-sizing:border-box;margin:0}body{font-family:Inter,sans-serif;background:#fff;color:#111}
section{width:1600px;height:1000px;padding:36px 48px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:20px 32px;page-break-after:always}section:last-child{page-break-after:auto}
figure{width:736px}img{width:736px;height:410px;border-radius:14px;display:block}figcaption{display:flex;gap:14px;align-items:baseline;padding:11px 4px 0;font-size:19px}b{font-weight:700}span{color:#8a8a8a}em{font-style:normal;font-weight:300}</style>'''+pg)
with sync_playwright() as w:
    b=w.chromium.launch(); q=b.new_page(); q.goto('file://'+os.path.abspath('hoja.html')); q.wait_for_timeout(500)
    q.pdf(path='16 escenas de monigotes Amancio.pdf',width='1600px',height='1000px',print_background=True); b.close()
