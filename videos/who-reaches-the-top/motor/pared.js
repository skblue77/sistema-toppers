// La montaña de noche: pared con nieve que se repite hacia arriba, vacio con montañas lejanas, nubes, nieve que cae y cuerdas
import * as M from './motor.js';import {T,V,C,cl,lp,ss,TAU,mat,inkMat,mesh,glow,plane,flat,Streaks,rng,canvas,cam,noise,softDisc,beamTex,light} from './motor.js';
import {puff,cloudTex} from './mundo.js';import {cone} from './personajes.js';
export const S=new T.Scene();
export const env=M.Env({amb:'#93a4d4',shade:'#5a648e',L:[-.62,.62,.48],rim:'#7f9fe4',rimD:[-.85,.4,-.4],fog:'#0b1226',fn:14,ff:60});
const NOCHE={amb:C('#a3b2de'),shade:C('#59628c'),rim:C('#7f9fe4'),fog:C('#0b1226'),fn:14,ff:60},ALBA={amb:C('#f3dfd6'),shade:C('#9a7cae'),rim:C('#ffc271'),fog:C('#c98aa0'),fn:22,ff:110},ABISMO={amb:C('#5a6796'),shade:C('#343c60'),rim:C('#4a64a8'),fog:C('#050912'),fn:8,ff:36};
export function luz(k=0,o=0){const A=NOCHE,B=k>0?ALBA:ABISMO,q=k>0?k:o;for(const[u,n]of[['uAmb','amb'],['uShade','shade'],['uRim','rim'],['uFogC','fog']])env[u].value.lerpColors(A[n],B[n],q);env.uFogN.value=lp(A.fn,B.fn,q);env.uFogF.value=lp(A.ff,B.ff,q)}
/* ---------- roca: caras planas con nieve encima, se repite cada HY ---------- */
export const HY=16,ZB=3.15;const Z0=-17,ST=.52;
const roca=(()=>{const nz=Math.round((ZB-Z0)/ST),ny=Math.round(HY/ST),r=rng(41),J=[];for(let j=0;j<ny;j++){J.push([]);for(let i=0;i<=nz;i++)J[j].push([r(),r(),r()])}
 const X=(y,z,q)=>{const t=y/HY*TAU,far=z>0?.16*ss(2.2,3,z):ss(2.2,4.6,-z),e=.09+.55*far;let x=Math.sin(t*2+z*1.3)*.5+Math.sin(t*5+z*2.1+1)*.32+Math.sin(t*3-z*.9)*.4;x=x*e+(q-.5)*(.16+.30*far);const esc=((y/HY*7+Math.sin(z*.8)*.25)%1+1)%1;return x-.22*esc*(.35+far)+.12};
 const pt=(j,i)=>{const jj=((j%ny)+ny)%ny,q=J[jj][i],borde=i==0||i==nz,y=j*ST+(q[0]-.5)*ST*.62,z=Z0+i*ST+(borde?0:(q[1]-.5)*ST*.62);return[X(jj*ST+(q[0]-.5)*ST*.62,z,q[2]),y,z]};
 const p=[],t=[],k=rng(7),a=V(),b=V(),n=V();const cara=(A,B,Cc)=>{a.set(B[0]-A[0],B[1]-A[1],B[2]-A[2]);b.set(Cc[0]-A[0],Cc[1]-A[1],Cc[2]-A[2]);n.crossVectors(a,b).normalize();p.push(...A,...B,...Cc);const up=n.y,sn=up>.20?1:up>.10?.55:0,v=.80+.28*k(),c=sn==1?[.86,.92,1.06]:sn?[.52,.60,.80]:[.265*v,.305*v,.435*v];for(let i=0;i<3;i++)t.push(...c,0)};
 for(let j=0;j<ny;j++)for(let i=0;i<nz;i++){const A=pt(j,i),B=pt(j,i+1),D=pt(j+1,i),E=pt(j+1,i+1);if((i+j)%2){cara(A,B,E);cara(A,E,D)}else{cara(A,B,D);cara(B,E,D)}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('tinte',new T.Float32BufferAttribute(t,4));g.setAttribute('uv',new T.Float32BufferAttribute(new Float32Array(p.length/3*2),2));g.computeVertexNormals();
 // canto: el corte oscuro de la pared, lo que la hace parecer un dibujo plano
 const q=[],ln=[];for(let j=0;j<=ny;j++){const A=pt(j,nz);ln.push(V(A[0],A[1],A[2]));if(j){const B=pt(j-1,nz);q.push(B[0],B[1],ZB,16,B[1],ZB,A[0],A[1],ZB,A[0],A[1],ZB,16,B[1],ZB,16,A[1],ZB)}}
 const h=new T.BufferGeometry();h.setAttribute('position',new T.Float32BufferAttribute(q,3));h.computeVertexNormals();
 const L=new T.TubeGeometry(new T.CatmullRomCurve3(ln,false,'catmullrom',.02),ny*3,.022,6);return{g,h,L,X}})();
const cantoT=canvas(512,512,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);const r=rng(9);for(let i=0;i<90;i++){x.fillStyle=`rgba(20,28,60,${r()*.35})`;x.beginPath();const a=r()*w,b=r()*h,l=20+r()*90;x.moveTo(a,b);x.lineTo(a+l,b+r()*24-6);x.lineTo(a+l*.7,b+10+r()*30);x.fill()}});
const mR=mat(env,'#ffffff',{vc:1,nr:1}),mC=mat(env,'#1b2340',{band:1,nr:1}),mN=mat(env,'#dfe9ff',{nr:1}),mRo=mat(env,'#46527a',{band:.35,nr:1}),mI=inkMat(env,.016),mL=mat(env,'#070a14',{glow:1});
// peñascos con contorno y su gorro de nieve
const pen=(()=>{const r=rng(23),A=[],B=[];for(let i=0;i<46;i++){let z=Z0+1+r()*(ZB-Z0-1.4);const lib=Math.abs(z)<2.35;const y=r()*HY,s=lib?.10+.10*r():.28+r()*.62;if(lib){z=[-1.28,-.42,.42,1.28,-2.2,2.3][r()*6|0]+(r()-.5)*.14}const o=new T.Object3D();o.position.set(lib?.06:-.05,y,z);o.rotation.set(r()*6,r()*6,r()*6);o.scale.set(s*(.8+.5*r()),s*(.6+.5*r()),s*(1+.9*r()));o.updateMatrix();A.push(o.matrix.clone());o.rotation.set(0,0,-.10);o.position.y+=s*.42;o.position.x-=.02*s;o.scale.set(s*.95,s*.34,s*1.25);o.updateMatrix();B.push(o.matrix.clone())}return{A,B}})();
const icos=new T.IcosahedronGeometry(1,0),bola=new T.SphereGeometry(1,14,8);
const inst=(g,m,L,par)=>{const o=new T.InstancedMesh(g,m,L.length);L.forEach((x,i)=>o.setMatrixAt(i,x));o.frustumCulled=false;par.add(o);return o};
const trozos=[0,1,2,3].map(()=>{const g=new T.Group();S.add(g);g.add(new T.Mesh(roca.g,mR));const c=new T.Mesh(roca.h,mC);g.add(c);const l=new T.Mesh(roca.L,mL);g.add(l);inst(icos,mRo,pen.A,g);inst(M.hull(icos),mI,pen.A,g);inst(bola,mN,pen.B,g);inst(M.hull(bola),mI,pen.B,g);return g});
export const paredX=(y,z)=>roca.X(((y%HY)+HY)%HY,z,.5);
export function pared(y,ver=true,tope=1e9,solo=false){const n=Math.floor(y/HY-.5);trozos.forEach((g,i)=>{const k=n-1+i;g.visible=ver&&k*HY<tope;for(let j=1;j<7;j++)g.children[j].visible=!solo;g.position.y=k*HY})}
/* ---------- repisas ---------- */
const Rk=(s)=>{const g=new T.IcosahedronGeometry(1,1),p=g.attributes.position,r=rng(s),m=new Map();for(let i=0;i<p.count;i++){const k=[p.getX(i),p.getY(i),p.getZ(i)].map(v=>v.toFixed(2)).join();if(!m.has(k))m.set(k,.82+.3*r());const e=m.get(k);let y=p.getY(i)*e;if(y>.12)y=.12;p.setXYZ(i,p.getX(i)*e,y,p.getZ(i)*e)}g.computeVertexNormals();return g};
export class Repisa{constructor(par,o={}){const g=this.g=new T.Group();par.add(g);const L=o.l||1.5,W=o.w||1.3;const r=mesh(Rk(o.s||3),mat(env,'#4b5880',{band:.35,nr:1}),inkMat(env,.015),g);r.scale.set(L*.62,o.h||.62,W*.62);r.position.set(-L*.36,-(o.h||.62)*.12-.03,0);
  const n=this.n=mesh(new T.SphereGeometry(1,30,12),mat(env,'#dfe9ff',{nr:1}),inkMat(env,.013),g);n.scale.set(L*.60,.085,W*.60);n.position.set(-L*.36,-.035,0);
  this.hielo=[];const q=rng(o.s||3);for(let i=0;i<7;i++){const h=mesh(new T.ConeGeometry(.035+.03*q(),.2+.32*q(),7),mat(env,'#bcd6ff',{glow:.25}),inkMat(env,.008),g);const a=Math.PI*(.62+.76*q());h.position.set(-L*.36+Math.cos(a)*L*.52,-.2,Math.sin(a*1.7)*W*.4);h.rotation.x=Math.PI;this.hielo.push(h)}}
 at(x,y,z=0,ver=true){this.g.position.set(x,y,z);this.g.visible=ver;return this}}
