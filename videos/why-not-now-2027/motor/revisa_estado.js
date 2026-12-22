// node revisa_estado.js [parte] [partes]  -> comprueba que cada cuadro sale igual venga de donde venga (que ninguna escena deje "restos" en otra)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),p=require('path');
const K=+(process.argv[2]||0),NK=+(process.argv[3]||1);
(async()=>{const s=http.createServer((q,r)=>{const f=p.join(__dirname,q.url=='/'?'index.html':q.url.split('?')[0]=='/'?'index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':/\.m?js$/.test(f)?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(0);
const B=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const g=await B.newPage();g.on('pageerror',e=>console.log('ERR',e.message));
await g.goto('http://localhost:'+s.address().port+'/?sc=.05');await g.waitForFunction('window.ready',null,{timeout:60000});
const R=await g.evaluate(async([K,NK])=>{const {tramos}=await import('./guion.js'),{post,postReset,cam}=await import('./motor.js');
 const v=x=>x==null?null:typeof x=='number'?+x.toFixed(5):typeof x=='boolean'||typeof x=='string'?x:x.isColor?[x.r,x.g,x.b].map(v):x.isVector2||x.isVector3||x.isVector4||x.isQuaternion?x.toArray().map(v):x.isMatrix4||x.isMatrix3?x.elements.map(v):x.isTexture?'tex'+x.id:Array.isArray(x)?x.map(v):typeof x=='object'?'obj':String(x);
 const nom=(o,i)=>o.id+':'+o.type+(o.name?'('+o.name+')':'');
 const ser=S=>{const D={};let i=0;const rec=(o,vis,path)=>{const id=nom(o,i++);const ok=vis&&o.visible&&!(o.material&&!o.children.length&&o.material.transparent&&!o.material.uniforms&&o.material.opacity<.002);if(ok){const k=path+'/'+id;D[k+'.pos']=v(o.position);D[k+'.rot']=v(o.quaternion);D[k+'.esc']=v(o.scale);const m=o.material;if(m){D[k+'.op']=v(m.opacity);if(m.color)D[k+'.col']=v(m.color);if(m.map)D[k+'.map']=v(m.map);if(m.uniforms)for(const u in m.uniforms)D[k+'.u.'+u]=v(m.uniforms[u].value)}}else D[path+'/'+id+'.oculto']=1;for(const c of o.children)rec(c,ok,path+'/'+id)};rec(S,true,'');return D};
 const estado=(f,t)=>{postReset();const r=f(t);const D=ser(r.scene);for(const k in post)D['post.'+k]=v(post[k]);D['cam.p']=v(cam.position);D['cam.q']=v(cam.quaternion);D['cam.f']=cam.fov;(r.texts||[]).forEach((x,i)=>{if(!(x.a>.01)&&!(x.brk>0))return;for(const k in x)D['textos/'+i+'.'+k]=v(x[k]);D['textos/'+i+'.at']=v(x.at)});return D};
 const prev=tramos.flatMap(s=>[.6].map(k=>[s[2],s[0]+(s[1]-s[0])*k,s[2].name]));const out=[];let n=0;
 for(const[i,s]of tramos.entries())if(i%NK==K)for(const k of[.05,.45,.9]){const t=s[0]+(s[1]-s[0])*k;let ref=null;const seen=new Set();
  for(const[f,tp,nm]of prev){f(tp);const D=estado(s[2],t);n++;if(!ref){ref=D;continue}
   for(const q of new Set([...Object.keys(ref),...Object.keys(D)]))if(JSON.stringify(ref[q])!==JSON.stringify(D[q])&&!seen.has(q)){seen.add(q);out.push([s[2].name,+t.toFixed(2),nm+'@'+tp.toFixed(1),q,JSON.stringify(ref[q])?.slice(0,60),JSON.stringify(D[q])?.slice(0,60)])}}}
 return{n,out}},[K,NK]);
const G={};for(const[esc,t,prev,q,a,b]of R.out){const k=esc+' | '+q.split('/').slice(-1)[0].replace(/^\d+:/,'')+' | '+q.split('/').slice(-3).join('/');(G[k]??=[]).push([t,prev,a,b])}
console.log(R.n,'estados comparados,',R.out.length,'diferencias en',Object.keys(G).length,'propiedades');for(const k in G)console.log(k,'x'+G[k].length,JSON.stringify(G[k][0]));
await B.close();s.close();process.exit(R.out.length?1:0)})().catch(e=>{console.log('FALLO',e.message);process.exit(2)});
