import {T,V,C,canvas,rng,flat,cl,lp,ss} from './motor.js';
const hex=(c,a)=>{const k=new T.Color(c);return`rgba(${k.r*255|0},${k.g*255|0},${k.b*255|0},${a})`};export {hex};
export function puff(x,px,py,r,c,a){const g=x.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,hex(c,a));g.addColorStop(.45,hex(c,a*.6));g.addColorStop(1,hex(c,0));x.fillStyle=g;x.fillRect(px-r,py-r,2*r,2*r)}
export function dome(par,o){const tx=canvas(2048,1024,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);o.stops.forEach(([k,c])=>g.addColorStop(k,c));x.fillStyle=g;x.fillRect(0,0,w,h);const r=rng(o.seed||5);
  if(o.sun)for(const du of[0,-w,w]){const[u,v,c,R]=o.sun;puff(x,u*w+du,v*h,R*5,c,.35);puff(x,u*w+du,v*h,R*2.4,c,.55)}
  for(const L of o.clouds||[])for(let i=0;i<L.n;i++){const px=r()*w,py=lp(L.y0,L.y1,r())*h,rr=lp(L.r0,L.r1,r());x.save();for(const du of[0,-w,w]){if(px+du<-rr*4||px+du>w+rr*4)continue;x.setTransform(L.sx||1,0,0,L.sy||1,(px+du)*(1-(L.sx||1)),py*(1-(L.sy||1)));puff(x,px+du,py,rr,L.c[r()*L.c.length|0],L.a*(.5+r()*.5))}x.restore()}
  if(o.stars)for(let i=0;i<o.stars;i++){x.fillStyle=`rgba(220,230,255,${.2+r()*.6})`;const s=r()<.1?2:1.2;x.fillRect(r()*w,r()*h*.42,s,s)}
  if(o.sun){const[u,v,c,R,cc]=o.sun;puff(x,u*w,v*h,R*1.5,cc||'#fff6da',.9);x.fillStyle=cc||'#fff6da';x.beginPath();x.arc(u*w,v*h,R*.55,0,7);x.fill()}});
 const m=new T.Mesh(new T.SphereGeometry(180,48,32),new T.MeshBasicMaterial({map:tx,side:T.BackSide,depthWrite:false,transparent:true,fog:false}));m.renderOrder=-10;m.frustumCulled=false;par.add(m);return m}
// banco de nubes pintado (cartel): cima iluminada, base en sombra
export function cloudTex(seed,top,body,low,w=1024,h=512){return canvas(w,h,x=>{const r=rng(seed),P=[];for(let i=0;i<70;i++){const u=r(),e=Math.sin(Math.PI*u);P.push([u*w*.84+w*.08,h*.62-e*h*.3*(r()*.9+.1),h*(.07+.13*e*r()+.03)])}P.sort((a,b)=>a[1]-b[1]);
 for(const[a,b,c]of P)puff(x,a,b-c*.22,c*1.25,top,.55);for(const[a,b,c]of P)puff(x,a+c*.1,b+c*.35,c*1.2,body,.6);for(let i=0;i<40;i++)puff(x,(.08+.84*r())*w,h*(.66+.12*r()),h*.16,low,.5);
 const g=x.createLinearGradient(0,h*.62,0,h*.98);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,1)');x.globalCompositeOperation='destination-out';x.fillStyle=g;x.fillRect(0,0,w,h)})}
export const shapeTex=(w,h,f)=>canvas(w,h,f);
// rayo: polilinea con ramas
export function boltTex(seed){return canvas(512,1024,(x,w,h)=>{const r=rng(seed);const go=(a,b,wd,len)=>{let px=a,py=b,dir=(r()-.5)*.5;x.beginPath();x.moveTo(px,py);const P=[];while(py<b+len&&py<h-10){py+=14+r()*26;px+=(r()-.5)*56+dir*22;x.lineTo(px,py);P.push([px,py])}for(const[l,al,c]of[[wd*9,.10,'#7fa6ff'],[wd*4,.25,'#a9c4ff'],[wd,1,'#ffffff']]){x.lineWidth=l;x.globalAlpha=al;x.strokeStyle=c;x.lineJoin='round';x.stroke()}if(wd>2)for(const p of P)if(r()<.14)go(p[0],p[1],wd*.45,120+r()*260)};go(w*.5,0,5,h)})}
