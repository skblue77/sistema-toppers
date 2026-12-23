// 0:00 a 0:22  La salida, el carro que llega y lo pasa, la caida hasta el ultimo lugar
import {T,V,C,cl,lp,ss,io,ou,inn,back,K,noise,cam,post,light,glow,TAU,canvas,flat,H,W} from '../motor.js';
import {S,G,env,A,Z,R,Ca,Ro,Ll,Sa,CK,OCULTA,base,pon,est,toma,ps,rel,cierra,tagC,marcha,ondaA} from './equipo.js';import * as P from '../pista.js';import {aro} from '../cabina.js';import {visera} from '../agua.js';import {torre,lugar} from '../tele.js';import {dur} from '../textos.js';import {E,X,Q,BEAT,BAR,video,P as P0,PULSO} from '../tiempos.mjs';
const voz=(s,y,a,o={})=>({s,x:o.x??540,y,z:60,a,...o});
/* 1. parrilla: en sus ojos, cinco luces rojas */
const sal=t=>{const u=Math.max(0,t-E.salida);return[-8+.5*31*u*u-Math.max(0,u-1.9)*Math.max(0,u-1.9)*15.5*.0,-3+3*ss(.5,3,u)]};
export function grilla(t){base(t,0,{bt:.80,vig:.25});const n=X.luces.filter(x=>t>=x).length,off=t>=E.salida-.001;P.luz5(off?0:n);pon(A,sal,t,{roc:0});pel.forEach(([n,s0,o])=>pon(R[n],()=>[s0,o],t,{roc:0}));Ca.usa(true);const ul=n?t-X.luces[n-1]:9,gol=Math.exp(-ul*9);light(env,0,ps(24,0,6.6),'#ff3a20',75,off?0:(.10*n+.30*gol));
 const rev=.34+.05*noise(t*9,2)+.45*Math.exp(-Math.pow((t-1.05)/.13,2))+.55*ss(1.70,2.12,t);Ca.set({t,rpm:cl(rev),pant:{m:'1',v:0,p:1,d:'HOLD'},viento:.12,dir:noise(t*1.3,4)*.03});
 Ca.ojo({t,sh:.5+.8*ss(1.6,2.2,t)+gol*.8,fov:lp(90,80,ss(0,2.2,t)),y:lp(.045,.085,ss(0,1.6,t)),p:lp(-.015,.045,ss(0,1.2,t))});Ll.set(t,.55,V());
 return cierra({texts:[voz('THIS RACE',250,dur(t,.12,2.12,.16,.10),{z:76}),voz('IS YOUR LIFE.',345,dur(t,.34,2.14,.16,.10),{z:76,c:'#ffb469'})],over:(x,c)=>{visera(x,c,t,{v:.12,n:20,z:.8});aro(x,.7)}})}
