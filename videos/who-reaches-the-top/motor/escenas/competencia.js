import * as M from '../motor.js';import {T,V,C,cl,lp,ss,io,ou,inn,back,K,TAU,noise,cam,post,shot,mat,inkMat,mesh,box,glow,plane,flat,rng,light} from '../motor.js';import {E,X,P,PULSO} from '../tiempos.mjs';
import * as W from '../pared.js';import {S,env} from '../pared.js';import * as L from '../elenco.js';import {Q,TODOS,ZL,XR,eti} from '../elenco.js';import {pose,mixP,KP,cone,orient} from '../personajes.js';import {limpia,sube,rep,polvo,chispa,pelusa,lejos} from './comun.js';import {hud} from '../hud.js';import {dur} from '../textos.js';
const q=t=>(t-P(0))/PULSO;   // pulsos desde la salida
const RIT={M:2.9,E:2.0,T:1.6,D:1,F:.72},PH={M:0,E:.35,T:.2,D:0,F:.5},HH={M:.29,E:.30,T:.30,D:.33,F:.29};
const YB={M:0,T:.08,E:-.05,F:.02,D:0};
/* ========== 0. Los cinco al pie de la pared ========== */
const parado=(k,t)=>{const b=Math.sin(t*2.2+k.charCodeAt(0))*.008;const o={M:{hip:[0,.93+.02*Math.abs(Math.sin(t*9)),0],lean:.04,hl:[.12,1.05,.27],hrr:[.12,1.05,-.27]},T:{hip:[0,.94,.03],lean:-.05,roll:.04,hl:[-.02,1.0,.20],hrr:[.05,.82,-.24]},E:{hip:[0,.945,0],lean:-.06,hl:[-.02,1.0,.36],hrr:[-.02,1.0,-.36],el:[-.2,-.2,1],er:[-.2,-.2,-1]},D:{hip:[0,.94,0],lean:.03,hl:[.05,.80,.25],hrr:[.05,.80,-.25]},F:{hip:[0,.93,0],lean:.03,hl:[.15,1.12,.05],hrr:[.15,1.12,-.05],el:[-.3,-1,.7],er:[-.3,-1,-.7]}}[k];const p=pose({...o,hp:-.42});p.hip=[p.hip[0],p.hip[1]+b,p.hip[2]];return p};
const agacha=pose({hip:[-.10,.74,0],lean:.42,bend:.18,hp:-.62,hl:[-.22,.86,.28],hrr:[-.22,.86,-.28],fl:[.02,.09,.1],fr:[-.10,.09,-.1]});
const cara=k=>({eyes:1,cat:1,brow:k=='E'||k=='D'?-.8:k=='F'?.9:.3,pena:k=='F'?.7:0,smile:k=='M'?1:k=='T'?.6:k=='E'?.7:0});
function arranque(t){const n=q(t);TODOS.forEach((k,i)=>{const c=Q[k],s=c.g.scale.x,lz=t>=X.lamp[i]?1+.5*Math.exp(-(t-X.lamp[i])*10):0;
  if(n<.62){const cr=ss(-.9,-.25,n+(k=='F'?-.05:0)),j=ss(0,.62,n),x0=XR-.22*s-.52;const u0=RIT[k]*.62+PH[k],r=L.trepa(u0,{wx:L.wxDe(c),H:HH[k]});const y1=YB[k]+(r.y-HH[k]*PH[k])*s;c.g.visible=true;const pr=parado(k,t);const p=mixP(mixP(pr,agacha,cr),r.p,ss(0,.75,j));c.at(lp(x0,XR-.22*s,j),lp(0,y1,j)+.42*Math.sin(Math.PI*j),ZL[k]);c.set(p,{...cara(k),t});L.vive(c,t,{viento:lp(.15,.5,j),lz});L.tensa(k,1.0+j,t,{abajo:lp(1.0,2,j)});c.sh.visible=true;c.sh.position.set(x0,.012,ZL[k]);c.sh.scale.set(.9*(1-j*.6),.7,1);c.sh.material.opacity=.45*(1-j)}
  else sube(k,RIT[k]*n+PH[k],YB[k]-HH[k]*PH[k]*s,t,{H:HH[k],lz:1});L.alumbra(c,Math.min(lz,1.25)*.9)});
 W.piso.visible=true}
