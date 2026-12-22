import * as M from '../motor.js';import {T,V,C,cl,lp,ss,io,ou,inn,back,K,BEAT,TAU,noise,cam,post,shot,mat,inkMat,mesh,box,glow,plane,flat,Streaks,Burst,rng,canvas} from '../motor.js';import {E} from '../tiempos.mjs';import {sobre} from '../textos.js';
import {Char,gait,pose,mixP,KP,cone,orient,LightHand,P0} from '../personajes.js';import {dome,cloudTex,boltTex} from '../mundo.js';
import {FontLoader} from 'three/addons/loaders/FontLoader.js';import {TextGeometry} from 'three/addons/geometries/TextGeometry.js';
export const R=.42,HH=.24,N=70,XT=N*R,YT=N*HH;
export const heroCol={skin:'#f6f0df',top:'#5f6b86',top2:'#4b5670',pant:'#262d40',shoe:'#6f7584',sole:'#c3c8d2'};
const S=new T.Scene();const env=M.Env({amb:'#8fa0d0',shade:'#5c6690',L:[-.3,.75,.6],rim:'#6f8fd8',rimD:[-.8,.5,-.5],fog:'#0a1020',fn:9,ff:34});
const STORM={amb:C('#a3b2de'),shade:C('#59628c'),rim:C('#6484d4'),fog:C('#0a1020'),fn:9,ff:34},DAWN={amb:C('#f6e2d6'),shade:C('#a07fae'),rim:C('#ffc271'),fog:C('#c98aa0'),fn:26,ff:120};
function mood(k){for(const[u,q]of[['uAmb','amb'],['uShade','shade'],['uRim','rim'],['uFogC','fog']])env[u].value.lerpColors(STORM[q],DAWN[q],k);env.uFogN.value=lp(9,26,k);env.uFogF.value=lp(34,120,k)}
const dS=dome(S,{seed:4,stops:[[0,'#04060d'],[.3,'#0b1326'],[.46,'#22325a'],[.53,'#1a2747'],[.65,'#0a1122'],[1,'#03050b']],clouds:[{n:170,y0:.1,y1:.6,r0:60,r1:190,sx:1.9,c:['#0a1122','#111b34','#060a16'],a:.55},{n:120,y0:.22,y1:.52,r0:30,r1:110,sx:2.4,c:['#3a4f82','#2b3c68'],a:.22}]});
const dD=dome(S,{seed:9,stops:[[0,'#141a45'],[.2,'#3a2f73'],[.34,'#7a4a8c'],[.42,'#c8687f'],[.475,'#ee8a56'],[.5,'#ffbf72'],[.515,'#dc8f86'],[.58,'#a573a0'],[.75,'#5c4a86'],[1,'#33305f']],sun:[.765,.462,'#ffb45a',30,'#fff0c0'],stars:260,clouds:[{n:90,y0:.24,y1:.45,r0:8,r1:26,sx:9,c:['#ffb98a','#ff9f86','#ffd6a0'],a:.5},{n:60,y0:.14,y1:.34,r0:10,r1:34,sx:8,c:['#6a4a92','#a45f8f'],a:.4},{n:210,y0:.52,y1:.6,r0:26,r1:70,sx:2.2,c:['#f7b486','#e2938c','#b8779a'],a:.45},{n:170,y0:.57,y1:.75,r0:40,r1:110,sx:2,c:['#9a6fa3','#7a5c98','#c78fae'],a:.5}]});dD.renderOrder=-9;
/* peldaños en reserva alrededor de la cámara */
const slabs=[],goldC=C('#ffc766'),coldC=C('#8fb0ee');const stTex=canvas(256,64,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);const r=rng(8);for(let i=0;i<60;i++){x.fillStyle=`rgba(40,50,80,${r()*.16})`;x.fillRect(r()*w,r()*h,8+r()*60,1+r()*5)}});
for(let i=0;i<74;i++){const g=new T.Group();S.add(g);const b=box(g,env,R+.03,.17,2.5,'#55607c',[0,-.085,0],{ink:.012,map:stTex});const nose=mesh(new T.BoxGeometry(.05,.035,2.52),mat(env,'#a9b8dc',{band:1}),null,g);nose.position.set(-R/2+.01,-.012,0);const rk=mesh(new T.IcosahedronGeometry(.34,0),mat(env,'#39425a',{band:.4}),inkMat(env,.012),g);slabs.push({g,b,nose,rk})}
const rk=rng(77),jit=Array.from({length:400},()=>[rk(),rk(),rk(),rk()]);
function stairs(c,litTo=-1,k=0,min=-1e9,mx=N){const n0=Math.round(c/R)-34;slabs.forEach((s,i)=>{const n=n0+i;s.g.visible=n<=mx&&n>=min;if(!s.g.visible)return;const j=jit[(n+4000)%400];s.g.position.set((n+.5)*R,n*HH,(j[0]-.5)*.12);s.g.rotation.set(0,(j[1]-.5)*.03,0);s.rk.visible=j[2]>.55;s.rk.position.set(0,-.62-.25*j[3],(j[0]-.5)*1.5);s.rk.scale.set(.6+j[1],.7+j[3]*1.4,1+j[0]*1.6);s.rk.rotation.set(j[0]*6,j[1]*6,j[2]*6);
 const l=cl(litTo-n+1);const u=s.nose.material.uniforms;u.uColor.value.copy(coldC).lerp(goldC,Math.max(l,k*.6));u.uGlow.value=.25+.75*Math.max(l,k*.4)})}