/* 2. salida: la camara sale por el halo, se da vuelta y ve al peloton atras */
const pel=[['FEAR',-16,3,.90],['DOUBT',-24,-3,.86],['PRESSURE',-32,3,.84],['OTRO1',-40,-3,.80],['OTRO2',-48,3,.78],['OTRO3',-56,-3,.76]];
export function salida(t){base(t,0,{shutter:.7});const u=t-E.salida,e=pon(A,sal,t,{roc:u>.25?1:0,cerca:2.2}),out=ss(1.28,2.15,u),dentro=u<1.60;
 pel.forEach(([n,s0,o,k],i)=>{pon(R[n],tt=>{const q=Math.max(0,tt-E.salida-.05);return[s0+.5*31*k*q*q,o+(i%2?1.6:-1.7)*ss(.8,3,q)*(i<3?1:.4)]},t,u>1.2?{rn:40,rg:20}:{roc:0})});
 if(dentro){Ca.usa(true);A.g.updateMatrixWorld(true)}const pz=Math.max(0,(video(t)-P0(0))/PULSO),g=marcha(42/3.6*pz),cambio=pz>=1?Math.exp(-(pz%1)*7):0,kick=Math.exp(-u*5)+.35*cambio;   // una marcha por pulso de la cancion (igual que audio/carros.py)

 if(dentro){Ca.set({t,rpm:g.rpm,pant:{m:g.m,v:g.kmh,p:1,d:'GO GO GO'},viento:.2+.6*ss(0,1.2,u),dir:.10*Math.sin(u*7)*Math.exp(-u*1.2)})}
 if(u<1.28)Ca.ojo({t,sh:1.4+3.2*kick,fov:80+20*ss(0,.5,u),y:.085*(1-ss(0,.5,u)),p:.045-.03*ss(0,.4,u)+.06*kick,r:.02*Math.sin(u*9)*kick});
 else{const w=cl((u-1.28)/1.0),q=io(w),pt=K(w,[[0,[-.06,.905,0]],[.34,[1.9,1.42,.10],'in'],[.7,[6.2,1.30,-1.2],'lin'],[1,[8.6,.80,-2.0],'ou']]),dx=.10*(u-2.2);const p=rel(A,pt[0]+Math.max(0,u-2.28)*.5,pt[1],pt[2]+Math.max(0,u-2.28)*.35),an=lp(0,Math.PI-.19,io(cl((w-.12)/.80)));const L=9,h=A.e.h,m=V(p.x+Math.cos(h-an)*L,lp(p.y+.1,.95,q),p.z-Math.sin(h-an)*L*-1);
  const fin=rel(A,-2.5,1.75,.95),mm=w<1?V(p.x+Math.cos(an)*L,lp(p.y+.02,p.y+.05,q),p.z-Math.sin(an)*L).lerp(fin,ss(.72,1,w)):fin;toma(p,mm,lp(100,60,ss(0,1,w)),{t,sh:1.3,r:.05*Math.sin(Math.PI*w)})}
 Ll.set(t,.6,V(e.v,0,0));return cierra({over:(x,c)=>{if(dentro){visera(x,c,t,{v:.12+.8*ss(0,1,u),n:20,z:.8});aro(x,.7*(1-ss(1.2,1.45,u)))}torre(x,t,{pos:1,vuelta:'LAP',vuelta2:'1/57',ent:ss(2.45,2.9,u)})}})}
/* 3. primer lugar: perfil plano, el publico salta, y la camara gira */
const rec=(s0,v,o)=>t0=>t=>[s0+v*(t-t0),typeof o=='function'?o(t-t0):o];
export function lider(t){const u=t-E.lider;base(t,0);const f=rec(-70,66,x=>.15*Math.sin(x*2))(E.lider),e=pon(A,f,t,{mira:0});['FEAR','DOUBT','PRESSURE'].forEach((n,i)=>pon(R[n],rec(-70-17-i*9,65-i,(i%2?1.8:-1.8))(E.lider),t,{rn:40,rg:20}));
 const w=ss(.50,1.5,u),yaw=-.95*w,d=lp(11.2,8.0,w),h=lp(1.15,.85,w),cx=lp(.35,.3,w);const p=rel(A,cx-Math.sin(yaw)*d,h,Math.cos(yaw)*Math.min(d,9.9));if(w<.02)P.lado.der=false;toma(p,rel(A,cx+lp(-.35,-.75,w),lp(2.05,1.75,w),0),lp(68,60,w),{t,sh:.8});
 Ll.set(t,.5,V(e.v,0,0));const b=Math.exp(-((t-E.lider)%BEAT)*7);
 return cierra({texts:[tagC(A,'YOU',{z:78,a:dur(t,E.lider+.05,E.espejo+.05,.12,.05)})],over:x=>{torre(x,t,{pos:1,vuelta:'LAP',vuelta2:'12/57',pulso:b});lugar(x,t,{s:'P1',x:800,y:470,z:210,a:ss(.16,.34,u),c:'#ffd257',gl:'rgba(255,170,40,.7)'})}})}
