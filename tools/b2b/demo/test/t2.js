const run=require('./t.js');
run(async b=>{
 for(const [w,h,tag] of [[1440,900,'d'],[390,844,'m'],[360,740,'s'],[1024,768,'t']]){
  const c=await b.newContext({viewport:{width:w,height:h},isMobile:w<500,hasTouch:w<500,locale:'es-ES',timezoneId:'Europe/Madrid'}),p=await c.newPage();const er=[];
  p.on('pageerror',e=>er.push(e.message));
  await p.goto('http://localhost:8123/');await p.waitForTimeout(300);
  const go=async v=>{await p.evaluate(x=>location.hash=x,v);await p.waitForTimeout(150)};
  const sh=async(n,full)=>{const x=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(x>0)console.log(tag,n,'LATERAL',x);await p.screenshot({path:`sh/${tag}2-${n}.png`,fullPage:!!full})};
  await sh('0');
  for(const v of ['catalogo','obras','equipo-hoy','equipo-pedido','equipo-presupuestos','equipo-stock']){await go(v);await sh(v,1)}
  await go('catalogo');await p.click('main .ph >> nth=3');await p.waitForTimeout(150);await sh('ficha');await p.click('#dlg .cx');
  await go('presupuesto');await p.click('[data-a=hazp]');await p.waitForTimeout(150);await sh('presu',1);
  await p.click('[data-a=acep]');await p.waitForTimeout(150);await sh('pedgrande',1);
  await p.click('[data-a=conf]');await p.waitForTimeout(150);await sh('credito');
  await p.click('[data-a=eqver]');await p.waitForTimeout(150);await sh('albcred',1);
  await p.click('[data-a=apr]');await p.click('[data-a=todo]');await p.click('[data-a=lista]');await p.waitForTimeout(150);await sh('fin');
  if(tag=='d'){const T=['Un chalet con aerotermia, dos baños y 8 radiadores.','Reforma de un baño con plato de ducha y extractor.','3 bombas circuladoras, 3 vasos de expansión y 12 válvulas de esfera.','12 pisos con dos baños, caldera y suelo radiante','necesito 5 radiadores y 2 calderas','una casa con 2 splits','hola que tal','64 viviendas con dos baños, caldera individual y 6 radiadores en cada una','2 rollos de tubo, 10 racores y una prensadora','piso con placas solares','1.200 válvulas de paso'];
   for(const t of T)console.log(t,'=>',await p.evaluate(t=>{const q=__demo.leer(t),x=__demo.presu(q);return JSON.stringify({z:q.z,ex:q.ex,he:q.he,f:q.fuera,t:q.t,L:x.L.map(l=>l.join('×')).join(' '),tot:x.t})},t));}
  console.log(tag,'errores',er);await c.close();
 }
});