const CAM0={h:7.25,f:36,p:-.24,y:3.0};
// de frente la pared queda en sombra: se le da mas luna
const alba0=k=>{env.uAmb.value.multiplyScalar(1.05*k);env.uShade.value.multiplyScalar(1.35*k);env.uL.value.set(-.80,.55,.22)};
export function base(t){limpia();W.luz(0);W.pared(8);arranque(t);const z=ss(-.6,1,t/E.salida),zi=1+.035*Math.exp(-Math.max(0,t-(X.lamp.filter(a=>t>=a).at(-1)??-9))*7);shot(V(-.55,CAM0.y+lp(-.95,0,z),lp(-1.1,0,z)),lp(4.9,CAM0.h,z)*zi,CAM0.f,Math.PI/2+lp(.50,.0,z),lp(-.06,CAM0.p,z),lp(-.05,0,z),.45,t);W.cielo(t,4);W.copos.set(t,V(-3,3.5,0),.85);
 const u=X.lamp.reduce((a,b)=>a+(t>=b?1:0),0),f=t>=X.cinco?.55*Math.exp(-(t-X.cinco)*6):0;light(env,0,V(-1.2,3.6,0),'#ffdca0',6,.09*u);light(env,1,V(-2,7.5,0),'#ff3a2c',7,.28+f*1.2);alba0(.80+.10*u);
 Object.assign(post,{bloom:.7,bt:.62,vig:1,shutter:.5});
 const tx=TODOS.map((k,i)=>eti(Q[k],{z:35,m:34,alto:(k=='E'?.50:k=='T'||k=='F'?.30:.40)*(k=='T'||k=='F'?1:1.25),incl:0,a:ss(X.lamp[i]-.02,X.lamp[i]+.07,t),pop:1+.35*Math.exp(-Math.max(0,t-X.lamp[i])*11)}));
 return{scene:S,over:hud(t),texts:tx}}
/* ========== 1. Arrancan: de espaldas (plano) a la vista de costado: aparece el vacio ========== */
export function salida(t){limpia();W.luz(0);W.pared(8);arranque(t);const n=q(t),k=io((n-.10)/3.4);{const w=1-ss(1.7,3.0,n);if(w>0)alba0(lp(1,1.45,w));}const yy=lp(CAM0.y,4.9,ss(.2,4,n));
 shot(V(lp(-.55,-.75,k),yy,lp(0,.1,k)),lp(CAM0.h,8.9,k),lp(CAM0.f,30,k),lp(Math.PI/2,.62,k),lp(CAM0.p,.20,k),lp(0,-.03,Math.sin(Math.PI*k)),.5,t);W.cielo(t,4+n*.6);W.copos.set(t,V(-2.5,yy,0),.85);
 light(env,0,V(-1.2,3.6+n*.5,0),'#ffdca0',6,.45*(1-.5*k));light(env,1,V(-2,7.5,0),'#ff3a2c',7,.4*(1-ss(0,1.2,n)));
 Object.assign(post,{bloom:.68,bt:.64,vig:1,shutter:.6,flash:.32*Math.exp(-Math.max(0,n)*6)});post.flashC.set('#cfe0ff');
 return{scene:S,over:hud(t),texts:TODOS.map((k_,i)=>eti(Q[k_],{z:35,m:34,alto:(k_=='E'?.50:k_=='T'||k_=='F'?.30:.40)*(k_=='T'||k_=='F'?1:1.25),incl:0,a:1-ss(3.2,3.9,n)}))}}