/* ---------- piso del comienzo ---------- */
export const piso=new T.Group();S.add(piso);{const b=mesh(new T.BoxGeometry(9,1.2,26),mat(env,'#cfdcf8',{nr:1}),inkMat(env,.014),piso);b.position.set(-4.4,-.6,-9.8);const r=rng(4);for(let i=0;i<20;i++){const s=.3+r()*.7,m=mesh(bola,mN,inkMat(env,.013),piso);m.scale.set(s*1.3,s*.35,s*1.6);m.position.set(i<9?-.1-r()*.25:-3.2-r()*4,-.03,i<9?-9+i*1.55:-9+r()*12)}}
/* ---------- cielo y vacio ---------- */
const domo=(f)=>{const tx=canvas(3072,1536,f);const m=new T.Mesh(new T.SphereGeometry(180,56,36),new T.MeshBasicMaterial({map:tx,side:T.BackSide,depthWrite:false,transparent:true,fog:false}));m.renderOrder=-10;m.frustumCulled=false;S.add(m);return m};
const estre=(x,w,h,n,sd,y1)=>{const r=rng(sd);for(let i=0;i<n;i++){const s=r()<.06?3.4:r()<.3?2.2:1.5;x.fillStyle=`rgba(${200+r()*55|0},${215+r()*40|0},255,${.25+r()*.65})`;x.beginPath();x.arc(r()*w,r()*h*y1,s*.62,0,7);x.fill()}};
// u=.5 mira hacia +x (la pared); u=.25/.75 son los costados
export const dN=domo((x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);[[0,'#050918'],[.25,'#0c1636'],[.42,'#1d3068'],[.50,'#35518f'],[.56,'#1b2c58'],[.72,'#0a1228'],[1,'#04060e']].forEach(([k,c])=>g.addColorStop(k,c));x.fillStyle=g;x.fillRect(0,0,w,h);estre(x,w,h,1500,3,.47);
 for(const u of[.70,.20]){const px=u*w,py=.335*h;puff(x,px,py,330,'#7fa6f0',.42);puff(x,px,py,130,'#cfe0ff',.5);x.fillStyle='#eef4ff';x.beginPath();x.arc(px,py,44,0,7);x.fill();x.fillStyle='rgba(150,175,225,.5)';for(const[a,b,c]of[[-14,-10,9],[12,6,12],[-4,18,7]]){x.beginPath();x.arc(px+a,py+b,c,0,7);x.fill()}}
 const r=rng(8);for(let i=0;i<150;i++){const px=r()*w,py=(.30+.2*r())*h;x.save();x.translate(px,py);x.scale(4.4,1);puff(x,0,0,14+r()*34,r()>.5?'#4a68ab':'#22386e',.24);x.restore()}
 for(let i=0;i<160;i++){const px=r()*w,py=(.585+.12*r())*h;x.save();x.translate(px,py);x.scale(3.4,1);puff(x,0,0,24+r()*50,r()>.6?'#5a7cc2':'#1c2f60',.22);x.restore()}});
