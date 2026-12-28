/* todas las familias sin navegador: catálogo, lectura de los ejemplos y totales */
const fs=require('fs'),vm=require('vm'),dir=__dirname+'/cat/';
const F=process.argv[2]?[process.argv[2]]:fs.readdirSync(dir).map(f=>f.replace('.js',''));
const el=()=>({setAttribute(){},getAttribute(){return ''},addEventListener(){},querySelectorAll:()=>[],querySelector:()=>el(),style:{},innerHTML:'',classList:{toggle(){}},offsetTop:0,offsetHeight:0});
for(const f of F){ for(const alm of [['A1'],['A1','A2'],['A1','A2','A3']]){
  const ctx={console,Intl,setTimeout,clearTimeout,location:{hostname:'x',hash:''},localStorage:{getItem:()=>null,setItem(){}},addEventListener(){},scrollTo(){},scrollY:0,decodeURIComponent,encodeURIComponent};
  ctx.window=ctx; ctx.document={getElementById:()=>el(),querySelector:()=>el(),querySelectorAll:()=>[],addEventListener(){},activeElement:null}; vm.createContext(ctx);
  ctx.ICONOS=new Proxy({},{get:()=>''}); ctx.EMP={n:'Prueba',slug:'x',img:'',alm,z:{p:['Pueblo','Villa','Aldea'],c:'Arrieta',sal:'Mikel',com:'Iker',a:['Goiri','Ibai','Uribe','Lasa','Egia']}};
  vm.runInContext(fs.readFileSync(dir+f+'.js','utf8'),ctx); const S=ctx.SECTOR;
  vm.runInContext(fs.readFileSync(__dirname+'/motor.js','utf8'),ctx); const D=ctx.__demo;
  if(alm.length<3){D.S();continue}
  const refs=S.arts.map(a=>a[0]); console.log('==',f,refs.length,'art.');
  for(const k of [...S.kits.map(k=>k[1])]) for(const r in k) if(!refs.includes(r)) console.log('  KIT MAL',r);
  for(const x of S.px.suelto) if(!refs.includes(x[1])) console.log('  SUELTO MAL',x[1]);
  for(const x of (S.px.extra||[])) if(!refs.includes(x)) console.log('  EXTRA MAL',x);
  for(const r in (S.fotos||{})) if(!refs.includes(r)) console.log('  FOTO MAL',r);
  for(const t of [S.px.txt,...S.px.ej.map(e=>e[1])]){const q=D.leer(t),T=D.presu(q); console.log('  «'+t+'»\n     →',q.t,'|',q.he.join(', '),q.su.length?'| SUP '+q.su.join(' '):'',q.fuera.length?'| FUERA '+q.fuera:'','\n     ',T.L.map(l=>l[1]+'×'+l[0]).join(' '),'=',T.t,T.d?'(dto '+T.d+')':'')}
}}