/* 4. en el espejo crece una luz azul */
export function espejo(t){const u=t-E.espejo;base(t,0);const f=rec(150,78,x=>-1.2+.1*Math.sin(x*3))(E.espejo),e=pon(A,f,t,{roc:0});const z=tt=>{const q=tt-E.espejo;return[150-lp(95,9,io(cl(q/1.62)))+78*q,1.5]};pon(Z,z,t,{roc:.5,rn:30,rg:16});Ca.usa(true);const w=ss(.22,1.35,u),g=marcha(86);
 Ca.set({t,rpm:g.rpm,pant:{m:'8',v:314,p:1,d:'-4.218'},viento:.85,dir:.05*Math.sin(u*3),espejo:1,azul:.12+.55*ss(.2,1.5,u),ladoAzul:0});light(env,0,rel(A,-3,1.2,1.2),'#49a8ff',9,.9*ss(.3,1.5,u));
 Ca.ojo({t,sh:1.5*(1-.7*w),fov:lp(88,21,w),mira:[.842,.824,.405],km:ss(0,.92,w)});Ll.set(t,.6*(1-.6*w),V(e.v,0,0));
 return cierra({cab:1,over:(x,c)=>{visera(x,c,t,{v:.95,n:24,op:1-w,z:.8});aro(x,.7*(1-w));torre(x,t,{pos:1,vuelta:'LAP',vuelta2:'38/57',a:1-ss(.2,.6,u)})}})}
/* 5. TOO LATE se pone al lado, sin ruido, y lo mira */
const zT=tt=>{const q=tt-E.rival;return[300+80*q-lp(17,-.35,io(cl(q/1.22)))+.15*Math.sin(q*3),1.62]},zL=tt=>{const q=tt-E.rival;return[300+80*q+.75+.15*Math.sin(q*3),2.35]},aT=tt=>[300+80*(tt-E.rival),-1.55+.06*Math.sin(tt*3)];
export function rival(t){const u=t-E.rival,b2=u>=BAR;base(t,0,{shutter:.6});const gz=b2?ss(BAR+.10,BAR+.62,u):0,ga=b2?ss(BAR+.74,BAR+1.0,u):0;const e=pon(A,aT,t,{mira:-.0,cerca:3}),ez=pon(Z,b2?zL:zT,t,{mira:1.38*gz,roc:.7,rn:36,rg:18});light(env,0,Z.mundo(.3,.9,-.9),'#4fb0ff',7,1.0);
 ['FEAR','DOUBT'].forEach((n,i)=>pon(R[n],rec(262-i*12,79.5,i?1.4:-2)(E.rival),t,{rn:30,rg:12}));const tx=[],st=Math.floor(Math.max(0,u-BAR)/(.97/4)+1e-6);
 if(!b2){const k=ss(0,1.60,u);toma(rel(A,lp(9.0,12.0,k),lp(1.05,.66,k),lp(2.9,1.75,k)),rel(A,-1.2,lp(1.15,1.02,k),lp(.75,1.56,k)),lp(56,60,k),{t,sh:1.1,r:.02});tx.push(tagC(Z,'TOO LATE',{z:66,a:dur(t,E.rival+.18,E.rival+BAR,.15,.04)}),tagC(A,'YOU',{z:60,a:dur(t,E.rival+.02,E.rival+BAR,.1,.04)}))}
 else if(u<BAR+.97){const q=u-BAR,k=st*.055+q*.06;A.k.visible=false;Z.hora(((t*4)|0)%2?'0:00':'0:00');const p=rel(A,lp(1.05,.62,cl(k*2.4)),lp(1.22,1.10,cl(k*2.4)),lp(.55,1.25,cl(k*2.4))),m=Z.mundo(.06,lp(.80,.87,cl(k*2.4)),0);toma(p,m,lp(36,19,cl(k*2.4)),{t,sh:.6,r:-.035+(st%2?.012:0)})}
 else{const q=u-BAR-.97,k=q/.58;A.k.visible=false;CK.g.visible=true;CK.set({eyes:1,brow:1.1,blink:.5*Math.exp(-Math.pow((q-.10)/.045,2)),dy:-.62*ss(0,.22,q)});CK.g.rotation.set(0,-.62*ss(-.05,.25,q),0);light(env,1,A.mundo(.5,1.0,1.0),'#59b8ff',2.4,1.5);toma(A.mundo(lp(1.30,1.10,k),1.02,lp(.74,.62,k)),A.mundo(-.06,.855,.02),30,{t,sh:.9,r:.05})}
 Ll.set(t,.6,V(e.v,0,0));return cierra({texts:tx,over:(x)=>{torre(x,t,{pos:1,vuelta:'LAP',vuelta2:'38/57',a:1-ss(0,.3,u)})}})}
