// Sin musica: la caida, la repisa, la oracion, la cuerda de luz y el salto
import * as M from '../motor.js';import {T,V,C,cl,lp,ss,io,ou,inn,K,TAU,noise,cam,post,shot,mat,inkMat,mesh,glow,plane,flat,rng,light,beamTex} from '../motor.js';import {E,X,P,V as Vp,PULSO} from '../tiempos.mjs';
import * as W from '../pared.js';import {S,env,dorada} from '../pared.js';import * as L from '../elenco.js';import {Q,XR,ZL,eti} from '../elenco.js';import {pose,mixP,KP,orient} from '../personajes.js';import {limpia,sube,rep,polvo,chispa,pelusa,lejos,LIMPIA} from './comun.js';import {hud} from '../hud.js';import {dur} from '../textos.js';import {SOGA_MEDIA as media} from './competencia.js';
const S0=E.caida;export const YR=24;const loc=(c,w)=>{c.g.updateMatrixWorld();const v=c.g.worldToLocal(w.clone());return[v.x,v.y,v.z]};
/* ========== 6. La caida: DISCIPLINE estira la mano y no llega ========== */
const YD=104;
export function caida(t){limpia();const r=t-S0;W.luz(0,ss(.9,2.4,r)*.55);W.pared(YD-3);const c=Q.F,d=Q.D;
 // DISCIPLINE se da vuelta colgado de una mano y estira la otra; FAITH pasa en camara lenta; por un dedo no llega
 const gi=ss(.10,.62,r),alc=io((r-.34)/.52),punta=V(-1.04,YD+1.0,1.90),vuelve=ss(1.55,2.5,r);d.g.visible=true;d.at(lp(XR-.22,-.44,gi),YD+.03*Math.sin(t*3),ZL.D,-2.86*gi);d.sh.visible=false;
 const des=V(-.75,YD+1.25,1.80).lerp(punta,alc).add(V(.05*vuelve,-.10*vuelve,0));
 const pd=pose({hip:[-.02,.86,0],lean:lp(.0,.50,alc)-.10*vuelve,roll:.10*alc,bend:.12,tw:-.25*alc,hp:lp(-.1,.30,alc),hy:.28*alc,hl:loc(d,des),hrr:loc(d,V(XR,YD+1.74,ZL.D)),fl:[-.18+.04*Math.sin(t*4),.30,.14],fr:[-.05,.20,-.10],pl:.7,pr:.5,kl:[1,.2,.3],kr:[1,.2,-.2],el:[-.2,-.8,.6],er:[-.6,.1,-1]});
 d.set(pd,{eyes:1,cat:1,brow:lp(-.6,1.4,alc),pena:alc,t});L.vive(d,t,{viento:.6});L.tensa('D',YD+1.8,t);L.alumbra(d,.45,{up:-.5,L:2.0});
 // FAITH cae mirando hacia arriba, con la mano estirada
 const mD=d.world(d.wL);const yf=K(r,[[0,YD+3.2],[.60,YD-.22,'in'],[1.02,YD-.52,'lin'],[1.42,YD-.92,'lin']])-(r>1.42?1.0*(r-1.42)+.5*15*(r-1.42)**2:0),xf=K(r,[[0,-.55],[.60,-.93,'ou'],[1.42,-1.03,'lin'],[2.7,-1.55]]),zf=K(r,[[0,.90],[.60,2.02,'ou'],[1.42,2.06,'lin'],[2.7,2.2]]);
 const giF=ss(1.35,2.3,r);c.g.visible=true;c.at(xf,yf,zf,lp(.10,.4,giF),lp(.40,1.15,giF)+.05*Math.sin(r*3),.08);const fl_=k=>.06*Math.sin(t*9+k);
 const gap=K(r,[[0,.4],[.66,.16],[1.02,.045],[1.10,.06],[1.42,.35]]);const ml=mD.clone().add(V(-.05,-.075-gap,.02)),pega=ss(.30,.62,r)*(1-ss(1.42,1.8,r));
 const lib=pose({hip:[0,.9,0],lean:-.10,bend:.08,hp:-.15,hy:-.55,hl:[.44+fl_(4),1.55,.36],hrr:[.30+fl_(1),1.62,-.40],fl:[.34+fl_(2),.30,.16],fr:[.10+fl_(3),.14,-.16],pl:.3,pr:.5,kl:[1,.4,.2],kr:[1,.4,-.2],el:[.1,-.8,.7],er:[.1,-.8,-.7]});
 c.set(mixP(lib,{...lib,hl:loc(c,ml),tw:.25},pega),{eyes:1,cat:1,brow:1.5,pena:1,t});L.vive(c,t,{viento:1});c.fg.material.opacity=.95;c.fg.scale.setScalar(lp(.62,2.2,ss(1.5,2.5,r)));
 media.set(k=>{const q=k*2.2;return[xf-.42-.16*q+.10*Math.sin(q*3+t*8),yf+.75+q*(.75+.25*ss(0,.8,r)),zf-.25+.10*Math.cos(q*3.3+t*7)]});L.cuerdas.F.set(k=>[XR+.03*Math.sin(k*9+t*3)*(1-k),lp(YD+9,YD+30,k),ZL.F]);
 const e=io((r-.05)/.75),sg=ss(1.42,2.6,r);
 shot(V(lp(-.55,-.98,e)-.1*sg,YD+K(r,[[0,2.2],[.70,.92],[1.42,.80],[2.05,.35],[2.7,.25]]),lp(1.3,1.85,e)),K(r,[[0,5.4],[.76,3.15],[1.42,2.85],[2.1,4.5],[2.7,4.9]]),K(r,[[0,40],[1.42,37],[2.7,54]]),K(r,[[0,.70],[.8,.30],[1.42,.22],[2.1,.50],[2.7,.55]]),K(r,[[0,.55],[.8,.30],[1.42,.36],[2.05,1.20],[2.7,1.32]]),K(r,[[0,.08],[1.4,-.05],[2.7,.04]]),.5+.8*sg,t);
 W.cielo(t,58);W.copos.set(t*.4+.6*r,V(-1,YD,1.6),.8);W.caer.set(t,V(-1.4,YD+1,1.9),.42*(1-ss(.45,.7,r))+.35*ss(1.5,1.8,r));
 light(env,0,V(-1.3,YD+2.4,2.9),'#bcd0ff',3.4,.42);light(env,1,L.faroW(c).add(V(0,.2,.1)),'#ffd9a0',2.0,.5*(1-giF*.5));
 Object.assign(post,{bloom:.65,bt:.66,vig:1,shutter:.5,dof:.6,focus:lejos(V(-1.1,YD+.9,1.9)),range:lp(3,7,sg),sat:.85,fade:ss(2.35,2.68,r)});
 return{scene:S,over:hud(t,{a:1-ss(2.2,2.6,r)}),texts:[eti(d,{z:46,a:1-ss(1.9,2.3,r)}),eti(c,{z:lp(48,34,ss(1.5,2.2,r)),alto:.36,a:1-ss(1.9,2.35,r)})]}}
