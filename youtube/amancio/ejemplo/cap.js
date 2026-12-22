const {chromium}=require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');
const [,,ms,only]=process.argv,fs=require('fs');
(async()=>{const b=await chromium.launch();await Promise.all(ms.split('').map(async m=>{const p=await b.newPage({viewport:{width:1920,height:1080}});
p.on('pageerror',e=>console.log(m,e.message));await p.goto('file://'+__dirname+'/ov.html?m='+m);await p.evaluate(()=>document.fonts.ready);fs.mkdirSync('ov'+m,{recursive:true});
const L=only?only.split(',').map(x=>Math.round(x*25)):[...Array(315).keys()];
for(const i of L){await p.evaluate(t=>R(t),i/25);await p.screenshot({path:`ov${m}/${String(i).padStart(4,'0')}.png`,omitBackground:true})}}));await b.close()})()
