/* capturas de cada demo para su propuesta (webp) y el total del presupuesto de ejemplo */
const run=require('./srv.js'),fs=require('fs');const N=+process.argv[2],K=+process.argv[3];const slugs=JSON.parse(fs.readFileSync('/tmp/slugs.json')).filter((_,i)=>i%K===N);
const S='/home/claude/b2b/site/b2b/',O='/tmp/cap/';const CSS='#demo,#guia,#pie,.gb,#to{display:none!important}*{transition:none!important}main{padding-bottom:28px!important}.wh.big{}';
run(async(b,U)=>{const out={};
 for(const s of slugs){fs.mkdirSync(O+s,{recursive:true});
  for(const m of [0,1]){
   const c=await b.newContext({viewport:m?{width:390,height:780}:{width:1280,height:800},deviceScaleFactor:m?1.6:1.15,isMobile:!!m,hasTouch:!!m,locale:'es-ES',timezoneId:'Europe/Madrid'}),p=await c.newPage();
   await p.route(/googleapis|gstatic|agenda\.js/,r=>r.abort());await p.addInitScript(()=>{Math.random=()=>.4711});
   await p.goto(U+'/b2b/'+s+'/demo/');await p.addStyleTag({content:CSS});await p.waitForTimeout(120);
   const go=async v=>{await p.evaluate(x=>location.hash=x,v);await p.waitForTimeout(70);await p.evaluate(()=>{scrollTo(0,0);return Promise.all([...document.images].filter(i=>{i.loading='eager';return !i.complete}).map(i=>new Promise(r=>{i.onload=i.onerror=r})))});};
   const sh=async(n,h)=>{await p.evaluate(()=>{const w=document.createTreeWalker(document.body,4);let t;while(t=w.nextNode()){t.data=t.data.replace(/^(\s*)(lunes|martes|miércoles|jueves|viernes|sábado|domingo),? \d+ de [a-z]+\s*$/i,'Pedidos de hoy').replace(/Válido hasta el [\w ]+/,'Válido 15 días')}});return p.screenshot({path:`${O}${s}/${n}.jpg`,type:'jpeg',quality:90,clip:h?{x:0,y:0,width:m?390:1280,height:h}:undefined})};
   if(!m){await go('inicio');await sh('inicio');await go('catalogo');await sh('catalogo',640);await go('obras');await sh('lugar',640);
    await go('presupuesto');await p.click('[data-a=hazp]');await p.waitForTimeout(60);
    out[s]=await p.evaluate(()=>{const q=__demo.S().q;const x=__demo.presu(q).t.toFixed(2).split('.');return{txt:q.txt,total:x[0].replace(/\B(?=(\d{3})+(?!\d))/g,'.')+','+x[1]+' €'}});
    await p.evaluate(()=>scrollTo(0,0));await p.setViewportSize({width:1280,height:1000});await sh('presu');await p.setViewportSize({width:1280,height:800});
    await go('inicio');await p.click('[data-a=kit][data-v="1"]');await p.click('[data-a=conf]');await p.click('[data-a=eqver]');await p.waitForTimeout(60);
    await p.click('.ck >> nth=0');await p.waitForTimeout(40);await p.evaluate(()=>scrollTo(0,0));await sh('albaran',640);await go('equipo-hoy');await sh('hoy',640);
   }else{await go('inicio');await p.click('[data-a=kit][data-v="0"]');await p.waitForTimeout(60);await p.evaluate(()=>scrollTo(0,0));await sh('m1');await p.click('[data-a=conf]');await p.waitForTimeout(60);await p.evaluate(()=>scrollTo(0,0));await sh('m2');}
   await c.close();}
 }
 fs.writeFileSync('/tmp/cap/datos-'+N+'.json',JSON.stringify(out));console.log(N,Object.keys(out).length);
},8140+N);
