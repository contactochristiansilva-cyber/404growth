const {chromium}=require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:402,height:874},deviceScaleFactor:2,isMobile:true,hasTouch:true,timezoneId:'Europe/Madrid',locale:'es-ES'});const p=await c.newPage();
await p.clock.install({time:new Date('2027-01-11T10:00:00+01:00')});await p.route('**/l/**',r=>r.abort());
await p.goto('http://127.0.0.1:8791/book.html');await p.clock.runFor(2500);
await p.addStyleTag({content:'*,*:before,*:after{transition:none!important;animation-duration:.01s!important}.strip,.wa-fab,[id*=cookie],.ck{display:none!important}'});
const Y=()=>p.evaluate(()=>{const r=document.querySelector('#reservar');document.documentElement.style.scrollBehavior='auto';scrollTo(0,r.getBoundingClientRect().top+scrollY-14)});
const pos=async l=>{const r=await l.boundingBox();return [r.x+r.width/2,r.y+r.height/2]};const out=[];let n=0;
const shot=async()=>{await Y();await p.clock.runFor(900);await Y();await p.waitForTimeout(900);await p.screenshot({path:`bk${n++}.png`})};
await shot();let d=p.locator('.bk-day').nth(2);out.push(await pos(d));await d.click({force:true});await p.clock.runFor(600);
await shot();console.log(await p.evaluate(()=>[...document.querySelectorAll('#reservar button')].filter(x=>x.offsetParent).map(b=>b.className+'|'+b.textContent.trim().slice(0,20)).join(' ; ')));
let h=p.locator('#reservar button').filter({hasText:/^\d\d:\d\d/}).nth(1);out.push(await pos(h));await h.click({force:true});await p.clock.runFor(900);await shot();
console.log(await p.evaluate(()=>[...document.querySelectorAll('#reservar input,#reservar button')].filter(x=>x.offsetParent).map(b=>b.id+b.className+'|'+(b.placeholder||b.textContent).slice(0,20)).join(' ; ')));
console.log(JSON.stringify(out));fs.writeFileSync('bk.json',JSON.stringify(out));await b.close()})()
