// node revisa_textos.js [paso s]  -> mide cuanto tiempo se puede leer cada texto, si dos textos se pisan y si algo sale de la zona segura (4 navegadores a la vez)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),p=require('path');
const paso=+(process.argv[2]||1/15),NP=4;
(async()=>{const s=http.createServer((q,r)=>{const f=p.join(__dirname,q.url.split('?')[0]=='/'?'index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':/\.m?js$/.test(f)?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(0);
const {FIN:fin}=await import('./tiempos.mjs'),ts=[];for(let t=paso/2;t<fin;t+=paso)ts.push(t);const M=new Map();
await Promise.all([...Array(NP)].map(async(_,w)=>{const B=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const g=await B.newPage();g.on('pageerror',e=>console.log('ERR',e.message));
 await g.goto('http://localhost:'+s.address().port+'/?sc=.1');await g.waitForFunction('window.ready',null,{timeout:60000});
 for(let i=w;i<ts.length;i+=NP)M.set(ts[i],await g.evaluate(t=>{window.frame(t,1);return window.textos()},ts[i]));await B.close()}));
const T={},pisa={},fuera={};for(const t of ts){const L=M.get(t);
 for(const c of L)if(c.a>.6){const k=c.s;(T[k]||=[]).push(t);if(c.x0<30||c.x1>1050||c.y0<110||c.y1>1600)(fuera[k]||=[]).push(t)}
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];if(a.a<.5||b.a<.5||a.s==b.s)continue;const w=Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0),h=Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0);if(w>8&&h>6)(pisa[a.s+' × '+b.s]||=[]).push(t)}}
const tramos=v=>{const r=[];for(const t of v){const u=r.at(-1);if(u&&t-u[1]<paso*1.6)u[1]=t;else r.push([t,t])}return r.map(([a,b])=>[a-paso/2,b+paso/2])};
let mal=0;const F=[];for(const[k,v]of Object.entries(T))for(const[a,b]of tramos(v))F.push([a,b,k]);F.sort((x,y)=>x[0]-y[0]);
const etiq=/^(MOTIVATION|TALENT|EXCUSES|EGO|DISCIPLINE|MOM|NIGHT \d+|\d – \d)$/;
for(const[a,b,k]of F){const nec=etiq.test(k)?1:Math.max(1.5,.6+k.length/12),d=b-a,ok=d>=nec-.06;if(!ok)mal++;console.log((ok?'  ':'! ')+a.toFixed(2).padStart(6)+'–'+b.toFixed(2).padEnd(6)+d.toFixed(2).padStart(6)+' s  (hace falta '+nec.toFixed(2)+')  '+k)}
const lista=(n,o)=>{const e=Object.entries(o).filter(([,v])=>v.length*paso>.12);console.log(n+': '+(e.length?'':'ninguno'));for(const[k,v]of e)console.log('   '+k+'  '+tramos(v).map(([a,b])=>a.toFixed(2)+'–'+b.toFixed(2)).join(', '))};
lista('Textos que se pisan',pisa);lista('Fuera de la zona segura',fuera);console.log(mal?mal+' textos cortos':'todos los textos dan tiempo a leerse');s.close()})();