export const dA=domo((x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);[[0,'#1b2358'],[.2,'#4a3a80'],[.34,'#8a5296'],[.42,'#d0707e'],[.475,'#f29560'],[.5,'#ffc77e'],[.52,'#e0968a'],[.6,'#a573a0'],[.78,'#5c4a86'],[1,'#33305f']].forEach(([k,c])=>g.addColorStop(k,c));x.fillStyle=g;x.fillRect(0,0,w,h);estre(x,w,h,240,5,.25);const r=rng(6);
 for(let i=0;i<170;i++){const px=r()*w,py=(.2+.26*r())*h;x.save();x.translate(px,py);x.scale(6,1);puff(x,0,0,9+r()*22,['#ffb98a','#ff9f86','#ffd6a0','#b06a96'][r()*4|0],.34);x.restore()}
 for(const u of[.73]){const px=u*w,py=.468*h;puff(x,px,py,520,'#ffb45a',.5);puff(x,px,py,240,'#ffcf7a',.6);puff(x,px,py,110,'#fff0c0',.9);x.fillStyle='#fff6d8';x.beginPath();x.arc(px,py,40,0,7);x.fill()}
 for(let i=0;i<420;i++){const px=r()*w,py=(.555+.16*r())*h;x.save();x.translate(px,py);x.scale(2.6,1);puff(x,0,0,22+r()*56,['#f7b486','#e2938c','#b8779a','#9a6fa3'][r()*4|0],.42);x.restore()}});dA.renderOrder=-9;
