import re,subprocess
svg=open('/home/claude/404growth/tools/intenso-ads/logo-k.svg').read(); svg=re.sub(r'fill="#111111"','fill="#ffffff"',svg)
h=f'''<!doctype html><html><head><style>html,body{{margin:0;width:1080px;height:1920px;background:transparent;font-family:Inter}}
.logo{{position:absolute;top:560px;left:0;right:0;display:flex;justify-content:center}}.logo svg{{width:640px;height:auto;filter:drop-shadow(0 4px 22px rgba(0,0,0,.5))}}
.pill{{position:absolute;top:1010px;left:110px;right:110px;height:122px;border-radius:61px;background:rgba(255,255,255,.97);display:flex;align-items:center;padding:0 18px 0 44px;box-sizing:border-box;box-shadow:0 10px 40px rgba(0,0,0,.4)}}
.pill svg{{width:42px;height:42px;flex:none}}.pill span{{flex:1;margin-left:22px;font-size:37px;color:#6b6b6b;white-space:nowrap}}.pill b{{flex:none;background:#111;color:#fff;font-weight:600;font-size:32px;border-radius:44px;padding:25px 38px}}
.url{{position:absolute;top:1180px;left:0;right:0;text-align:center;color:#fff;font-size:48px;font-weight:600;text-shadow:0 2px 12px rgba(0,0,0,.6)}}</style></head><body><div class="logo">{svg}</div>
<div class="pill"><svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2.2" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg><span>Escribe tu perfume favorito</span><b>Buscar</b></div><div class="url">intensofragancias.com</div></body></html>'''
open('end.html','w').write(h)
bar='''<!doctype html><html><head><style>html,body{margin:0;width:1080px;height:300px;background:#f7f7f7;font-family:Inter}.p{position:absolute;left:60px;right:60px;top:44px;height:120px;border-radius:60px;background:#fff;box-shadow:0 2px 14px rgba(0,0,0,.12);display:flex;align-items:center;justify-content:center;font-size:46px;color:#222}</style></head><body><div class="p">intensofragancias.com</div></body></html>'''
open('bar.html','w').write(bar)
js='''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const [f,h,o] of [['end.html',1920,'END.png'],['bar.html',300,'BAR.png']]){const p=await b.newPage({viewport:{width:1080,height:h}});await p.goto('file:///home/claude/w/'+f);await p.waitForTimeout(400);await p.screenshot({path:o,omitBackground:true})}await b.close()})()'''
open('sh.js','w').write(js); print(subprocess.run('NODE_PATH=$(npm root -g) node sh.js',shell=True,capture_output=True,text=True).stderr[-400:])
