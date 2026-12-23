// CLIP=carpeta_del_clip node render.js video a b paso carpeta sub [lista de segundos separados por coma]   (a, b en cuadros)
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
(async()=>{const [,,v,a,b,p,dir,sub,lista]=process.argv;fs.mkdirSync(dir,{recursive:true});
const s=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),f=u.startsWith('/clip/')?path.join(process.env.CLIP||'clip',path.basename(u)):path.join(__dirname,u);fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':f.endsWith('.jpg')?'image/jpeg':'font/woff2'});r.end(d)})}).listen(0);
const br=await chromium.launch(),pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>{console.error('ERROR',e.message);process.exitCode=1});pg.on('console',m=>console.log(m.text()));
await pg.goto(`http://127.0.0.1:${s.address().port}/index.html?v=${v}`);await pg.evaluate(()=>listo());
const L=lista?lista.split(',').map(x=>Math.round(+x*30)):Array.from({length:Math.ceil((b-a)/p)},(_,i)=>+a+i*p);
for(const f of L){const n=path.join(dir,String(f).padStart(4,'0')+'.jpg');if(process.env.SKIP&&fs.existsSync(n))continue;const d=await pg.evaluate(([f,s])=>cuadro(f,s),[f,+sub]);fs.writeFileSync(n,Buffer.from(d.split(',')[1],'base64'))}
await br.close();s.close()})()