const platform=new T.Group();S.add(platform);box(platform,env,7.2,.4,3,'#6b5a80',[XT+3.6+R*.0,YT-.2,0],{ink:.014});{const e=mesh(new T.BoxGeometry(7.2,.05,.05),mat(env,'#ffd88a',{glow:1}),null,platform);e.position.set(XT+3.6,YT-.02,1.5)}
/* nubes, lluvia, rayos */
const stormCl=[1,2,3].map(s=>cloudTex(s,'#2f416f','#141d38','#0a0f1f')),dawnCl=[4,5,6].map(s=>cloudTex(s,'#ffd2a0','#d9888f','#7d5590'));
const cl1=[],cl2=[];{const r=rng(31);for(let i=0;i<16;i++){const m=flat(stormCl[i%3],{op:.8}),z=-9-r()*26;const p=plane(S,16+r()*16,8+r()*7,m,[0,0,z]);p.renderOrder=-5;cl1.push([p,r()*70,r()*24-14,z])}
 for(let i=0;i<34;i++){const z=i<26?-14-r()*80:5+r()*3.5,w=(i<26?26+r()*30:9+r()*7);const p=plane(S,w,w*.45,flat(dawnCl[i%3],{op:.95}),[0,0,z]);p.renderOrder=i<26?-5-(-z)*.001:4;cl2.push([p,(r()-.5)*(i<26?130:40),i<26?(-z-14)*.055-r()*2:-3.2-r()*1.5,z])}}