// montañas lejanas: caras planas y nieve, como la pared. Se hunden despacio mientras se sube
const eM=M.Env({amb:'#8fa6e0',shade:'#4d5c94',L:[-.5,.6,.62],fog:'#1c2f60',fn:30,ff:150}),picos=new T.Group();S.add(picos);const mP=mat(eM,'#ffffff',{vc:1,nr:1}),iP=inkMat(eM,.05,{c:'#0c1634'});
{const r=rng(77);const pico=(sd)=>{const q=rng(sd),N=17,K=12,p=[],t=[],P=[];for(let j=0;j<=K;j++){P.push([]);for(let i=0;i<N;i++){const k=j/K,R=(1-k)*(1+.24*(q()-.5)+.22*Math.sin(i*2.1+sd)*(1-k)),a=(i+.35*q())/N*TAU;P[j].push(j==K?[.04,1.02,.02]:[Math.cos(a)*R,Math.pow(k,1.12)+(q()-.5)*.045,Math.sin(a)*R])}}
  const a=V(),b=V(),n=V(),cara=(A,B,Cc)=>{a.set(B[0]-A[0],B[1]-A[1],B[2]-A[2]);b.set(Cc[0]-A[0],Cc[1]-A[1],Cc[2]-A[2]);n.crossVectors(a,b);if(n.length()<1e-6)return;p.push(...A,...B,...Cc);const h=(A[1]+B[1]+Cc[1])/3,sn=h>.55+.22*(q()-.5),v=.85+.3*q(),c=sn?[.80*v,.88*v,1.04*v]:[.25*v,.31*v,.50*v];for(let i=0;i<3;i++)t.push(...c,0)};
  for(let j=0;j<K;j++)for(let i=0;i<N;i++){const A=P[j][i],B=P[j][(i+1)%N],D=P[j+1][i],E=P[j+1][(i+1)%N];cara(A,E,B);cara(A,D,E)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('tinte',new T.Float32BufferAttribute(t,4));g.setAttribute('uv',new T.Float32BufferAttribute(new Float32Array(p.length/3*2),2));g.computeVertexNormals();return g};
 const G=[1,2,3,4].map(pico);for(let i=0;i<34;i++){const a=-Math.PI*(.06+1.02*((i+.6*r())/34)),R=i%3==0?46+r()*14:i%3==1?72+r()*20:104+r()*26,h=R*(.26+.20*r());const o=new T.Group(),g=G[i%4];o.add(new T.Mesh(g,mP));o.add(new T.Mesh(M.hull(g),iP));o.position.set(Math.sin(a)*R-2,-h*.62-R*.02,-Math.cos(a)*R);o.scale.set(h*(.75+.5*r()),h,h*(.75+.4*r()));o.rotation.y=r()*6;picos.add(o)}}
// nubes: carteles que siempre miran a la camara
const tN=[1,2,3].map(s=>cloudTex(s,'#4a62a0','#223462','#101a38')),tA=[4,5,6].map(s=>cloudTex(s,'#ffd2a0','#d9888f','#7d5590'));
export const nubeT=(dia,i)=>(dia?tA:tN)[i%3];
const nub=[];{const r=rng(31);for(let i=0;i<26;i++){const q=new T.Sprite(new T.SpriteMaterial({map:tN[i%3],transparent:true,depthWrite:false,opacity:.8}));const a=-Math.PI*(.50+.95*(i/26))+.2,R=i<6?6+r()*4:15+r()*30;q.userData={x:Math.sin(a)*R*.9-1.5,z:-Math.cos(a)*R,y:r()*30,w:(7+r()*9)*(R/16+.35),v:.12+.2*r(),i};q.renderOrder=-5;S.add(q);nub.push(q)}}
export function cielo(t,y,k=0,o=1){for(const d of[dN,dA])d.position.set(cam.position.x,cam.position.y+cl(18-y*.02,-10,18),cam.position.z);dN.visible=k<1;dN.material.opacity=1;dA.visible=k>0;dA.material.opacity=k;
 picos.visible=o>.01;picos.position.y=y-2-y*.09;{const F=eM,z=k;F.uAmb.value.set('#8fa6e0').lerp(C('#ffcfc0'),z);F.uShade.value.set('#4d5c94').lerp(C('#a0608e'),z);F.uFogC.value.set('#1c2f60').lerp(C('#e08f86'),z);if(o<1){F.uAmb.value.multiplyScalar(o);F.uFogC.value.multiplyScalar(o)}}
 nub.forEach(q=>{const u=q.userData;q.material.map=(k>.5?tA:tN)[u.i%3];q.visible=o>.01;q.material.opacity=.78*o*(k>0?Math.max(.25,Math.abs(k-.5)*2):1);const Y=y-15+((u.y-y*.55-t*.15)%30+30)%30;const b=Math.min(ss(0,5,Y-y+15),1-ss(10,15,Y-y));q.material.opacity*=b;q.position.set(u.x-((t*u.v)%3),Y,u.z);q.scale.set(u.w,u.w*.5,1)})}
/* ---------- nieve y viento ---------- */
export const copos=new Streaks(S,{n:520,box:[9,11,9],vel:[.7,-1.5,.35],len:0,w:.036,c:'#e4eeff',op:.85,sway:.35,disc:true,seed:12}),ventisca=new Streaks(S,{n:420,box:[9,9,9],vel:[5.5,-4.2,2.2],len:.42,w:.012,c:'#cfe0ff',op:.5,seed:6}),motas=new Streaks(S,{n:120,box:[6,7,6],vel:[.15,.45,0],len:0,w:.045,c:'#ffd99a',op:.9,sway:.25,disc:true,seed:3}),caer=new Streaks(S,{n:110,box:[8,10,6],vel:[0,22,0],len:2.4,w:.012,c:'#cfe0ff',op:.45,seed:9});
/* ---------- cuerda: tubo que se dibuja por puntos ---------- */
export class Soga{constructor(par,c,o={}){const n=this.n=o.n||44,m=this.m=7,N=n*m;this.r=o.r||.021;const g=this.g=new T.BufferGeometry();this.p=new Float32Array(N*3);this.nr=new Float32Array(N*3);const uv=new Float32Array(N*2);this.uv=uv;g.setAttribute('position',new T.BufferAttribute(this.p,3));g.setAttribute('normal',new T.BufferAttribute(this.nr,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));const ix=[];for(let i=0;i<n-1;i++)for(let j=0;j<m;j++){const a=i*m+j,b=i*m+(j+1)%m;ix.push(a,b,a+m,b,b+m,a+m)}g.setIndex(ix);
  const mt=o.mat||mat(env,c,{map:trenza,nr:1,...o});this.o=new T.Mesh(g,mt);this.o.frustumCulled=false;par.add(this.o);if(o.ink!==0){this.k=new T.Mesh(g,inkMat(o.env||env,o.ink??.0105));this.k.frustumCulled=false;this.o.add(this.k)}}
 // f(k) -> [x,y,z], k 0..1
 set(f){const{n,m,p,nr,r,uv}=this,P=[];for(let i=0;i<n;i++)P.push(V(...f(i/(n-1))));let A=V(0,0,1),l=0;for(let i=0;i<n;i++){const t=P[Math.min(n-1,i+1)].clone().sub(P[Math.max(0,i-1)]);if(t.lengthSq()<1e-9)t.set(0,1,0);t.normalize();A.addScaledVector(t,-A.dot(t));if(A.lengthSq()<1e-4)A.set(1,0,0).addScaledVector(t,-t.x);A.normalize();const B=t.clone().cross(A);if(i)l+=P[i].distanceTo(P[i-1]);for(let j=0;j<m;j++){const a=j/m*TAU,c=Math.cos(a),s=Math.sin(a),q=(i*m+j)*3;for(let e=0;e<3;e++){const v=A.getComponent(e)*c+B.getComponent(e)*s;nr[q+e]=v;p[q+e]=P[i].getComponent(e)+v*r}uv[(i*m+j)*2]=j/m;uv[(i*m+j)*2+1]=l*7}}
  for(const k of['position','normal','uv'])this.g.attributes[k].needsUpdate=true;this.o.visible=true;return this}
 ver(v){this.o.visible=v}}
const trenza=canvas(64,64,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.strokeStyle='rgba(20,20,40,.42)';x.lineWidth=9;for(const d of[-64,0,64]){x.beginPath();x.moveTo(0,d);x.lineTo(w,d+64);x.stroke()}});trenza.wrapS=trenza.wrapT=T.RepeatWrapping;
// cono de luz que siempre se ve de frente
export class Haz{constructor(par,c,o=.5){this.m=new T.Mesh(new T.PlaneGeometry(1,1).translate(0,-.5,0),flat(beamTex,{add:true,c,op:o}));this.m.renderOrder=3;this.m.frustumCulled=false;par.add(this.m);this.op=o}
 set(a,d,L,w,k=1){const m=this.m;m.visible=k>.01;if(!m.visible)return;const y=d.clone().normalize().negate(),z=cam.position.clone().sub(a).normalize(),x=y.clone().cross(z).normalize();z.crossVectors(x,y);m.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z));m.position.copy(a);m.scale.set(w,L,1);m.material.opacity=this.op*k}}