/* ========== 7. La repisa: a oscuras ========== */
const tirado=pose({hip:[0,.42,0],lean:.05,bend:-.08,hp:-.25,hy:-.75,hl:[.10,1.42,.36],hrr:[.12,.70,-.34],el:[-.2,.1,1],er:[-.2,.1,-1],fl:[-.02,-.40,.13],fr:[.16,-.22,-.16],pl:1.2,pr:1.0,kl:[1,.2,.3],kr:[1,.3,-.5]});
const apoya=pose({hip:[-.34,.44,0],lean:.95,bend:.22,hp:.25,hy:-.3,hl:[.42,.12,.20],hrr:[.36,.12,-.20],el:[-.6,.3,.6],er:[-.6,.3,-.6],fl:[-.70,.10,.12],fr:[-.70,.10,-.12],pl:1.35,pr:1.35,kl:[1,-.5,.05],kr:[1,-.5,-.05]});
export const hinca=pose({hip:[-.12,.40,0],lean:.10,bend:.22,hp:.42,hl:[.24,.80,.035],hrr:[.24,.80,-.035],el:[-.3,-1,.75],er:[-.3,-1,-.75],fl:[-.46,.10,.13],fr:[-.46,.10,-.13],pl:1.35,pr:1.35,kl:[1,-.45,.06],kr:[1,-.45,-.06]});
const nievo=(t)=>W.copos.set(t*.55,V(-1.2,YR+1.2,.8),.8);
const vaho=[];for(let i=0;i<6;i++)vaho.push(glow(S,[0,0,0],.4,'#cfe0ff',0,false));LIMPIA.push(()=>vaho.forEach(v=>v.visible=false));
function aliento(t,p,d,ini,cada=1.9){vaho.forEach((v,i)=>{const n=Math.floor((t-ini)/cada),f=(t-ini-n*cada)-i*.05;v.visible=t>ini&&f>0&&f<1.5;if(!v.visible)return;const k=f/1.5;v.position.set(p.x+d*(.16+.42*ou(k)+i*.02),p.y-.05+.24*k+i*.01,p.z+.05+.03*Math.sin(i*2));v.scale.setScalar(.12+.42*k);v.material.opacity=.13*Math.sin(Math.PI*Math.min(1,k*1.3+.02))*(1-k)})}
const PF=[-.78,YR+.02,.0];   // donde queda FAITH
function enRepisa(t,o={}){W.pared(YR+2);rep[1].at(.05,YR,0);const c=Q.F;c.g.visible=true;return c}
export function repisa(t){limpia();const r=t-E.repisa,vivo=t<X.muere;W.luz(0,.62);const c=enRepisa(t);
 const lev=ss(1.15,1.80,r),arr=ss(1.80,2.38,r),imp=Math.exp(-r*7);
 // boca abajo -> se apoya en las manos -> queda de rodillas
 const p=mixP(mixP({...tirado,hy:-.75+.0*r,hrr:[.12,.70+.03*Math.sin(r*3),-.34]},apoya,lev),{...hinca,hl:[.20,.42,.17],hrr:[.20,.42,-.17],hp:.62},arr);
 c.at(PF[0]+lp(.55,0,lev),PF[1]+lp(.17,0,lev)-.03*imp,PF[2],Math.PI,lp(-1.42,0,lev));c.set(p,{eyes:1,cat:0,brow:1.2,pena:1,blink:r<1.15?1:(r%1.3<.1?1:0),t});
 const parp=vivo?(.75+.25*Math.sin(t*31))*(Math.sin(t*23)*Math.sin(t*7.3)>.55?.15:1)*lp(1,.55,ss(.8,1.6,r)):Math.max(0,.35*Math.exp(-(t-X.muere)*18));L.vive(c,t,{viento:.2,lz:parp});L.alumbra(c,.7*parp,{L:1.7,w:1.0,up:.1});
 c.sh.visible=true;c.sh.position.set(PF[0]-.1,YR+.052,0);c.sh.scale.set(1.9,1.0,1);c.sh.material.opacity=.55;
 // el pedazo de cuerda rota cuelga de su mano y del borde
 media.set(k=>[lp(PF[0]-.45,-2.05,ss(0,.6,k))-.02*k,YR+.075+.10*Math.sin(k*8)*(1-k)*(k<.55?1:0)-3.2*Math.pow(Math.max(0,k-.55),1.15),.42+.16*Math.sin(k*7)]);
 polvo.m.position.set(PF[0],YR+.05,.1);polvo.set(r+.03);
 const e=io(r/2.40);shot(V(lp(-1.0,-.85,e),YR+lp(.15,.52,e),.05),lp(5.4,3.3,ou(r/2.6)),lp(34,28,e),lp(1.0,.62,e),lp(1.02,.24,e),lp(.10,0,e)+.03*imp*Math.sin(r*50),.3+3*imp,t);
 W.cielo(t,8,0,.55);nievo(t);light(env,0,V(PF[0]-.6,YR+.9,.5),'#ffcf90',1.9,.75*parp);light(env,1,V(-3,YR+4,3),'#6f90e0',7,.28);
 Object.assign(post,{bloom:.6,bt:.66,vig:1.1,shutter:.5,dof:.55,focus:lejos(V(PF[0],YR+.5,.1)),range:2.8,sat:.85,fade:1-ss(0,.10,r)});
 return{scene:S,texts:[eti(c,{z:46,a:ss(1.15,1.55,r),op:vivo?1:lp(1,.62,ss(0,.5,t-X.muere)),jit:1.2,...(lev<1?{}:{})})]}}
