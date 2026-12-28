const run=require('./srv.js');const slugs=process.argv.slice(2);
run(async(b,U)=>{for(const s of slugs)for(const [w,h,t] of [[1280,860,'d'],[390,844,'m']]){
 const c=await b.newContext({viewport:{width:w,height:h},isMobile:w<500,hasTouch:w<500,locale:'es-ES',timezoneId:'Europe/Madrid'}),p=await c.newPage(),er=[];
 p.on('pageerror',e=>er.push(e.message));p.on('response',r=>r.status()>399&&er.push(r.status()+' '+r.url()));
 await p.route(/googleapis|gstatic/,r=>r.abort());
 await p.goto(U+'/b2b/'+s+'/demo/');await p.waitForTimeout(350);
 const side=async n=>{const x=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(x>0)er.push('LATERAL '+n+' '+x)};
 const go=async v=>{await p.evaluate(x=>location.hash=x,v);await p.waitForTimeout(120);await side(v)};
 await side('inicio');await p.screenshot({path:`/tmp/s/${s}-${t}-1.png`,fullPage:true});
 for(const v of ['catalogo','obras','pedido','presupuesto'])await go(v);
 await p.click('[data-a=hazp]');await p.waitForTimeout(150);await side('presu');await p.screenshot({path:`/tmp/s/${s}-${t}-2.png`,fullPage:true});
 await p.click('[data-a=acep]');await p.waitForTimeout(120);await side('pedido');await p.screenshot({path:`/tmp/s/${s}-${t}-3.png`,fullPage:true});
 await p.click('[data-a=conf]');await p.waitForTimeout(120);await side('hecho');await p.click('[data-a=eqver]');await p.waitForTimeout(120);await side('albaran');
 await p.screenshot({path:`/tmp/s/${s}-${t}-4.png`,fullPage:true});
 for(const v of ['equipo-hoy','equipo-presupuestos','equipo-stock']){await go(v);if(v==='equipo-hoy')await p.screenshot({path:`/tmp/s/${s}-${t}-5.png`,fullPage:true});}
 console.log(s,t,er.length?er.slice(0,4):'bien');await c.close();}
});
