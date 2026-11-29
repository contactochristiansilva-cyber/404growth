window.__cap=window.__cap||{};
(function(){
 if(window.__hooked)return; window.__hooked=1;
 const O=XMLHttpRequest.prototype.open,H=XMLHttpRequest.prototype.setRequestHeader,Sd=XMLHttpRequest.prototype.send;
 XMLHttpRequest.prototype.open=function(m,u){this.__u=u;this.__h={};return O.apply(this,arguments)};
 XMLHttpRequest.prototype.setRequestHeader=function(k,v){(this.__h||(this.__h={}))[k]=v;return H.apply(this,arguments)};
 XMLHttpRequest.prototype.send=function(b){try{if(typeof b==='string'&&b.indexOf('fb_api_req_friendly_name')>=0){const n=new URLSearchParams(b).get('fb_api_req_friendly_name');if(!window.__cap[n])window.__cap[n]={u:this.__u,h:Object.assign({},this.__h),b}}}catch(e){}return Sd.apply(this,arguments)};
 const F=window.fetch;window.__F=F;window.fetch=function(i,o){try{const b=o&&o.body;if(typeof b==='string'&&b.indexOf('fb_api_req_friendly_name')>=0){const n=new URLSearchParams(b).get('fb_api_req_friendly_name');if(!window.__cap[n]){const h={};const hh=o.headers;if(hh){if(hh instanceof Headers)hh.forEach((v,k)=>h[k]=v);else Object.assign(h,hh);}window.__cap[n]={u:typeof i==='string'?i:i.url,h,b}}}}catch(e){}return F.apply(this,arguments)};
})();
window.gq=async(name,vars)=>{const c=window.__cap[name];if(!c)return{err:'nocap'};const p=new URLSearchParams(c.b);let v={};try{v=JSON.parse(p.get('variables')||'{}')}catch(e){}p.set('variables',JSON.stringify(Object.assign(v,vars)));const r=await window.__F(c.u,{method:'POST',headers:c.h,body:p.toString(),credentials:'include'});if(r.status!==200)return{err:r.status};const t=await r.text();try{return JSON.parse(t.replace(/^for \(;;\);/,''))}catch(e){return{err:'parse'}}};
window.__nav=(path)=>{history.pushState({},'',path);window.dispatchEvent(new PopStateEvent('popstate',{state:{}}));};
'cap ok';