/* ========== 2. La tabla de posiciones: la camara baja del primero al ultimo ========== */
const Y2={M:29.1,E:27.0,T:24.95,D:22.95,F:21.0};
export function orden(t){limpia();W.luz(0);const n=q(t)-4;const y0={};
 for(const k of TODOS){const s=Q[k].g.scale.x;let u=RIT[k]*n+PH[k]+6,o={H:HH[k]};if(k=='F'){const b=ss(2.72,2.9,n),b2=ss(3.0,3.7,n);u=RIT[k]*Math.min(n,2.75)+PH[k]+6;const sl=-.42*ou((n-2.75)/.35)*(n>2.75?1:0);o={...o,pose:p=>n<2.75?p:mixP(p,{...p,hip:[p.hip[0]-.10,p.hip[1]-.05,0],lean:-.35,hp:-.1,fl:[.12+.1*Math.sin(t*15),.02,.14],fr:[-.12+.1*Math.cos(t*14),.12,-.16],pl:.3,pr:.2,kl:[1,.2,.2],kr:[1,.2,-.2]},b*(1-b2)),rz:.10*b*(1-b2)};y0[k]=Y2[k]+sl}else y0[k]=Y2[k];
  const c=sube(k,u,y0[k]-HH[k]*(PH[k]+6)*s,t,o);L.alumbra(Q[k],.85)}
 const kk=K(n,[[0,0],[.25,.02],[3.2,.97],[4,1]]),ty=lp(Y2.M+1.3,Y2.F+1.55,kk);W.pared(ty);
 shot(V(lp(-.72,-.55,kk),ty,lp(-1.0,.75,kk)),lp(4.9,4.5,kk),lp(26,30,kk),lp(.22,.80,kk),lp(-.10,.24,kk),.02,.5,t);W.cielo(t,ty*.6);W.copos.set(t,V(-1.2,ty,1),.85);
 light(env,0,V(-.7,ty+1.2,1.5),'#ffd9a0',4,.35);Object.assign(post,{bloom:.65,bt:.66,vig:1,shutter:.55,dof:.55,focus:lejos(V(-.4,ty,lp(-1.7,.85,kk))),range:4.5});
 return{scene:S,over:hud(t),texts:TODOS.map(k=>{const y=Q[k].g.position.y+1.8,d=Math.abs(y-ty-.4);return eti(Q[k],{z:50,alto:k=='E'?.45:.34,a:1-ss(1.35,1.9,d)})})}}
/* ========== 3. MOTIVATION: el primero... y el primero en irse ========== */
const colgado=pose({hip:[-.16,.88,0],lean:-.10,bend:.20,hp:.75,hy:.0,hl:[.22,1.62,.05],hrr:[.22,1.40,-.05],fl:[.36,.30,.13],fr:[.36,.52,-.13],pl:-1,pr:-1,kl:[.35,1,.42],kr:[.35,1,-.42],el:[-.3,-1,.6],er:[-.3,-1,-.6]});
export function motiv(t){limpia();W.luz(0);const n=q(t)-8,Y=52;W.pared(Y);
 // sube como loco, le pega el viento, mira abajo, y suelta
 const u=8+(n<1.6?RIT.M*n:RIT.M*1.6+.9*ou((n-1.6)/1.4)),fr=ss(1.5,2.6,n),ab=ss(2.6,3.5,n),su=n-7,s=1;const baja=su>0?.5*13*Math.pow(su*PULSO,2)+.5*su:0;
 const tb=Math.sin(t*37)*.010*fr*(1-ab*.5);const c=Q.M,r=L.trepa(u,{wx:L.wxDe(c),H:HH.M});const y=Y-HH.M*11.4+r.y-baja;const P1={...colgado,lean:colgado.lean+tb,hp:lp(-.25,.62,ab)-.25*ss(5.6,6.6,n),hy:1.05*ab+.15*Math.sin(t*1.7)*ab,hip:[-.16,.88-.02*Math.sin(t*2.4),0],bend:.2+.10*ab};
 let p=mixP(r.p,P1,fr);if(su>-.25){const k=ss(-.25,.1,su);p=mixP(p,{...p,hl:[.23,1.52+.05*Math.sin(t*40),.03],hrr:[.23,1.30+.05*Math.cos(t*40),-.03],fl:[.24,.42,.10],fr:[.24,.40,-.10],pl:-.3,pr:-.3,hp:-.15,lean:-.02,kl:[.6,.8,.5],kr:[.6,.8,-.5]},k)}
 L.carril(c,y);const ap=su>0?1-ss(.25,.75,su):1-.45*ab*(.5+.5*Math.sin(t*43)*Math.sin(t*17));c.set(p,{eyes:1,cat:1,brow:lp(.3,1.1,fr),pena:.9*fr,smile:1-fr,blink:n>5.7&&n<6.5?1:(t%2.1<.09?1:0),t});L.vive(c,t,{viento:lp(.5,1,ss(1.4,1.8,n)),lz:ap});L.tensa('M',Y+2.6,t);L.alumbra(c,.9*ap);
 // DISCIPLINE pasa de largo, siempre al mismo paso
 const d=sube('D',n+12,Y-4.6-.38*12*1.02+n*.32,t,{H:.38});L.alumbra(Q.D,.8);
 const e=ss(1.4,5.5,n);const ty=Y+.10+.55*ss(0,1.6,n)-.30*e-.9*ss(0,1,su);shot(V(lp(-.50,-.62,e),ty+lp(1.0,1.18,e),lp(-1.62,-1.32,e)),K(n,[[0,4.4],[1.6,4.0],[4.5,3.7],[7,3.5],[8,4.0]]),lp(30,36,e),lp(2.76,2.66,e),lp(.0,.34,e),lp(.02,-.05,e),.5+1.3*ss(1.4,1.8,n)*(1-ss(3,5,n)*.6),t);
 W.cielo(t,30);W.copos.set(t,V(-1,ty+.8,-1),.8);W.ventisca.u.vel.value.set(1.2,-3.5,6.5);W.ventisca.set(t,V(-1,ty+.8,-1.5),.85*ss(1.4,1.9,n)*(1-.5*ss(6.8,7.2,n)));
 light(env,0,V(-.6,y+2.3,-1.4),'#ffb070',2.6,.55*ap);Object.assign(post,{bloom:.65,bt:.66,vig:1,shutter:.55,dof:.5,focus:lejos(V(-.45,y+1.4,-1.7)),range:4.6});
 const s0=P(8);return{scene:S,over:hud(t),texts:[eti(Q.M,{z:54,a:1-ss(.35,.7,su),op:lp(.45,1,ap)}),eti(Q.D,{z:36,a:ss(4.1,4.6,n)*(1-ss(.2,.6,su))}),{s:'MAYBE TOMORROW.',x:540,y:1330,z:62,a:dur(t,P(11),P(15.35),.2,.2)}]}}
