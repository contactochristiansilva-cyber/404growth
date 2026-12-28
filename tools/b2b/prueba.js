const fs=require('fs'),R='/home/claude/b2b/root/project/';
class DCLogic{constructor(p){this.props=p||{}} setState(o){this.state={...this.state,...o}}}
for(const f of fs.readdirSync(R).filter(x=>x.endsWith('.html'))){
 const h=fs.readFileSync(R+f,'utf8'); const js=h.match(/data-dc-script[^>]*>\n([\s\S]*?)<\/script>/)[1];
 const C=new Function('DCLogic',js+';return Component')(DCLogic); const c=new C({}); c.props={};
 const holes=[...new Set([...h.matchAll(/\{\{\s*([\w.]+)\s*\}\}/g)].map(m=>m[1]))].filter(x=>x!=='true');
 const v=c.renderVals(); const miss=holes.filter(x=>!(x in v)); 
 let n=0; for(const k of Object.keys(v)) if(typeof v[k]==='function'){ v[k]({target:{value:'10'}}); c.renderVals(); n++; }
 const l=[...h.matchAll(/href="([^"]+\.dc\.html)"/g)].map(m=>m[1]).filter(x=>!fs.existsSync(R+x));
 console.log(f.padEnd(32),'huecos',holes.length,'faltan',miss,'acciones',n,'enlaces rotos',l);
}
// hostelería: sumar y cambiar día
{const h=fs.readFileSync(R+'Hosteleria-Plataforma.dc.html','utf8');const js=h.match(/data-dc-script[^>]*>\n([\s\S]*?)<\/script>/)[1];const C=new Function('DCLogic',js+';return Component')(DCLogic);const c=new C();console.log(c.renderVals().total);c.renderVals().p0();c.renderVals().sd2();console.log(c.renderVals().total,c.renderVals().q0,c.renderVals().dia)}
for(const f of ['Main','Industria-Propuesta','Hosteleria-Propuesta','Tiendas-Propuesta']){const h=fs.readFileSync(R+f+'.dc.html','utf8');const js=h.match(/data-dc-script[^>]*>\n([\s\S]*?)<\/script>/)[1];const C=new Function('DCLogic',js+';return Component')(DCLogic);const c=new C();const v=c.renderVals();console.log(f,v.y,v.y1,v.y3,v.a,v.b,v.e,v.h);c.renderVals().so({target:{value:'60'}});console.log('  con 60 %:',c.renderVals().y)}
const K={obra:['Obra',[[1,1,2,8],[64,0,2,6],[13,1,1,5]]],ind:['Industria',[[1,0,0,0],[40,0,1,1],[5,1,1,0]]],host:['Hosteleria',[[200,1,1,0],[4000,3,4,1],[950,3,3,1]]],tien:['Tiendas',[[10,0,1,0],[150,1,1,1],[75,0,0,1]]]};
const out={};
for(const k in K){const h=fs.readFileSync(R+K[k][0]+'-Plataforma.dc.html','utf8');const js=h.match(/data-dc-script[^>]*>\n([\s\S]*?)<\/script>/)[1];const C=new Function('DCLogic',js+';return Component')(DCLogic);const c=new C();
 out[k]=[c.renderVals().zX];for(const [n,a,b,cc] of K[k][1]){c.setState({zz:{n,a,b,c:cc}});out[k].push(c.renderVals().zX)}
 c.renderVals().zGo();c.renderVals().zP();const v=c.renderVals();c.renderVals().zTx({target:{value:'Quiero 1.250 cosas'}});const w=c.renderVals();console.log(k,'paso',v.zBb,v.zT,v.zN,'| texto →',w.zN,w.zT);}
fs.writeFileSync('/tmp/js.json',JSON.stringify([K,out]));