export const mancha=(c,o=.5)=>{const m=plane(S,1,1,flat(softDisc,{c,op:o,add:true}),[0,0,0],[0,-Math.PI/2,0]);m.renderOrder=2;return m};

// ---------- la cuerda de luz ----------
const hiloT=canvas(128,8,(x,w,h)=>{const g=x.createLinearGradient(0,0,w,0);for(let i=0;i<=24;i++){const k=i/24,d=Math.abs(k-.5)*2;g.addColorStop(k,`rgba(255,255,255,${Math.pow(1-d,3.2)})`)}x.fillStyle=g;x.fillRect(0,0,w,h)});
export class Luz{constructor(par=S,e=env,o={}){this.s=new Soga(par,'#ffe3a0',{n:48,r:.026,...o,mat:mat(e,'#ffe9b0',{map:trenza,glow:.86}),env:e,ink:o.ink??.008});this.s.k.material.uniforms.uInkC={value:C('#7a4a10')};const mk=(c,op)=>{const m=new T.Mesh(new T.PlaneGeometry(1,1),flat(hiloT,{add:true,c,op}));m.frustumCulled=false;m.renderOrder=3;par.add(m);return m};this.h=[mk('#ffb84a',.55),mk('#ffe9b8',.5)];this.p=glow(par,[0,0,0],1.2,'#ffc864',.7);this.ver(false)}
 ver(v){this.s.ver(v);this.h.forEach(m=>m.visible=v);this.p.visible=v}
 // a = arriba, b = punta de abajo, f opcional: curva
 set(a,b,k=1,o={}){this.ver(k>.01);if(k<=.01)return;this.s.set(o.f||(q=>{const p=b.clone().lerp(a,q);return[p.x,p.y,p.z]}));const d=a.clone().sub(b),L=d.length(),y=d.normalize(),c=b.clone().lerp(a,.5),q=cam.position.clone().sub(b).normalize(),x=y.clone().cross(q).normalize(),z=x.clone().cross(y).normalize();this.h.forEach((m,i)=>{m.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z));m.position.copy(c);m.scale.set((i?.26:1.15)*(o.w||1),L,1);m.material.opacity=(i?.5:.42)*k});this.p.position.copy(b);this.p.material.opacity=.65*k;this.p.scale.setScalar((o.w||1)*1.1)}}
export const dorada=new Luz();