/* ========== 8. "I can't see the top." ========== */
const mira=(p,k)=>mixP(p,{...p,hp:-.52,lean:.02,bend:.10},k);
export function oracion(t){limpia();const r=t-E.oracion,D=E.luz-E.oracion;W.luz(0,.55);const c=enRepisa(t);const br=Math.sin(t*2.1)*.012;
 const jun=ss(0,.55,r),up=ss(1.15,2.0,r);let p=mixP({...hinca,hl:[.20,.42,.17],hrr:[.20,.42,-.17],hp:.62},{...hinca,bend:hinca.bend+br,hp:.50+br},jun);p=mira(p,up);p.hy=-.10-.12*up;
 c.at(PF[0],PF[1],PF[2],Math.PI);c.set(p,{eyes:1,cat:1,brow:1.35,pena:1,blink:r<1.1?ss(.1,.25,r):Math.max(0,1-ss(1.1,1.3,r),r>2.85&&r<2.96?1:0),t});L.vive(c,t,{viento:.25,lz:0});c.sh.visible=true;c.sh.position.set(PF[0]+.05,YR+.052,0);c.sh.scale.set(1.5,.95,1);c.sh.material.opacity=.55;
 media.set(k=>[lp(PF[0]-.45,-2.05,ss(0,.6,k))-.02*k,YR+.075+.10*Math.sin(k*8)*(1-k)*(k<.55?1:0)-3.2*Math.pow(Math.max(0,k-.55),1.15),.42+.16*Math.sin(k*7)]);
 const e=io(r/D);shot(V(lp(-.98,-1.0,e),YR+lp(.74,.90,e),.03),lp(2.55,1.95,ss(0,1,r/D)),30,lp(.55,.92,e),lp(.10,-.10,e),lp(.0,.02,e),.28,t);
 const h=c.world(c.headW.clone());aliento(t,h,-1,E.oracion+.35,1.55);W.cielo(t,8,0,.55);nievo(t);
 light(env,0,V(-2.2,YR+2.4,1.7),'#8fb0ff',3.6,.62);light(env,1,V(-3,YR+4,3),'#6f90e0',7,.25);
 Object.assign(post,{bloom:.55,bt:.72,vig:1.12,shutter:.5,dof:.9,focus:lejos(h.clone().add(V(-.1,0,.1))),range:1.6,sat:.85});
 return{scene:S,texts:[{s:'GOD...',x:540,y:326,z:76,a:dur(t,X.dios-.10,E.luz-.02,.3,.12)},{s:"I CAN'T SEE\nTHE TOP.",x:540,y:500,z:70,a:dur(t,X.nover-.15,E.luz-.02,.3,.12)}]}}