/* 6. cae: TOO LATE se va como si nada y detras pasan FEAR, DOUBT, PRESSURE... */
const estela=[1,-1].map(s=>{const g=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({color:C('#58c4ff'),transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));S.add(g);OCULTA.push(g);return g});
const cae=t=>K(t,[[Q(6)+.30,1],[Q(6)+.58,2],[Q(7)+.76,2],[Q(7)+.98,3],[Q(7)+1.02,3],[Q(7)+1.28,4],[Q(8)+.37,4],[Q(8)+.6,5],[Q(8)+1.5,11,'lin']]);
export function caida(t){const u=t-E.caida,b=Math.floor(u/BAR),q=u-b*BAR;base(t,0,{shutter:.7});const tx=[],pp=cae(t),mv=Math.abs(cae(t+.03)-cae(t-.03))>.01;let vC=V(80,0,0),cab=0,po=x=>{};const s0=[540,-40,60][b];
 if(b==0){const a=tt=>[s0+72*(tt-E.caida),-1.5+.35*Math.sin((tt-E.caida)*8)*Math.exp(-(tt-E.caida)*2.2)],z=tt=>{const x=tt-E.caida;return[s0+72*x-.75+(x>0?40*x*x+26*x:0),2.35-1.6*ss(.35,1.3,x)]};pon(A,a,t,{cerca:4.5,roc:.55});const ez=pon(Z,z,t,{roc:.8,rn:40,rg:20,luz:1.6});const k=ss(0,1.5,q);toma(rel(A,lp(-5.0,-7.4,k),lp(1.55,2.1,k),lp(1.2,.6,k)),rel(A,12,lp(.75,.9,k),lp(.9,.3,k)),lp(66,74,Math.exp(-q*3)*-1+1),{t,sh:1.0+3*Math.exp(-q*3.5),r:.03*Math.exp(-q*2)});
  ondaA.visible=q<.5;ondaA.position.copy(Z.mundo(-3.2,.8,0));ondaA.rotation.y=Math.PI/2;ondaA.scale.setScalar(.6+9*ou(q/.5));ondaA.material.opacity=.7*(1-ss(0,.5,q));
  estela.forEach((m,i)=>{const p1=Z.mundo(-3.2,1.13,(i?-1:1)*.84),L=Math.min(34,6+q*60);m.visible=true;m.position.set(p1.x-L/2,p1.y,p1.z);m.rotation.set(-Math.PI/2,0,0);m.scale.set(L,.10+.05*q,1);m.material.opacity=.75*(1-ss(.9,1.5,q))});post.flash=.35*Math.exp(-q*12);post.flashC.set('#bfe6ff');post.zoom=.10*Math.exp(-q*7);tx.push(tagC(Z,'TOO LATE',{z:62,a:dur(t,E.caida,E.caida+1.35,.05,.3)}))}
 else{ondaA.visible=false;estela.forEach(m=>m.visible=false)}
 if(b==1){const a=tt=>[s0+66*(tt-Q(7)),-.1+.25*Math.sin((tt-Q(7))*5)],F=tt=>{const x=tt-Q(7);return[s0-17+66*x+13*x+5*x*x,2.95-.2*x]},D=tt=>{const x=tt-Q(7);return[s0-22+66*x+13*x+7*x*x,-3.05+.2*x]};pon(A,a,t,{cerca:2.5,mira:.5*Math.sin(q*4)*ss(.2,.5,q)});pon(R.FEAR,F,t,{mira:-.8*dur(q,.35,.95,.2,.2)*-1*-1});pon(R.DOUBT,D,t,{mira:-.8*dur(q,.7,1.3,.2,.2)});pon(R.OTRO1,rec(s0-34,74,1.5)(Q(7)),t,{rn:30,rg:10});toma(rel(A,lp(9.2,7.6,q/BAR),.72,lp(-.7,.9,q/BAR)),rel(A,-3,1.12,lp(.1,-.1,q/BAR)),60,{t,sh:1.6});tx.push(tagC(R.FEAR,'FEAR',{z:64,a:dur(t,Q(7)+.02,Q(7)+1.35,.10,.12)}),tagC(R.DOUBT,'DOUBT',{z:64,a:dur(t,Q(7)+.08,Q(7)+1.5,.10,.1)}))}
 if(b>=2){const a=tt=>[s0+64*(tt-Q(8)),-.2+.5*Math.sin((tt-Q(8))*3.2)];const e=pon(A,a,t,{roc:0});Ca.usa(true);cab=1;const L=[['PRESSURE',9,20,3.4,.6],['OTRO1',1,17,-3.2,.8],['OTRO2',-9,24,3.0,.5],['OTRO3',-15,25,-3.0,.3],['DOUBT',30,10,-1.4,.3]];L.forEach(([n,d,v,o,c],i)=>pon(R[n],tt=>{const x=tt-Q(8);return[s0+64*x+d+v*x,lp(o,o*.25,ss(.2,1.5,x))]},t,{rn:60,rg:30,roc:1.25,rojo:1.1,cerca:1.2}));
  const g=marcha(64-6*q);Ca.set({t,rpm:.95,ledRojo:true,pant:{m:'6',v:Math.round(212-26*q),p:Math.round(pp),pc:'#ff6a5c',d:'+'+(3.2+7.4*q).toFixed(3),dc:'#ff6a5c',rojo:(t*6|0)%2==0},viento:.9,dir:.34*Math.sin(q*6.5)});light(env,0,rel(A,4,1.3,0),'#ff3528',7,.35+.25*Math.sin(t*20));Ca.ojo({t,sh:2.8,fov:88,y:.10*Math.sin(q*4.4),p:-.03});tx.push(tagC(R.PRESSURE,'PRESSURE',{z:60,a:dur(t,Q(8)+.02,Q(8)+1.25,.1,.15)}));po=(x,c)=>{visera(x,c,t,{v:1,n:46,z:1.1});aro(x,.8)}}
 Ll.set(t,.7,vC);return cierra({texts:tx,over:(x,c)=>{po(x,c);torre(x,t,{pos:pp,vuelta:'LAP',vuelta2:'49/57',rojo:pp>1.02,flecha:mv?-1:0,pulso:mv?.9:0})}})}
