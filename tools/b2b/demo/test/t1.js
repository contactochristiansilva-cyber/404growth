const run=require('./t.js');
run(async b=>{
 for(const [w,h,tag] of [[1440,900,'d'],[390,844,'m']]){
  const c=await b.newContext({viewport:{width:w,height:h},isMobile:w<500,hasTouch:w<500,locale:'es-ES',timezoneId:'Europe/Madrid'}),p=await c.newPage();const er=[];
  p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()=='error'&&!/fonts|ERR_/.test(m.text())&&er.push(m.text()));
  await p.goto('http://localhost:8123/');await p.waitForTimeout(400);
  const side=async n=>{const x=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(x>0)console.log(tag,n,'LATERAL',x)};
  const sh=async(n,full)=>{await side(n);await p.screenshot({path:`sh/${tag}-${n}.png`,fullPage:!!full})};
  await sh('1inicio',1);
  await p.fill('#bus','cladera');await p.waitForTimeout(300);await sh('2busca');
  console.log(tag,'cladera',await p.evaluate(()=>__demo.busca('cladera')),await p.evaluate(()=>['racores','grifo lavabo','valvulas','RP-61','aire acondicionado','tubo','bomba de calor','xyz'].map(x=>x+': '+__demo.busca(x)).join(' | ')));
  await p.fill('#bus','');await p.waitForTimeout(300);await sh('3catalogo',1);
  await p.click('main .ph >> nth=1');await p.waitForTimeout(200);await sh('4ficha');await p.click('#dlg .cx');
  await p.evaluate(()=>location.hash='presupuesto');await p.waitForTimeout(200);await sh('5pide');
  await p.click('[data-a=hazp]');await p.waitForTimeout(200);await sh('6presu',1);
  console.log(tag,'28viv',await p.evaluate(()=>JSON.stringify(__demo.tot(__demo.presu(__demo.S().q).L))));
  await p.click('[data-a=docq]');await p.waitForTimeout(150);await sh('6doc');await p.click('#dlg .cx');
  await p.evaluate(()=>location.hash='inicio');await p.waitForTimeout(150);
  await p.click('[data-a=kit][data-v="0"]');await p.waitForTimeout(200);await sh('7pedido',1);
  await p.click('[data-a=conf]');await p.waitForTimeout(200);await sh('8hecho');
  await p.click('[data-a=eqver]');await p.waitForTimeout(200);await sh('9albaran',1);
  await p.click('.ck >> nth=0');await p.waitForTimeout(100);await p.click('[data-a=todo]');await p.waitForTimeout(100);await p.click('[data-a=lista]');await p.waitForTimeout(200);await sh('10listo');
  for(const v of ['equipo-hoy','equipo-presupuestos','equipo-stock','obras','inicio']){await p.evaluate(x=>location.hash=x,v);await p.waitForTimeout(200);await sh('11'+v,1)}
  await p.evaluate(()=>document.querySelector('[data-a=resv]').click());await p.waitForTimeout(700);await sh('12reserva');
  console.log(tag,'errores',er);await c.close();
 }
});