/* ========== 9. "I can." ========== */
export const XD=-2.95,ZD=.05;   // donde cuelga la cuerda de luz
const depie=pose({hip:[-.02,.94,0],lean:-.02,bend:.03,hp:-.45,hl:[.10,.86,.24],hrr:[.10,.86,-.24]}),medio=pose({hip:[-.05,.62,0],lean:.26,bend:.2,hp:-.45,hl:[.24,.52,.2],hrr:[.05,.70,-.26],fl:[.16,.09,.12],fr:[-.34,.12,-.13],pr:1.1,kl:[1,.6,.1],kr:[1,-.3,-.06]});
const rayo=new W.Haz(S,'#ffd48a',.5);LIMPIA.push(()=>rayo.m.visible=false);
function oro(t,yb,k){const a=V(XD,YR+26,ZD),b=V(XD+.04*Math.sin(t*1.3),yb,ZD+.04*Math.cos(t*1.1));dorada.set(a,b,k,{f:q=>{const y=lp(b.y,a.y,q),z=1-q;return[XD+.05*Math.sin(t*1.3+y*.6)*z,y,ZD+.05*Math.cos(t*1.1+y*.5)*z]}});rayo.set(V(XD,YR+13,ZD-.3),V(0,-1,0),16,7.5,k*.8);W.motas.set(t,V(XD+.4,YR+1.5,.4),.95*k)}
const dora=k=>{env.uAmb.value.lerp(C('#e8d2b8'),.45*k);env.uShade.value.lerp(C('#6e6078'),.5*k);env.uRim.value.lerp(C('#ffc56a'),k)};
export function luz(t){limpia();const r=t-E.luz,D=E.salto-E.luz;const k=ss(.12,1.0,r);W.luz(0,.55*(1-.5*k));dora(k);const c=enRepisa(t);
 const s1=ss(1.05,1.6,r),s2=ss(1.55,2.3,r);let p=mira({...hinca},1);p=mixP(mixP(p,medio,s1),depie,s2);p.hy=-.12;c.at(PF[0],PF[1],PF[2],Math.PI);c.set(p,{eyes:1,cat:1,brow:1.2,pena:1-.7*k,smile:0,blink:0,t});L.vive(c,t,{viento:.25,lz:0});c.sh.visible=true;c.sh.position.set(PF[0]+.05,YR+.052,0);c.sh.scale.set(1.4,.9,1);c.sh.material.opacity=.5;
 const yb=YR+K(r,[[0,11],[1.35,.95,'ou'],[1.8,.72],[2.4,.80]]);oro(t,yb,ss(.05,.5,r));
 const e=io(r/D);shot(V(lp(-1.75,-1.70,e),YR+lp(2.35,1.95,e),0),lp(7.6,6.3,e),lp(26,24,e),lp(.10,.26,e),lp(-.02,-.05,e),0,.3,t);W.cielo(t,8,0,lp(.55,.8,k));nievo(t);
 light(env,0,V(XD+.5,YR+2.2,.5),'#ffc266',4.4,.95*k);light(env,1,V(XD,YR+5,.5),'#ffc266',6,.5*k);light(env,2,V(-3,YR+4,3),'#6f90e0',7,.2);
 Object.assign(post,{bloom:lp(.6,.8,k),bt:.66,vig:lp(1.1,.9,k),shutter:.5,dof:.35,focus:lejos(V(-1.2,YR+1,0)),range:6});post.flashC.set('#ffe6b0');
 return{scene:S,texts:[{luz:1,s:'I CAN.',x:540,y:640,z:150,a:dur(t,X.yosi-.28,E.salto-.02,.45,.15)},eti(c,{z:44,a:ss(.3,.8,r)})]}}
