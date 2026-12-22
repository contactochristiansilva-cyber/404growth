const {chromium}=require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+__dirname+'/tit.html');
for(const [k,v] of Object.entries({A:'Pantalla dividida',B:'Pantalla blanca entera',C:'Tú recortado, la cifra detrás',D:'Sobre tu vídeo, fondo en blanco y negro'})){await p.evaluate(([k,v])=>{b.textContent=k;document.getElementById('p').textContent=v},[k,v]);await p.screenshot({path:`t${k}.png`})}await b.close()})()
