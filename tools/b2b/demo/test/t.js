const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const srv=http.createServer((q,r)=>{let p=path.join(__dirname,'out',decodeURIComponent(q.url.split('?')[0]));if(p.endsWith('/'))p+='index.html';fs.readFile(p,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html','.jpg':'image/jpeg'}[path.extname(p)]||'text/plain'});r.end(b)})}).listen(8123);
module.exports=async(f,o={})=>{const b=await chromium.launch(o.exe?{executablePath:o.exe}:{});try{await f(b)}finally{await b.close();srv.close()}};