/* ========== 4. TALENT: sube con una mano... y se duerme ========== */
const acostado=pose({hip:[0,.42,0],lean:.20,bend:.22,hp:.38,hl:[.13,1.15,.11],hrr:[.13,1.15,-.11],el:[-.2,.4,1],er:[-.2,.4,-1],fl:[.36,-.05,.10],fr:[.30,.02,-.06],pl:.15,pr:.0,kl:[1,.6,.1],kr:[1,.9,-.05]});
const monton=[];{const r=rng(9);for(let i=0;i<9;i++){const m=mesh(new T.SphereGeometry(1,18,10),mat(env,'#dfe9ff',{nr:1}),inkMat(env,.011),S);monton.push([m,r(),r(),r()])}}
import {LIMPIA} from './comun.js';LIMPIA.push(()=>monton.forEach(m=>m[0].visible=false));
export const zz=(t,p,t0,a)=>[0,1,2].map(i=>{const f=((t-t0)*.42+i/3)%1;return{tag:1,s:'Z',at:p.clone().add(V(-.10-.34*f+.06*Math.sin(f*7),.18+.75*f,.1)),z:lp(26,58,f),rot:.2*Math.sin(f*6+i),c:'#dcc4ff',gl:'rgba(160,100,255,.9)',a:a*Math.sin(Math.PI*f),ls:0}});
export function dormido(Y,z,t){const c=Q.T;rep[0].at(-.02,Y,z+.02);c.g.visible=true;c.at(-.50,Y+.17,z,0,1.28);c.set({...acostado,bend:acostado.bend+Math.sin(t*2)*.012,hr:.12},{eyes:1,cat:1,brow:.5,smile:.9,blink:1,t});L.vive(c,t,{lz:0});monton.forEach(([m,a,b,d],i)=>{m.visible=true;const kx=i/8;m.position.set(lp(-.18,-1.72,kx),Y+.10+(i<7?.20*Math.sin(Math.PI*kx)+.05:0)+(kx>.8?.16:0),z+(a-.5)*.30+(i%2?.12:-.05));m.scale.set(.20+.10*b,.10+.09*d,.24+.12*a)});return c}
export function talent(t){limpia();W.luz(0);const n=q(t)-16,Y=80,c=Q.T,z=ZL.T;W.pared(Y);rep[0].at(-.02,Y,z+.02);
 // salta a la repisa con una mano, se acomoda, se tapa de nieve
 const j=cl(n/1.0),k1=ss(.95,1.7,n);const sal=KP(n,[[0,pose({hip:[-.05,.86,0],lean:-.05,hp:-.35,hl:[.24,1.78,.05],hrr:[-.12,1.25,-.30],er:[-.4,-.3,-1],fl:[.32,.42,.12],fr:[.22,.20,-.12],pl:-.8,pr:-.7,kl:[.4,1,.4],kr:[.4,1,-.4]})],[.55,pose({hip:[0,.80,0],lean:.25,bend:.25,hp:-.1,hl:[.15,.95,.25],hrr:[-.35,1.10,-.35],fl:[.22,.40,.13],fr:[-.10,.32,-.13],pl:.1,pr:.5})],[.95,pose({hip:[-.12,.62,0],lean:.35,bend:.3,hp:-.1,hl:[-.25,.55,.3],hrr:[-.25,.55,-.3],fl:[.18,.09,.12],fr:[.12,.09,-.12]})]]);
 const y=Y+K(n,[[0,-1.15],[.55,.32,'ou'],[.95,0,'in']]),x=K(n,[[0,XR-.22],[.55,-.62],[.95,-.80]]);const th=1.28*k1;
 const yy=lp(y,Y+.17,k1)+(k1>0?.0:0),xx=lp(x,-.50,k1);c.g.visible=true;c.at(xx,yy,z,0,th);const br=Math.sin(t*2)*.012;c.set(mixP(sal,{...acostado,bend:acostado.bend+br,hr:.12},k1),{eyes:1,cat:1,brow:.5,smile:.9,blink:n>2.1?1:0,t});const lz=1-ss(4.35,4.5,n)*1-(n>4.1&&n<4.35?.6*(Math.sin(t*70)>0?1:0):0);L.vive(c,t,{lz:Math.max(0,lz)});L.tensa('T',Y+2.3,t,{x:XR+.08,abajo:3});
 c.sh.visible=k1>.2;c.sh.position.set(-.95,Y+.055,z);c.sh.scale.set(2.0,.8,1);c.sh.material.opacity=.4*k1;
 const nv=ss(2.4,4.6,n);monton.forEach(([m,a,b,d],i)=>{m.visible=nv>.02;const kx=i/8;m.position.set(lp(-.18,-1.72,kx),Y+.10+(i<7?.20*Math.sin(Math.PI*kx)+.05:.0)*nv+(kx>.8?.16:0)*nv,z+(a-.5)*.30+(i%2?.12:-.05));m.scale.set(.20+.10*b,(.10+.09*d)*nv+.001,.24+.12*a)});
 const d=sube('D',n+20,Y-3.5-.38*20*1.02+n*.50,t,{H:.38,z:.42});L.tensa('D',d.y+1.9,t,{z:.42});L.alumbra(Q.D,.8);
 const e=io(n/5);shot(V(lp(-.72,-.98,e),Y+lp(.55,.80,e),z+.1),K(n,[[0,4.5],[1,4.2],[5,3.55]]),lp(30,26,e),lp(.30,.62,e),lp(.02,.20,e),0,.35,t);W.cielo(t,48);W.copos.set(t,V(-.8,Y+1,z+.8),lp(.8,1,nv));W.ventisca.set(t,V(-.8,Y+1,z+.8),.25*nv);
 light(env,0,V(-1.0,Y+1.4,z+.7),'#ffd9a0',2.8,.55*Math.max(0,lz));const osc=ss(4.35,4.6,n);env.uAmb.value.multiplyScalar(1-.35*osc);
 Object.assign(post,{bloom:.62,bt:.68,vig:1,shutter:.55,dof:.5,focus:lejos(V(-.8,Y+.4,z)),range:2.6});
 return{scene:S,over:hud(t),texts:[eti(c,{z:54,...(k1>.3?{at:V(-1.62,Y+1.06,z),rot:0}:{}),op:lp(1,.45,osc)}),eti(Q.D,{z:36,a:ss(1.0,1.6,n)}),{s:'I HAVE TIME.',x:440,y:1500,z:64,a:dur(t,P(17.2),P(20.45),.18,.18)},...(n>2.3?zz(t,V(-.86,Y+.62,z),P(18.3),ss(2.4,2.9,n)*.8):[])]}}
