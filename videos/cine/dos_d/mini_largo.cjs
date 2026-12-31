// node saca2.cjs carpeta "escena:segundo,escena:segundo,..."
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');(async()=>{const [,,dir,L]=process.argv;fs.mkdirSync(dir,{recursive:true});
const s=http.createServer((q,r)=>fs.readFile(path.join(__dirname,decodeURIComponent(q.url.split('?')[0])),(e,d)=>{r.writeHead(e?404:200,{'content-type':q.url.endsWith('.html')?'text/html':q.url.endsWith('.js')?'text/javascript':'font/woff2'});r.end(d)})).listen(0);
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error('ERROR',e.message);process.exitCode=1});await p.goto(`http://127.0.0.1:${s.address().port}/${process.env.PAG||'largo.html'}`);await p.evaluate(()=>listo());
for(const i of L.split(',')){const d=await p.evaluate(i=>(globalThis.miniH||mini)(i),+i);fs.writeFileSync(path.join(dir,`mini${+i+1}.png`),Buffer.from(d.split(',')[1],'base64'))}await b.close();s.close()})()