const rain=new Streaks(S,{n:900,box:[9,9,9],vel:[-3.2,-15,1],len:.55,w:.011,c:'#a9bfee',op:.5}),drift=new Streaks(S,{n:130,box:[7,8,7],vel:[.25,.5,0],len:0,w:.045,c:'#ffd99a',op:.9,sway:.25,disc:true,seed:12}),speed=new Streaks(S,{n:90,box:[8,9,6],vel:[0,20,0],len:2.2,w:.012,c:'#cfe0ff',op:.4,seed:6});
const bolts=[11,12,13,17].map(s=>{const p=plane(S,9,18,flat(boltTex(s),{add:true}),[0,0,-24]);p.renderOrder=-6;return p}),flashB=glow(S,[0,0,-30],50,'#8fb2ff',0);flashB.renderOrder=-7;
export const FL=[[.12,0,-5,9],[4*BEAT,1,-4.2,8],[7*BEAT,2,3.4,10],[9*BEAT+.02,3,3,9],[E.regreso+.2,1,-3.5,9],[E.regreso+2.62,0,4,9],[E.subida+1.77,2,4,9]];
function lightning(t,x,y){let f=0;bolts.forEach(b=>b.visible=false);for(const[t0,i,dx,dy]of FL){const d=t-t0;if(d<0||d>.55)continue;const e=Math.exp(-d*7)*(d<.05?1:(d>.09&&d<.13?.25:1));bolts[i].visible=true;bolts[i].material.opacity=e;bolts[i].position.set(x+dx,y+dy-4,-24);flashB.position.set(x+dx,y+dy,-30);f=Math.max(f,e)}flashB.material.opacity=f*.6;return f}
const haloTM=glow(S,[0,0,-6],11,'#3f66bd',0);haloTM.renderOrder=-4;
/* personajes */
export const hero=new Char(S,env,{hoodie:1,eyes:1,band:1,shadow:1,snk:1,col:heroCol});
const TM=new Char(S,env,{s:2.3,w:1.12,inkT:.02,inkC:'#02030a',col:{skin:'#0b0d18',top:'#0a0c16',top2:'#0a0c16',pant:'#070911',shoe:'#070911',sole:'#070911'}});TM.disC.value.set('#ffc868');
const phTex=canvas(256,400,(x,w,h)=>{x.fillStyle='#d9efff';x.beginPath();x.roundRect(6,6,w-12,h-12,42);x.fill();x.fillStyle='#8cc6ff';x.fillRect(40,70,w-80,120);x.fillStyle='#a9d5ff';for(let i=0;i<4;i++)x.fillRect(40,215+i*36,(w-80)*(i%2?.7:1),18)});
const face=new T.Mesh(new T.PlaneGeometry(.17,.27),new T.MeshBasicMaterial({map:phTex,transparent:true}));face.rotation.y=Math.PI/2;face.position.set(.212,.0,0);TM.H.add(face);const faceG=glow(TM.H,[.25,0,0],1.05,'#5fa4ff',.55);
const smoke=[];{const r=rng(5);for(let i=0;i<26;i++){const s=glow(S,[0,0,0],1,'#04050d',.5,false);s.renderOrder=1;smoke.push([s,r(),r(),r(),r()])}}
const chain=[];{const g=new T.TorusGeometry(.052,.015,8,18),m=mat(env,'#6d7892'),k=inkMat(env,.009);for(let i=0;i<30;i++){const c=mesh(g,m,k,S);chain.push(c)}}
function setChain(a,b,sag,n=30,off=0){chain.forEach((c,i)=>{c.visible=i<n;if(i>=n)return;const k=(i+.5)/n,p=a.clone().lerp(b,k);p.y-=sag*4*k*(1-k);p.z+=.02*Math.sin(i*2+off);const q=a.clone().lerp(b,k+.02);q.y-=sag*4*(k+.02)*(1-k-.02);c.position.copy(p);c.lookAt(q);c.rotateY(Math.PI/2);c.rotateX(i%2*Math.PI/2);c.scale.set(1.35,1,1)})}
const wrapC=[];for(let i=0;i<2;i++){const c=mesh(new T.TorusGeometry(.2,.02,8,30),mat(env,'#6d7892'),inkMat(env,.008),hero.p.ch);c.rotation.set(Math.PI/2,i?.28:-.25,0);c.position.y=.05+i*.07;c.scale.set(.9,1.05,1);wrapC.push(c)}
const hand=new LightHand(S,1.5),hand2=new LightHand(S,1);
const rays=[];for(let i=0;i<5;i++){const p=plane(S,3.4,15,flat(M.beamTex,{add:true,c:'#ffcf85',op:.3}),[0,0,-4]);p.renderOrder=2;rays.push(p)}
const mist=[];{const r=rng(3);for(let i=0;i<12;i++){const s=glow(S,[0,0,0],6,'#ffe9cf',0,false);s.renderOrder=6;mist.push([s,r(),r(),r()])}}
// papas en la cima
const mom=new Char(S,env,{s:.94,bun:1,hair:'#4a3230',skirt:'#7c4a5e',apron:'#ecdcc6',shadow:1,eyes:0,col:{skin:'#f6ead6',top:'#a65f6b',top2:'#8f4e5b',pant:'#5c4a4a',shoe:'#5a4038',sole:'#3d2d2a'}});
const dad=new Char(S,env,{s:1.05,w:1.1,helmet:'#f2b632',vest:1,boots:1,shadow:1,col:{skin:'#f6ead6',top:'#e2802f',top2:'#5a6478',pant:'#3d4660',shoe:'#6b4a33',sole:'#33261f'}});
/* 2027 */
const digits=[];const dg=new T.Group();S.add(dg);export const ready=new FontLoader().loadAsync('./recursos/helvetiker_bold.typeface.json').then(f=>{const W0=6.35;[...'2027'].forEach((d,i)=>{const g=new TextGeometry(d,{font:f,size:8.4,depth:2.4,curveSegments:12,bevelEnabled:true,bevelThickness:.1,bevelSize:.08,bevelSegments:2});g.computeBoundingBox();const bb=g.boundingBox;g.translate(-(bb.min.x+bb.max.x)/2,-bb.max.y,-1.25);const m=new T.Mesh(g,[mat(env,'#4a3a6b',{band:.6}),mat(env,'#c98a63',{band:.6})]);const xc=XT+3.3-(3-i)*W0,top=i==3?YT-.42:(xc/R)*HH-.75;m.position.set(xc,top,0);dg.add(m);const gl=glow(dg,[xc,top-4.2,-2.2],16,'#ffb347',0);digits.push({m,gl})})});
/* ---------- utilidades de tramo ---------- */
const ground=x=>Math.min(N,Math.floor(x/R+1e-4))*HH,line=x=>Math.min(N,x/R-.5)*HH;
export function place(ch,u,o){const x=u*o.D;const p=gait(u,{ground:y=>ground(y),line,...o});ch.at(x,line(x),o.z||0);return p}
function tmAt(x,p,o={}){TM.at(x,line(x)-.1,o.z??0);TM.set(p,{t:0});}
function smokeAt(t,k=1){const e=TM.g.scale.x/2.3;TM.g.updateMatrixWorld();smoke.forEach(([s,a,b,c,d],i)=>{const src=[TM.p.ch,TM.p.hip,TM.H,TM.p.uaL,TM.p.uaR,TM.p.thL,TM.p.thR][i%7].getWorldPosition(V());const f=(t*(.5+.4*a)+b)%1;s.position.set(src.x-(f*1.5+(a-.5)*.5)*e,src.y+((c-.2)*.8+f*.7)*e,src.z+((d-.5)*.7-.35)*e);const z=(.75+1.1*f)*(.8+a*.6)*e;s.scale.set(z,z,1);s.material.opacity=.62*Math.sin(Math.PI*f)*k;s.visible=k>.01})}
const loc=(ch,w)=>{ch.g.updateMatrixWorld();const v=ch.g.worldToLocal(w.clone());return[v.x,v.y,v.z]};
function base(t,x,y,k){mood(k);dS.position.copy(cam.position);dD.position.copy(cam.position);dS.material.opacity=1;dD.material.opacity=k;dD.visible=k>.01;
 cl1.forEach(([p,a,b,z],i)=>{p.visible=k<.99;p.position.set(x+((a-t*(.5+.03*-z)-x*.0)%70+70)%70-35,y+b+2,z);p.material.opacity=.8*(1-k)});
 cl2.forEach(([p,a,b,z],i)=>{p.visible=k>.01;p.position.set(XT-4+a+t*.25,YT-6.2+b+Math.sin(t*.4+i)*.12,z);p.material.opacity=.95*k});}