/* 7. trompo en camara lenta */
const TS=640;const wt=u=>K(u,[[0,0],[.32,.30,'lin'],[2.35,1.22,'lin'],[3.2,1.62,'ou']]);                         // tiempo del mundo contra tiempo de pantalla
const tr=w=>{const k=cl(w/1.62);return[TS+34*1.62*(w<0?w/1.62:k-.5*k*k),-.3+4.9*ss(.05,1,k),-Math.PI*3*Math.pow(k,.82)]};
export const FINAL=tr(1.62);
export function trompo(t){const u=t-E.trompo,w=wt(u),tt=E.trompo+w;base(t,0,{shutter:.5});P.publico(0);const vr=(wt(u+.01)-wt(u-.01))/.02;const f=x=>tr(Math.max(-.6,x-E.trompo));A.ver(true);const e=pon(A,f,tt,{roc:1.5,rn:170,rg:120,vida:1.35,cerca:3.4,rocd:1,vk:2.4,giro:0,dir:.55*ss(0,.3,w)});
 [['OTRO1',-13,-3.6,30],['OTRO2',-26,-4.6,28],['OTRO3',-44,-3.4,30],['FEAR',-62,-4.2,31]].forEach(([n,d,o,v],i)=>pon(R[n],x=>[TS+d+(34+v)*(x-E.trompo),o],tt,{rn:36,rg:20,rojo:.8}));
 const c=est(f,tt),yaw=lp(-.5,2.4,ss(0,3.2,u)),D=lp(9.4,7.4,ss(0,2.6,u));toma(V(c.p.x+Math.cos(yaw)*D,lp(.55,1.5,ss(0,3,u)),c.p.z+Math.min(7.0,Math.sin(yaw)*D)),V(c.p.x,1.35,c.p.z),54,{t:tt,sh:.8*Math.exp(-u*2),r:.10*Math.sin(u*1.3)});
 post.sat=lp(1,.72,ss(.4,2.8,u));Ll.u.tau.value=.016*lp(1,.55,ss(.2,.6,u));Ll.set(tt,.75,V(c.v*vr*.6,0,0));Sa.set(tt,V(c.p.x,0,c.p.z),.5*ss(1.2,2.6,u));const pp=K(u,[[0,11],[2.75,20,'lin']]);
 return cierra({over:x=>torre(x,t,{pos:pp,vuelta:'LAP',vuelta2:'55/57',rojo:1,flecha:u<2.75?-1:0,pulso:u<2.75?.5:0})})}
