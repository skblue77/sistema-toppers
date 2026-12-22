// Fondos pintados y utileria de los recuerdos
import {T,V,C,cl,lp,ss,TAU,mat,flat,canvas,rng,softDisc} from '../motor.js';import {puff} from '../mundo.js';
// telon curvo pintado: a = angulo (0 = fondo -z, negativo hacia -x), R metros
export function telon(par,{R,a0,a1,y0,y1,w,h,f}){const n=48,p=[],u=[],ix=[];for(let i=0;i<=n;i++){const a=lp(a0,a1,i/n),x=R*Math.sin(a),z=-R*Math.cos(a);p.push(x,y0,z,x,y1,z);u.push(i/n,0,i/n,1);if(i)ix.push(i*2-2,i*2,i*2-1,i*2-1,i*2,i*2+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setIndex(ix);
 const X=a=>(a-a0)/(a1-a0)*w,Y=y=>(y1-y)/(y1-y0)*h,M=h/(y1-y0);const t=canvas(w,h,x=>f(x,X,Y,M,w,h));const m=new T.Mesh(g,new T.MeshBasicMaterial({map:t,side:T.DoubleSide,depthWrite:false,fog:false}));m.renderOrder=-9;m.frustumCulled=false;par.add(m);return m}
export const cielo=(x,Y,w,h,P)=>{const g=x.createLinearGradient(0,0,0,h);P.forEach(([y,c])=>g.addColorStop(cl(Y(y)/h),c));x.fillStyle=g;x.fillRect(0,0,w,h)};
// nube de dibujo: bolas con la panza plana, luz arriba
export function nube(x,cx,cy,s,sd,c1,c2,c3){const r=rng(sd),B=[];const n=7+(r()*4|0);for(let i=0;i<n;i++){const u=(i+.5)/n,e=Math.sin(Math.PI*u);B.push([cx+(u-.5)*s*2.6+(r()-.5)*s*.2,cy-e*s*.30*(.6+.8*r()),s*(.20+.30*e*(.6+.6*r()))])}
 const go=(dx,dy,k,c)=>{x.save();x.beginPath();x.rect(cx-s*3,cy-s*3,s*6,s*3+s*.16);x.clip();x.fillStyle=c;x.beginPath();for(const[a,b,q]of B){x.moveTo(a+dx+q*k,b+dy);x.arc(a+dx,b+dy,q*k,0,TAU)}x.fill();x.restore()};
 const g=x.createLinearGradient(0,cy-s*.9,0,cy+s*.2);g.addColorStop(0,c1);g.addColorStop(1,c2);go(0,0,1,g);if(c3){x.globalAlpha=.75;go(s*.05,-s*.045,.80,c3);x.globalAlpha=1}}
export function sol(x,px,py,R,c,cc){puff(x,px,py,R*7,c,.40);puff(x,px,py,R*3.2,c,.55);puff(x,px,py,R*1.7,cc,.8);x.fillStyle=cc;x.beginPath();x.arc(px,py,R,0,TAU);x.fill()}
export const loma=(x,w,h,f,c)=>{x.fillStyle=c;x.beginPath();x.moveTo(0,h);for(let i=0;i<=w;i+=8)x.lineTo(i,f(i));x.lineTo(w,h);x.fill()};
// manchas de sombra en el piso
export const sombra=(par,n,c='#4a2f46')=>Array.from({length:n},()=>{const m=new T.Mesh(new T.PlaneGeometry(1,1),flat(softDisc,{c,op:.5}));m.rotation.x=-Math.PI/2;m.renderOrder=1;par.add(m);return m});
export const ponS=(L,Q)=>L.forEach((m,i)=>{const q=Q[i];m.visible=!!q;if(q){m.position.set(q[0],.006+i*.0007,q[1]);m.scale.set(q[2],q[3],1);m.rotation.z=q[5]||0;m.material.opacity=q[4]??.5}});
export const lerp3=(a,b,k)=>a.map((v,i)=>lp(v,b[i],k));
// trazo tembloroso de crayon
export const trazo=(x,r,P,c,w,n=4)=>{x.strokeStyle=c;x.lineCap=x.lineJoin='round';for(let k=0;k<n;k++){x.globalAlpha=.5;x.lineWidth=w*(.4+.5*r());x.beginPath();P.forEach((p,i)=>{const a=p[0]+(r()-.5)*w*.7,b=p[1]+(r()-.5)*w*.7;i?x.lineTo(a,b):x.moveTo(a,b)});x.stroke()}x.globalAlpha=1};
