const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),p=require('path');
fs.mkdirSync('out',{recursive:true});
const [,,a,b,step,tag]=process.argv;
(async()=>{const s=http.createServer((q,r)=>{const f=p.join(__dirname,q.url.split('?')[0]=='/'?'index.html':q.url);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':'text/html'});r.end(fs.readFileSync(f))}).listen(0);
const B=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const g=await B.newPage();g.on('pageerror',e=>console.log('ERR',e.message));g.on('console',m=>m.type()=='error'&&console.log(m.text()));
await g.goto('http://localhost:'+s.address().port+'/');await g.waitForFunction('window.ready',null,{timeout:40000});const t0=Date.now();let n=0;
for(let i=+a;i<+b;i+=+step){const d=await g.evaluate(t=>window.draw(t),i/30);fs.writeFileSync(`out/${tag}_${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'));n++}
console.log(n,'cuadros',((Date.now()-t0)/n/1000).toFixed(2),'s/cuadro');await B.close();s.close()})()