/* ========== 5. EGO corta la cuerda de FAITH ========== */
const nav=new T.Group();S.add(nav);{const mg=mesh(new T.CapsuleGeometry(.022,.11,4,12),mat(env,'#7a1a22'),inkMat(env,.007),nav);mg.rotation.z=Math.PI/2;mg.position.x=-.05;const sh=new T.Shape();sh.moveTo(0,-.022);sh.lineTo(.17,-.022);sh.quadraticCurveTo(.215,-.012,.225,.012);sh.lineTo(.15,.022);sh.lineTo(0,.022);const g=new T.ExtrudeGeometry(sh,{depth:.008,bevelEnabled:true,bevelThickness:.003,bevelSize:.003,bevelSegments:1});g.translate(.01,0,-.004);const hj=nav.hoja=mesh(g,mat(env,'#dfe8f6'),inkMat(env,.006),nav);const gd=mesh(new T.BoxGeometry(.02,.075,.03),mat(env,'#f0b63a'),inkMat(env,.006),nav);gd.position.x=.008}
const brilloN=glow(nav,[.14,0,.02],.5,'#ffffff',0);
const media=new W.Soga(S,C(L.COL.F).lerp(C('#ffffff'),.18),{n:40});const hebras=[];for(let i=0;i<9;i++)hebras.push(mesh(cone(.0045,.002,1,6),mat(env,'#fff3cf',{glow:.3}),null,S));
LIMPIA.push(()=>{nav.visible=false;media.ver(false);hebras.forEach(h=>h.visible=false)});
export const SOGA_MEDIA=media,HEBRAS=hebras;
export function ego(t){limpia();W.luz(0);const n=q(t)-21,Y=112,c=Q.E,s=c.g.scale.x;W.pared(Y);
 // EGO quieto, mira hacia abajo; saca la navaja; corta la cuerda que pasa a su lado
 const zf=ZL.F,cy=Y+1.42,cx=XR;const sac=ss(3.2,3.7,n),va=ss(3.7,4.3,n),cor=n>=6;L.carril(c,Y);const giro=.0;
 const corte=V(cx,cy,zf),sier=(n>4.3&&n<6)?Math.sin((n-4.3)*TAU*1.18)*.07:0;
 const manoN=V(-.62,Y+1.0,.62).lerp(V(-.70,Y+1.55,.66),sac).lerp(corte.clone().add(V(-.17+sier,-.02,-.02)),va);
 const m0=c.g.worldToLocal?(()=>{c.g.updateMatrixWorld();const v=c.g.worldToLocal(manoN.clone());return[v.x,v.y,v.z]})():0;
 const p=pose({hip:[-.10,.88,.02],lean:-.04+.05*va,roll:.10+.14*va,bend:.12,tw:-.25-.25*va,ptw:-.1,hp:lp(.62,.28,va),hy:lp(-.95,-.75,va),hr:.05,hrr:[.22,1.62,-.03],hl:m0,fl:[.36,.40,.15],fr:[.36,.66,-.12],pl:-1,pr:-1,kl:[.35,1,.5],kr:[.35,1,-.42],el:[-.6,-.5,.8],er:[-.55,-1,-.55]});
 c.set(p,{eyes:1,cat:1,brow:-1.1,smile:ss(.3,1,n)*(1-.3*va)+.2,blink:t%2.6<.08?1:0,t});L.vive(c,t,{viento:.55,lz:1-.95*va});L.alumbra(c,.55*(1-va),{up:-.35,L:2.0});L.tensa('E',Y+2,t);
 nav.visible=n>3.1;const w=c.world(c.wL);nav.position.copy(w).add(V(.05,.03,.02));nav.rotation.set(0,-.15,lp(1.2,.06,va));nav.scale.setScalar(1.15*ss(3.1,3.35,n)+.001);brilloN.material.opacity=1.0*Math.exp(-Math.pow((n-3.62)/.12,2))+.5*Math.exp(-Math.pow((n-5.9)/.1,2));brilloN.scale.setScalar(.7);
 // FAITH viene subiendo abajo; cuando siente el tiron, mira hacia arriba
 const uf=.72*Math.min(n,4.0)+10,mira=ss(4.0,4.6,n),yf=Y-2.45-.29*10*.9;const cq=cor?ou((n-6)/1):0;const f=sube('F',uf,yf-(cor?.28*cq*cq:0),t,{H:.29,soga:0,pose:p=>mixP(p,{...p,hp:-.95,hy:-.75,lean:-.16-.35*cq,hip:[p.hip[0]-.10*cq,p.hip[1]-.05*cq,0]},mira),cara:{brow:1.3,pena:1,blink:0}});L.alumbra(Q.F,.75,{up:.9});
 const yt=Y+14;if(!cor)L.cuerdas.F.set(k=>{const y=lp(Y-9,yt,k),d=va*.02*Math.exp(-Math.pow((y-cy)/.5,2))*Math.sin(t*50);return[XR+d,y,zf]});else{const r=(n-6)*PULSO;L.cuerdas.F.set(k=>{const y=lp(yt,cy+.05+.25*ou(r/.25),k),z=(1-cl((y-cy)/2.2));return[XR-.12*z*Math.sin(r*20+y*5)*Math.exp(-r*3)-.05*z,y,zf+.08*z*Math.cos(r*17+y*4)*Math.exp(-r*3)]});
  const top=cy-.05-.55*r-3.2*r*r,hy=Q.F.g.position.y+1.6;media.set(k=>{const y=lp(Y-9,Math.max(top,hy+.1),k),z=cl((y-hy)/1.2);return[XR-.42*z*z*ss(0,.5,r)+.05*z*Math.sin(y*6+r*18),y,zf+.16*z*Math.sin(y*4+r*12)*ss(0,.4,r)]})}
 // hebras que se van reventando
 const des=cl((n-4.4)/1.6);hebras.forEach((h,i)=>{const on=des>i/9||cor;h.visible=on&&n>4.4;if(!on)return;const a=i*2.4,o=cor?ss(0,.6,n-6)*.6:0;const p0=corte.clone().add(V(Math.cos(a)*.02,(i%2?.012:-.012)+(cor?(i%2?.10:-.3*o):0),Math.sin(a)*.02));orient(h,p0,p0.clone().add(V(Math.cos(a)*.09,(i%2?1:-1)*.05,Math.sin(a)*.09)));h.scale.set(1,.11,1)});
 pelusa.m.position.copy(corte);pelusa.set(n>=6?(t-X.corta):(n>4.4?((n-4.4)%.42)*PULSO:-1));
 const e=K(n,[[0,0],[2.9,.10],[4.6,1],[7,1.05]]),dn=io((n-6.22)/.72);const cF=Q.F.world(Q.F.headW.clone());const tg=V(lp(-.66,-.56,e),lp(Y+.62,cy+.10,e),lp(.55,.60,e)).lerp(cF.clone().add(V(.02,-.05,0)),dn);
 shot(tg,lp(Math.exp(lp(Math.log(6.2),Math.log(2.15),e)),2.5,dn),lp(34,36,e),lp(lp(.62,.30,e),.42,dn),lp(lp(.10,.40,e),.62,dn),lp(0,-.05,e),.35+1.6*Math.exp(-Math.max(0,n-6)*4)*(cor?1:0),t);W.cielo(t,64);W.copos.set(t,V(-.8,Y+.6,1.6),.8);W.ventisca.set(t,V(-.8,Y+.6,1.6),.25);
 light(env,0,V(-1.1,Y+2.1,.8),'#ff8a6a',2.8,.42*(1-.7*e));light(env,1,V(-.8,f.y+2,1.3),'#ffd9a0',2.2,.35);
 Object.assign(post,{bloom:.62,bt:.68,vig:1,shutter:.5,dof:lp(.45,1,e),focus:lejos(V(XR,cy,.5).lerp(cF,dn)),range:lp(4.5,1.9,e),flash:cor?.2*Math.exp(-(t-X.corta)*12):0,sat:cor?lp(1,.62,ss(0,.3,n-6)):1});post.flashC.set('#ffffff');
 return{scene:S,over:hud(t,{a:1-ss(3.5,4.1,n)*(1-ss(6.1,6.6,n))}),texts:[eti(c,{z:54,a:1-ss(3.9,4.4,n)}),eti(Q.F,{z:48,a:1-ss(3.9,4.3,n)}),{s:'NO ROOM FOR TWO.',x:540,y:1130,z:62,a:dur(t,P(21.15),P(25.05),.15,.18)}]}}
