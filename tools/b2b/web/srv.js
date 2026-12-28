const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');const S='/home/claude/b2b/site';
const TY={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.jpg':'image/jpeg','.webp':'image/webp'};
module.exports=async(f,port=8130)=>{const srv=http.createServer((q,r)=>{let p=path.join(S,decodeURIComponent(q.url.split('?')[0]));if(p.endsWith('/'))p+='index.html';fs.readFile(p,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':TY[path.extname(p)]||'text/plain'});r.end(b)})}).listen(port);
 const b=await chromium.launch();try{await f(b,'http://localhost:'+port)}finally{await b.close();srv.close()}};
