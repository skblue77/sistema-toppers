// node exporta_sonido.js salida.json  -> en cada instante (60 por segundo): donde estan la camara y los carros, a que velocidad van y si la camara es el casco. El sonido se construye con esto.
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),p=require('path');
(async()=>{const s=http.createServer((q,r)=>{const f=p.join(__dirname,q.url.split('?')[0]=='/'?'index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':/\.m?js$/.test(f)?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(0);
const B=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),g=await B.newPage();g.on('pageerror',e=>console.log('ERR',e.message));
await g.goto('http://localhost:'+s.address().port+'/?sc=.05');await g.waitForFunction('window.ready',null,{timeout:90000});
const {FIN}=await import('./tiempos.mjs'),n=Math.round(FIN*60),D=[];
for(let i=0;i<n;i+=300)D.push(...await g.evaluate(async([i,n])=>{const q=await import('./escenas/equipo.js'),m=await import('./motor.js'),{tramos}=await import('./guion.js'),{guion}=await import('./tiempos.mjs'),o=[],nom={YOU:q.A,Z:q.Z,...q.R};
 for(let k=i;k<Math.min(n,i+300);k++){const v=k/60+1/1200,t=guion(v),s=tramos.find(s=>t>=s[0]-1e-6&&t<s[1]-1e-6)||tramos.at(-1);for(const c of Object.values(nom))c.ver(false);q.Ca.usa(false);s[2](t);const c=m.cam,e=c.matrixWorld.elements,r=v=>+v.toFixed(3),A={};for(const[j,a]of Object.entries(nom))if(a.g.visible&&a.e)A[j]=[r(a.e.p.x),r(a.e.p.y),r(a.e.p.z),r(a.e.v)];
  o.push({t:r(v),g:+t.toFixed(4),s:s[2].name,c:[r(e[12]),r(e[13]),r(e[14])],d:[r(e[0]),r(e[1]),r(e[2])],f:r(c.fov),cab:q.Ca.g.visible?1:0,a:A})}return o},[i,n]));
fs.writeFileSync(process.argv[2],JSON.stringify(D));console.log(D.length,'instantes');await B.close();s.close()})();
