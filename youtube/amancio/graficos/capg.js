const {chromium}=require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');const fs=require('fs'),cp=require('child_process');
const S=JSON.parse(cp.execSync(`python3 -c "import segs,json;print(json.dumps([[n,p,*segs.win(p)] for n,p in segs.S]))"`).toString());
const [,,ns,still]=process.argv;const DE=JSON.parse(process.env.DE||'{}');const want=ns=='all'?S:S.filter(s=>ns.split(',').includes(''+s[0]));
(async()=>{const b=await chromium.launch();const Q=[...want];await Promise.all([0,1,2,3].map(async()=>{const c=await b.newContext({viewport:{width:1920,height:1080}});while(Q.length){const [n,p,a,z]=Q.shift();const g=await c.newPage();g.on('pageerror',e=>console.log(n,e.message));
 await g.goto('file://'+__dirname+`/esc.html?n=${n}&p=`+encodeURIComponent(JSON.stringify(p)));await g.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>{}))]));
 const d=`ov/${String(n).padStart(2,'0')}`;fs.mkdirSync(d,{recursive:true});const N=Math.round((z-a)*25);
 const L=still?[...Array(+still).keys()].map(k=>Math.round((p[0][1]+(p[p.length-1][2]-.65-p[0][1])*(k+1)/+still-a)*25)):[...Array(N).keys()];
 for(const i of L){const t=a+i/25;if(t<(DE[n]||0)||!p.some(q=>t>=q[1]&&t<q[2]))continue;await g.evaluate(t=>R(t),t);await g.screenshot({path:`${d}/${String(i).padStart(4,'0')}.png`,omitBackground:true})}
 await g.close()}}));await b.close()})()
