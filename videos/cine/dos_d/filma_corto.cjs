// node filma_corto.cjs tema carpeta desde hasta      : cuadros (30 por segundo), salta los que ya existen
// node filma_corto.cjs tema carpeta =1.2,3.4,...      : solo esos segundos
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');(async()=>{const [,,tema,dir,A,B]=process.argv;fs.mkdirSync(dir,{recursive:true});const T={html:'text/html',js:'text/javascript',json:'application/json',woff2:'font/woff2',png:'image/png',jpg:'image/jpeg'};
const s=http.createServer((q,r)=>fs.readFile(path.join(__dirname,decodeURIComponent(q.url.split('?')[0])),(e,d)=>{r.writeHead(e?404:200,{'content-type':T[q.url.split('?')[0].split('.').pop()]||'text/plain'});r.end(d)})).listen(0);
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error('ERROR',e.message);process.exitCode=1});await p.goto(`http://127.0.0.1:${s.address().port}/corto2d.html?t=${tema}`);await p.evaluate(()=>listo());
const L=A[0]=='='?A.slice(1).split(',').map(x=>Math.round(x*30)):Array.from({length:B-A},(_,i)=>+A+i);
for(const n of L){const f=path.join(dir,String(n).padStart(4,'0')+'.jpg');if(A[0]!='='&&fs.existsSync(f))continue;const d=await p.evaluate(n=>videoN(n),n);fs.writeFileSync(f+'.t',Buffer.from(d.split(',')[1],'base64'));fs.renameSync(f+'.t',f)}await b.close();s.close()})()