/* ========== 10. El salto ========== */
export const salta=pose({hip:[0,.90,0],lean:.42,bend:.05,hp:-.55,hl:[.40,1.70,.10],hrr:[.34,1.58,-.14],el:[-.2,-.8,.6],er:[-.2,-.8,-.6],fl:[.24,.52,.12],fr:[-.52,.36,-.12],pl:.2,pr:1.1,kl:[1,.4,.1],kr:[1,-.1,-.1]});
const guijas=[];{const q=rng(4);for(let i=0;i<7;i++)guijas.push([mesh(new T.IcosahedronGeometry(.03+.03*q(),0),mat(env,'#6a78a4'),inkMat(env,.006),S),q(),q(),q()])}LIMPIA.push(()=>guijas.forEach(g=>g[0].visible=false));
export const vueloFin=[XD+.36,YR-.62];   // donde lo agarra
export function salto(t){limpia();const r=t-E.salto,D=E.agarra-E.salto,tb=X.brinca-E.salto;W.luz(0,.30);dora(1);W.pared(YR+2,true,1e9,true);rep[1].at(.05,YR,0);const c=Q.F;c.g.visible=true;
 const xb=-1.52;const pa=io((r-.10)/.75);const ag=ss(tb-.52,tb-.12,r),v=cl((r-tb)/(D-tb));let x=lp(PF[0],xb,pa),y=PF[1];
 // dos pasos hasta el borde
 const an=Math.sin(Math.PI*pa),ps=pose({...depie,hp:-.30,fl:[.18*Math.sin(pa*TAU),.09+.09*Math.max(0,Math.cos(pa*TAU))*an,.1],fr:[-.18*Math.sin(pa*TAU),.09+.09*Math.max(0,-Math.cos(pa*TAU))*an,-.1]});
 const mir=ss(.9,1.15,r)*(1-ss(tb-.55,tb-.40,r));let p=mixP(ps,{...ps,hp:.62,bend:.16},mir);
 p=mixP(p,pose({hip:[-.12,.66,0],lean:.62,bend:.12,hp:-.62,hl:[-.42,.92,.26],hrr:[-.42,.92,-.26],el:[-1,.1,.4],er:[-1,.1,-.4],fl:[.06,.09,.11],fr:[-.16,.11,-.11],pr:.3}),ag);
 if(v>0){p=mixP(p,salta,ss(0,.30,v));p.fl=[p.fl[0]+.06*Math.sin(v*5),p.fl[1],p.fl[2]];x=lp(xb,XD+.36,1-Math.pow(1-v,1.25));y=PF[1]+1.18*v*(1-v)*1.9-.64*v*v}
 c.at(x,y,lp(0,ZD,v),Math.PI,0);if(v>0){const w=V(XD+.02,YR+.95,ZD);const h=ss(.5,1,v);const a=loc(c,w);p.hl=p.hl.map((q,i)=>lp(q,a[i]-(i==0?.10*(1-h):0),h))}
 c.set(p,{eyes:1,cat:1,brow:v>0?.2:1.1,pena:v>0?.2:.8,blink:r>tb-.75&&r<tb-.12?1:0,t});L.vive(c,t,{viento:.3+.5*v,lz:0});c.sh.visible=v<.4;c.sh.position.set(x+.02,YR+.052,0);c.sh.scale.set(.9,.75,1);c.sh.material.opacity=.45*(1-v*2.5);
 guijas.forEach(([m,a,b,d],i)=>{const q=r-(X.paso-E.salto+.68)-a*.12;m.visible=q>0;m.position.set(xb-.30-.35*b*q-.05*a,YR-.02-3.2*q*q,(d-.5)*.5);m.rotation.set(q*6,q*4,0)});
 oro(t,YR+.80-.55*ss(tb-.2,tb+.3,r)*.2,1);
 const e=io((r-.2)/(D-.35));shot(V(lp(-1.35,-2.15,e),YR+lp(1.05,.95,e),.0),lp(3.7,4.1,e)*lp(1,.93,v),lp(40,44,e),lp(-1.18,-.62,e),lp(.30,.12,e),lp(.03,-.05,e),.35+.3*v,t);
 W.cielo(t,8,0,.9);W.copos.set(t*.55-.45*Math.max(0,r-tb),V(-2,YR+1,.6),.8);light(env,0,V(XD+.4,YR+1.8,.4),'#ffc266',4.6,1);light(env,1,V(XD,YR+5,.5),'#ffc266',6,.5);light(env,2,V(0,YR+3,2.5),'#7f9ff0',6,.35);
 Object.assign(post,{bloom:.75,bt:.68,vig:.95,shutter:.55,dof:.45,focus:lejos(V(x,YR+1,0)),range:4});
 return{scene:S,texts:[{luz:1,s:"I'VE GOT YOU.",x:540,y:480,z:92,a:dur(t,X.tengo-.2,X.brinca+.46,.3,.3)}]}}