const LIMPIA=[];function hideAll(){LIMPIA.forEach(f=>f());rain.m.visible=false;haloTM.visible=false;haloTM.scale.setScalar(11);faceG.material.opacity=.55;bolts.forEach(b=>b.visible=false);flashB.material.opacity=0;face.visible=true;TM.g.rotation.set(0,0,0);TM.g.scale.setScalar(2.3);for(let i=0;i<3;i++)M.light(env,i,V(0,-99,0),'#000',1);for(const c of[mom,dad,TM])c.g.visible=false;hand.g.visible=hand2.g.visible=false;chain.forEach(c=>c.visible=false);smoke.forEach(s=>s[0].visible=false);rays.forEach(r=>r.visible=false);mist.forEach(m=>m[0].visible=false);dg.visible=false;platform.visible=false;speed.m.visible=drift.m.visible=false;burst.m.visible=burst2.m.visible=false;wrapC.forEach(c=>c.visible=false);[mom,dad,hero].forEach(c=>c.sh&&(c.sh.visible=false))}
const burst=new Burst(S,{n:900,c:'#ffb648',c2:'#fff3cf',size:.085,life:2.1,stag:.5,src:r=>{const a=r()*TAU;return[(r()-.5)*1.7+Math.cos(a)*.3,.3+r()*4.1,(r()-.5)*1.4]},vel:r=>[(r()-.35)*3.2,1.4+r()*3.4,(r()-.5)*2.6]}),burst2=new Burst(S,{n:240,c:'#ffd27a',c2:'#ffffff',size:.05,life:.9,stag:.05,src:()=>[0,0,0],vel:r=>{const a=r()*TAU,b=r()*TAU;return[Math.cos(a)*3*r(),Math.sin(a)*3*r(),Math.sin(b)*2*r()]}});
const CLOSE={blink:0};
/* ========== ESCENA 1: la subida (12 pulsos). Cerca -> se revela la sombra -> se rinde -> cae ========== */
const T1=9*BEAT,TK=2.05;           // T1: tiron de la cadena; TK: empieza a fallarle el cuerpo
const uu=t=>{const g=t<TK?t:TK+(q=>q-q*q/2)(cl((t-TK)/1.15))*1.15;return 9.14+g/(2*BEAT)};
const cae=pose({hip:[-.15,.52,0],lean:.52,bend:.42,hp:.16,hl:[.50,.55,.19],hrr:[.26,.66,-.17],fl:[.30,.31,.12],fr:[-.45,-.09,-.12],pl:0,pr:1.15,el:[-.3,-.6,.8],er:[-.5,-.3,-1],kr:[1,-.5,-.1]});
export function lucha(t){hideAll();const D=2*R,ts=Math.min(t,T1),u=uu(ts);hero.g.visible=TM.g.visible=true;TM.dis.value=0;hero.disableOrange();
 const tir=Math.exp(-((ts/BEAT/2%1))*7)*(1-ss(TK,TK+.5,t));   // la cadena lo frena cada dos pasos
 let p=place(hero,u,{D,duty:.62,lift:.2,hipH:.78,bob:.035,lean:.56-.16*tir,arm:.05,kick:.05,headP:.06-.12*tir});const hv=Math.sin(TAU*2*u)*.03;p={...p,hl:[.27,1.1+hv,.07],hrr:[.2,1.17+hv,-.05],el:[-.2,-1,.6],er:[-.2,-1,-.6],hy:-.35};
 const kn=ss(TK+.25,TK+1.05,t),tb=Math.sin(t*31)*.006*kn;p=mixP(p,{...cae,lean:cae.lean+tb+.02*Math.sin(t*2.6),hp:cae.hp+.5*tb,hy:-.3},kn);
 const x=hero.g.position.x,y=hero.g.position.y,tx=x-2.35+.42*ss(TK+.5,T1-.7,t),ut=tx/(D*2/2.3)/2.3*1.0+.12;let q=gait(ut,{D:D*2/2.3,duty:.62,lift:.16*(1-kn*.8),hipH:.74,bob:.03,lean:.42,ground:z=>ground(z*2.3)/2.3,line:z=>line(z*2.3)/2.3,headP:.08,kick:.05});const ec=ss(TK+.6,T1-.6,t),tz=lp(-.25,.42,ec);TM.at(tx,line(tx),tz);q={...q,hy:lp(-.62,-.4,ec),bend:lp(.42,.56,ec),lean:lp(q.lean,.62,ec),hp:lp(q.hp,.10,ec),hr:0};
 const fall=t>T1?t-T1:0;  // se le echa encima y le apoya la mano
 q.hl=loc(TM,V(x-1.0,y+1.75+.1*Math.sin(t*2),.35).lerp(V(x-.72,y+1.12,.46),ec));q.hrr=loc(TM,V(x-.35+.15*Math.sin(t*1.7),y+2.7+.12*Math.sin(t*2.3),-.55).lerp(V(x-.02,y+1.50+.02*Math.sin(t*2.6),-.30),ec));
 if(!fall){TM.set(q,{t});hero.set(p,{hood:1,band:1,t,wind:.95});
 }else{const k=ss(0,.35,fall),z=1.9*ou(fall/.8),drop=1.1*fall-.5*10.5*fall*fall;const fp=pose({hip:[0,.9,0],lean:-.35,bend:-.2,hp:-.35,hl:[.45,1.55+.1*Math.sin(t*17),.45],hrr:[.25,1.75+.1*Math.cos(t*15),-.4],fl:[.55,.35+.08*Math.sin(t*13),.12],fr:[.35,.2+.08*Math.cos(t*14),-.14],pl:-.4,pr:-.2,el:[.2,-1,.6],er:[.2,-1,-.6]});
  hero.at(x-1.25*fall,y+drop,z,0,1.45*io(fall/1.5));hero.set(mixP(p,fp,k),{hood:1,band:1,t,wind:1});
  TM.at(tx-.35*ss(0,.2,fall)-.8*fall,line(tx)+drop*1.0-1.0*ss(.1,1.4,fall),tz+z*.7,0,.85*io(fall/1.5));TM.set({...q,hl:loc(TM,hero.world(V(-.1,1.3,.3))),hrr:loc(TM,hero.world(V(-.05,1.75,-.35)))},{t})}
 hero.g.updateMatrixWorld();const a=hero.p.ch.localToWorld(V(-.13,.13,.0)),b=TM.world(TM.wL);wrapC.forEach(c=>c.visible=true);setChain(a,b,(.05+.14*(1-tir))*(1+.4*kn)+.05*Math.sin(t*5),Math.round(cl(a.distanceTo(b)/.1,8,30)),t);smokeAt(t);
 // camara: medio plano del chico -> se abre y aparece la sombra -> gira por delante y abajo -> cae con el
 const hx=hero.g.position.x,hy=hero.g.position.y,hz=hero.g.position.z,f0=T1-4.1,fk=ss(T1+.05,T1+.6,t),bc=hero.world(V(0,1.0,0));
 const ox=K(t,[[0,.06],[1.55,-.02],[2.75,-.62],[3.3,-.55],[T1,-.40]]),oy=K(t,[[0,1.24],[1.55,1.27],[2.75,2.0],[3.3,1.9],[T1,1.42]]);
 const yaw=K(t,[[0,-.72],[1.55,-.52],[2.75,-.04],[3.2,-.06],[T1,-.86],[T1+.9,-.5]]),pit=K(t,[[0,.02],[1.55,.0],[2.75,-.02],[3.2,0],[T1,.24],[T1+1,.1]]),h=K(t,[[0,2.62],[1.55,2.95],[2.75,6.5],[3.3,6.1],[T1-.1,4.35],[T1+.2,4.3],[7.03,3.6]]);
 shot(V(lp(hx+ox,bc.x-.05,fk),lp(hy+oy,bc.y+.25,fk),hz*lp(.8,1,fk)),h,K(t,[[0,30],[1.55,30],[2.75,19],[3.2,20],[T1,40]]),yaw,pit,K(t,[[0,.035],[1.55,.02],[2.75,0],[T1,-.03],[7.03,-.55,'in']]),.9+2.2*ss(T1,T1+.5,t)+.7*tir,t);
 base(t,x,y,0);dS.rotation.y=0;stairs(x);env.uP0.value.copy(TM.world(TM.headW.clone().add(V(.45,0,.1))));env.uPC0.value.set('#4f8fe8');env.uPR0.value=3.2;
 const tw=TM.world(TM.headW.clone());haloTM.visible=true;haloTM.position.set(tw.x-.2,tw.y+.2,-6);haloTM.material.opacity=.36*ss(1.5,2.8,t)*(1-ss(T1+.2,T1+.9,t));
 const f=lightning(t,x,y);env.uAmb.value.lerp(C('#e6eeff'),f*.75);face.visible=true;faceG.material.opacity=.5+.08*Math.sin(t*23)*Math.sin(t*7);
 rain.u.vel.value.set(-3.2,-15,1);rain.set(t,cam.position.clone().lerp(V(hx,hy+1.5,0),.5),.55);speed.u.vel.value.set(0,20,0);speed.set(t,V(hx,hy+1,hz+1),.5*ss(T1+.3,T1+.9,t));
 Object.assign(post,{bloom:.7,bt:.62,vig:1,flash:Math.max(f*.05,ss(6.86,7.03,t)*.95),shutter:.55,dof:K(t,[[0,1],[1.6,1],[2.6,.7]]),focus:cam.position.distanceTo(V(hx+lp(.05,-.5,ss(1.6,2.7,t)),hy+1.4,hz)),range:K(t,[[0,3.2],[1.6,3.2],[2.7,9]])});post.lift.set('#02040a');post.flashC.set('#dcebff');
 const fin=1-ss(T1+.35,T1+.65,t);
 return{scene:S,texts:[sobre(TM,'TOMORROW',{z:60,c:'#a6d0ff',gl:'rgba(70,140,255,.95)',alto:lp(.36,.28,ss(3.2,4.4,t)),a:Math.min(ss(2.1,2.4,t),fin)}),sobre(hero,'DEPRESSION',{z:lp(58,48,ss(1.6,2.7,t)),a:fin,jit:.8+2.5*kn*(t>T1?0:1)*.4}),{s:"I CAN'T DO THIS\nANYMORE.",at:hero.world(hero.headW.clone().add(V(.1,.3,0))),dy:-122,a:Math.min(ss(2.62,2.85,t),1-ss(T1+.08,T1+.26,t)),z:60}]}}
export const kit={LIMPIA,haloTM,S,env,hero,TM,mom,dad,hand,hand2,face,faceG,chain,setChain,smokeAt,smoke,wrapC,burst,burst2,rain,drift,speed,stairs,base,lightning,hideAll,loc,ground,line,rays,mist,dg,digits,platform,dD,dS,mood,cl2,dawnMat:dawnCl.map(m=>flat(m,{op:.96}))};