/* 8. solo, al reves y en ultimo lugar */
export const quieto=t=>[FINAL[0],FINAL[1],FINAL[2]];
const huella=(()=>{const g=new T.Group();S.add(g);const m=new T.MeshBasicMaterial({color:C('#0a0e1e'),transparent:true,opacity:.40,depthWrite:false});for(const z of[.8,-.8]){const p=[],ix=[];for(let i=0;i<=150;i++){const a=est(x=>tr(x),i/150*1.6),an=a.h+a.d,c=V(-1.8,0,z).applyAxisAngle(V(0,1,0),an).add(a.p),n=V(0,0,.16).applyAxisAngle(V(0,1,0),an);p.push(c.x-n.x,.006,c.z-n.z,c.x+n.x,.006,c.z+n.z);if(i)ix.push(i*2-2,i*2-1,i*2,i*2-1,i*2+1,i*2)}const b=new T.BufferGeometry();b.setAttribute('position',new T.Float32BufferAttribute(p,3));b.setIndex(ix);m.side=T.DoubleSide;const q=new T.Mesh(b,m);q.frustumCulled=false;q.renderOrder=1;g.add(q)}OCULTA.push(g);return g})();
export {huella};
export function ultimo(t){const u=t-E.ultimo;base(t,0,{shutter:.5});P.publico(0);huella.visible=true;pon(A,quieto,t,{roc:0,luz:(t*2|0)%2?1:.25,giro:0,agacha:-.35*ss(.3,1.4,u)});const c=A.e.p,k=io(cl(u/3.4)),an=lp(.9,1.75,k),D=lp(9.5,7.6,k),y=lp(15.5,5.2,k);toma(V(c.x-Math.cos(an)*D,y,c.z-Math.sin(an)*D*.92),V(c.x+lp(.6,0,k),lp(.6,1.1,k),c.z),54,{t,sh:.15});
 post.sat=.72;post.vig=.6;Ll.u.tau.value=.016;Ll.set(t,.75,V());Sa.set(t,V(c.x,0,c.z),.9);const pul=.5+.5*Math.sin(t*3);
 return cierra({texts:[voz('LAST PLACE',665,dur(t,E.ultimo+.55,E.cabina-.12,.3,.2),{z:84,c:'#ffffff'})],over:x=>{lugar(x,t,{s:'P20',x:540,y:445,z:270,a:dur(t,E.ultimo+.22,E.cabina-.12,.22,.2),c:'#ff5146',gl:'rgba(255,40,30,.75)'});torre(x,t,{pos:20,vuelta:'LAP',vuelta2:'56/57',rojo:1,a:1-ss(0,.4,u)})}})}
