// 9/12/2026: tiendas con +10.000 seguidores (Chris: más «educadas»), anuncios en Meta como plus.
S.FMIN=10000;S.FMAX=600000;
S.CAN=/(canarias|tenerife|gran canaria|las palmas|lanzarote|fuerteventura|la palma\b|la gomera|el hierro|ceuta|melilla)/i;
S.score=(r)=>{let s=0;const why=[];const ni=S.NICHE(r);
 if(ni==='moda'||ni==='sneakers')s+=2;else if(ni==='cosmetica'||ni==='joya')s+=1;else if(ni==='fuera'){s-=10;why.push('fuera');}else{s-=3;why.push('nicho?');}
 if(r.sig.length)s+=2;else{why.push('no dice que envía');}
 if(S.web(r).length){why.push('web?');}
 if(r.lastDays<=7)s+=2;else if(r.lastDays<=14)s+=1;else{s-=6;why.push('inactiva');}
 if(r.ph.length)s+=2;else if(r.fx.length){s-=1;why.push('solo fijo');}else{s-=2;why.push('sin tel');}if(r.wa)s+=1;
 if(r.eng>=0.5)s+=1;else if(r.eng<0.15){s-=2;why.push('eng-');}
 if(r.multi.length||r.pins>=2)s+=1;
 const loc=r.city+' '+r.addr+' '+r.bio;
 if(r.kids){s-=3;why.push('kids');}if(r.arab){s-=10;why.push('ARAB');}if(r.latam){s-=10;why.push('latam');}if(S.CAN.test(loc)){s-=10;why.push('canarias');}
 if(!r.city&&!r.addr&&!/📍|c\/|calle|avda|plaza|tienda f[ií]sica/i.test(r.bio)){s-=1;why.push('¿tienda física?');}
 return{s,why};};
S.dump=(arr)=>{let a=document.getElementById('__d');if(!a){a=document.createElement('article');a.id='__d';a.style.cssText='position:fixed;inset:0;z-index:999999;background:#fff;color:#000;overflow:auto;font:12px monospace;white-space:pre-wrap';document.body.appendChild(a);}a.textContent=typeof arr==='string'?arr:JSON.stringify(arr);return a.textContent.length;};
S.undump=()=>{const a=document.getElementById('__d');if(a)a.remove();};
'over51 ok';
