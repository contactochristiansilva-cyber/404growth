const {chromium}=require('playwright-core');const {spawn}=require('child_process');const fs=require('fs');
(async()=>{const [,,w,n,mode,a0,b0,outf]=process.argv;
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage();p.on('console',m=>/error|warn/.test(m.type())&&console.log(m.text().slice(0,900)));p.on('pageerror',e=>console.log(String(e.stack||e).slice(0,700)));
await p.goto(`http://127.0.0.1:8123/i.html?w=${w}&n=${n}&o=1080`);await p.waitForFunction('window.ok',null,{timeout:60000});
const f=async t=>Buffer.from((await p.evaluate(t=>{draw(t);return document.querySelector('canvas').toDataURL('image/jpeg',.94)},t)).split(',')[1],'base64');
if(mode=='still'){for(const t of a0.split(',')){const s=Date.now();fs.writeFileSync(`s_${t}.jpg`,await f(+t));console.log(t,Date.now()-s,'ms')}}
else{const o=outf+'.tmp.mp4';const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-c:v','libx264','-threads','1','-crf','16','-preset','medium','-pix_fmt','yuv420p',o]);for(let i=+a0;i<+b0;i++){ff.stdin.write(await f(i/24))}ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(!c)fs.renameSync(o,outf+'.mp4')}
await b.close()})();
