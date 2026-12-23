// Vuelve el ritmo: el agarre, la subida por la cuerda de luz, la caida de EGO y la mano a DISCIPLINE
import * as M from '../motor.js';import {T,V,C,cl,lp,ss,io,ou,inn,back,K,TAU,noise,cam,post,shot,mat,inkMat,mesh,glow,plane,flat,rng,light} from '../motor.js';import {E,X,V as Vp,V0,PULSO} from '../tiempos.mjs';
import * as W from '../pared.js';import {S,env,dorada} from '../pared.js';import * as L from '../elenco.js';import {Q,XR,ZL,eti} from '../elenco.js';import {pose,mixP,KP,orient} from '../personajes.js';import {limpia,sube as trepar,rep,polvo,chispa,pelusa,lejos,LIMPIA} from './comun.js';import {hud} from '../hud.js';import {dur} from '../textos.js';import {YR,XD,ZD,salta} from './noche.js';import {dormido,zz} from './competencia.js';
const q=t=>(t-V0)/PULSO,loc=(c,w)=>{c.g.updateMatrixWorld();const v=c.g.worldToLocal(w.clone());return[v.x,v.y,v.z]};
const dora=k=>{env.uAmb.value.lerp(C('#f0d8b4'),.42*k);env.uShade.value.lerp(C('#75657e'),.45*k);env.uRim.value.lerp(C('#ffc56a'),k)};
// trepar por la cuerda de luz: las manos como siempre, los pies aprietan la cuerda
export function trepaLuz(u,o={}){const r=L.trepa(u,{H:.36,R:1.80,lean:-.02,hp:-.42,...o}),n=Math.floor(u),f=u-n,j=Math.sin(Math.PI*cl(f*1.15)),k=((n%2)+2)%2;const p=r.p;p.fl=[.20,.42+.16*j,.07];p.fr=[.13,.36+.16*j,-.07];p.pl=-.4;p.pr=.2;p.kl=[1,.5,.55];p.kr=[1,.5,-.55];p.hip=[p.hip[0]+.02,p.hip[1]-.03*j,p.hip[2]];return r}
function luzRecta(t,x,z,y0,y1,k=1,am=.03){dorada.set(V(x,y1,z),V(x,y0,z),k,{f:v=>{const y=lp(y0,y1,v);return[x+am*Math.sin(t*3+y*1.1)*(1-v),y,z+am*Math.cos(t*2.6+y)*(1-v)]}})}
const caraF={eyes:1,cat:1,brow:-.35,pena:0,smile:0};
/* ========== 11. El agarre: vuelve el ritmo ========== */
export function agarra(t){limpia();const r=t-E.agarra,n=q(t),D=E.sube-E.agarra;W.luz(0,.12*(1-ss(0,.3,r)));dora(1);W.pared(YR+3);rep[1].at(.05,YR,0);const c=Q.F;c.g.visible=true;
 const dx=-.95*Math.sin(1.95*r+.02)*Math.exp(-.42*r)-.05,sg=ss(1.9,2.6,n),yg=YR+.95-.26*Math.sin(Math.min(1,r/.28)*Math.PI)*Math.exp(-r*2);const u=Math.max(0,n-2)*2+2,tr=trepaLuz(u),s=.9;const sub=(tr.y-.36*2)*s;
 const giro=lp(Math.PI,TAU,io((r-.25)/1.25)),yh=yg+sub,xh=XD+dx;const p1=pose({hip:[-.02-.10*Math.cos(2*r),.86,0],lean:-.12-.18*Math.cos(1.95*r)*Math.exp(-.4*r),bend:.06,hp:-.45,hl:[.22,1.80,.035],hrr:[.22,1.62,-.035],fl:[-.24-.30*Math.cos(1.95*r+.4)*Math.exp(-.5*r),.24,.13],fr:[-.10-.34*Math.cos(1.95*r+.1)*Math.exp(-.5*r),.12,-.13],pl:.8,pr:.9,kl:[1,.2,.2],kr:[1,.2,-.2],el:[-.4,-1,.5],er:[-.4,-1,-.5]});
 const y=yh-1.80*s,cg=Math.cos(giro),sn=Math.sin(giro);c.at(xh-.22*s*cg,y,ZD+.22*s*sn,giro,0);c.set(mixP(mixP(salta,p1,ss(0,.12,r)),tr.p,sg),{...caraF,brow:lp(.3,-.35,ss(0,1,r)),t});L.vive(c,t,{viento:.9,lz:0});
 dorada.set(V(XD,YR+27,ZD),V(xh,yh-1.5,ZD),1,{f:v=>{const yy=lp(yh-1.7,YR+27,v),z=yy>yh?1-(yy-yh)/(YR+27-yh):1;return[XD+dx*z+(yy<yh?.16*Math.sin(t*7)*(yh-yy)*Math.exp(-r):0),yy,ZD]}});
 chispa.m.position.set(xh,yh,ZD);chispa.set(r);
 const e=io((n-1.55)/2.2);shot(V(lp(-2.62,-2.80,ss(0,1.5,r))+dx*.62,lp(YR+.55,y+1.55,e),0),K(n,[[0,3.9],[.35,3.4,'ou'],[1.6,4.2],[4,3.0]]),lp(42,56,e),K(n,[[0,-.50],[1.6,-.16],[4,.34]]),K(n,[[0,.06],[1.5,-.10],[4,-1.02]]),K(n,[[0,-.05],[1.2,.05],[4,.0]]),.6+1.6*Math.exp(-r*6),t);
 W.cielo(t,8,0,1);W.copos.set(t*1.4,V(-2,YR+1,.6),.7);W.motas.set(t*2,V(XD+.4,y+1.5,.4),.9);W.caer.set(t,V(XD,y+2,0),.35*sg);
 light(env,0,V(XD+.5,y+2.2,.8),'#ffc266',4.6,1);light(env,1,V(XD,y+6,.5),'#ffc266',7,.7);
 Object.assign(post,{bloom:.82,bt:.62,vig:.95,shutter:.55,dof:.4,focus:lejos(V(XD,y+1,0)),range:5,flash:.34*Math.exp(-r*9)});post.flashC.set('#ffe9b8');
 return{scene:S,over:hud(t,{a:ss(1.0,1.8,n)}),texts:[eti(c,{z:48,a:ss(.6,1.1,n)*(1-ss(3.2,3.8,n))})]}}
/* ========== 12. Sube y pasa a TALENT dormido ========== */
export function sube(t){limpia();const n=q(t)-4,Y=70,yT=Y+10.3;W.luz(.10);dora(.9);const y=Y+K(n,[[0,0,'lin'],[1.15,8.6,'lin'],[2.75,12.4,'lin'],[4,27,'in']]);W.pared(y+1);const c=Q.F,s=.9,tr=trepaLuz(n*2+8);const x=-2.15,z=.35;
 c.g.visible=true;c.at(x-.22*s,y+(tr.y-.36*8-.36*2*n)*s*.8,z,0);const mi=ss(1.0,1.4,n)*(1-ss(2.2,2.6,n));c.set(mixP(tr.p,{...tr.p,hp:-.05,hy:.0},mi),{...caraF,brow:lp(-.35,.7,mi),t});L.vive(c,t,{viento:1,lz:0});luzRecta(t,x,z,y-6,y+18);
 dormido(yT,-.2,t);L.cuerdas.T.set(k=>[XR+.06+.04*Math.sin(k*9+t),lp(yT-8,yT+18,k),-.95]);
 const v=(K(n+.02,[[0,0,'lin'],[1.15,8.6,'lin'],[2.75,12.4,'lin'],[4,27,'in']])-K(n-.02,[[0,0,'lin'],[1.15,8.6,'lin'],[2.75,12.4,'lin'],[4,27,'in']]))/.04;
 const e=n/4;shot(V(-1.42,y+1.15,.1),K(n,[[0,4.3],[1.4,4.7],[2.8,4.7],[4,3.8]]),lp(36,42,e),lp(.42,.72,io(e)),K(n,[[0,-.22],[1.3,.02],[2.6,.10],[4,-.30]]),.03,.5,t);W.cielo(t,30,.10);W.copos.set(t,V(-1.6,y+1,.8),.5);W.caer.set(t,V(-1.6,y+1,1.0),cl((v-3)/6)*.55);W.motas.set(t*2,V(x+.4,y+1.5,.6),.8);
 light(env,0,V(x+.6,y+2.0,1.1),'#ffc266',3.6,.8);Object.assign(post,{bloom:.75,bt:.64,vig:.95,shutter:.6,dof:.35,focus:lejos(V(-1.5,y+1,.2)),range:5});
 return{scene:S,over:hud(t),texts:[eti(c,{z:50,alto:.42}),eti(Q.T,{z:46,at:V(-1.45,yT+1.0,-.2),rot:0,a:ss(.55,.85,n)*(1-ss(2.7,3.0,n))}),...zz(t,V(-.62,yT+.62,-.2),0,ss(1.3,1.6,n)*(1-ss(2.7,3.0,n)))]}}
/* ========== 13. EGO llega solo... a una cornisa ========== */
const cor2=Q.E.corona.clone();S.add(cor2);cor2.scale.setScalar(1.1);LIMPIA.push(()=>{cor2.visible=false});
const grietas=[];{const r=rng(12),gm=mat(env,'#0a0f22',{glow:1});for(let i=0;i<5;i++){const g=new T.Group();S.add(g);let a=V(0,0,0);const d=(i-2)*.34;for(let k=0;k<5;k++){const b=a.clone().add(V(-.13-.05*r(),(r()-.5)*.07,d*.28+(r()-.5)*.13));const m=mesh(new T.BoxGeometry(1,.012,.03-.004*k),gm,null,g);m.position.copy(a).lerp(b,.5);m.scale.x=a.distanceTo(b)*1.15;m.rotation.y=-Math.atan2(b.z-a.z,b.x-a.x);a=b;m.userData.k=k}grietas.push(g)}}
const cascotes=[];{const r=rng(5);for(let i=0;i<16;i++)cascotes.push([mesh(new T.IcosahedronGeometry(.05+.11*r()*r(),0),mat(env,i%3?'#4b5880':'#dfe9ff'),inkMat(env,.010),S),r(),r(),r(),r()])}LIMPIA.push(()=>{grietas.forEach(g=>g.visible=false);cascotes.forEach(g=>g[0].visible=false)});
export function egocae(t){limpia();const n=q(t)-8,Y=150,c=Q.E;W.luz(.22);W.pared(Y+1);const f=Math.max(0,t-X.rompe),cae=.5*15*f*f+.4*f,tem=ss(1.4,1.55,n)*(1-ss(2,2.1,n));
 rep[2].at(-.02,Y-cae,.1);rep[2].g.rotation.set(-.25*f,0,.75*f+.03*ss(1.5,2,n));rep[2].n.scale.y=.05;
 const pos=pose({hip:[0,.94,0],lean:-.14,bend:-.05,hp:-.28,hl:[.12,1.94,.42],hrr:[.10,1.98,-.42],el:[-.2,.1,1],er:[-.2,.1,-1],fl:[.08,.09,.17],fr:[-.08,.09,-.17]}),duda=pose({hip:[-.02,.84,0],lean:.22,bend:.18,hp:.62,hl:[.22,1.05,.52],hrr:[.16,1.10,-.52],el:[-.2,.2,1],er:[-.2,.2,-1],fl:[.08,.09,.20],fr:[-.10,.09,-.20]}),fl_=k=>.10*Math.sin(t*22+k),vu=pose({hip:[0,.9,0],lean:-.35,bend:.1,hp:-.35,hl:[.10+fl_(0),1.95,.38],hrr:[.05+fl_(2),1.92,-.40],el:[-.2,-.3,1],er:[-.2,-.3,-1],fl:[.36+fl_(1),.36,.20],fr:[.18+fl_(3),.18,-.22],pl:-.3,pr:.3});
 const p=mixP(mixP(pos,duda,ss(1.5,1.85,n)),vu,ss(2,2.25,n));c.g.visible=true;c.at(-.98,Y+.05-Math.max(0,cae-.02)+.02*Math.sin(t*60)*tem,.1,Math.PI+.62,.35*f);c.set(p,{eyes:1,cat:1,brow:lp(-1,1.5,ss(1.5,1.8,n)),pena:ss(1.5,1.8,n),smile:1-ss(1.5,1.7,n),blink:n<1.1?1:0,t});L.vive(c,t,{viento:lp(.5,1,ss(2,2.2,n)),lz:0,capa:f>0?1.6*ss(0,.3,f):0});
 // la corona se queda en el aire y cae despues
 c.corona.visible=f<=.02;cor2.visible=f>.02;if(f>.02){c.g.updateMatrixWorld();const h=V(-.98,Y+1.98,.18);cor2.position.set(h.x-.10*f,h.y+1.3*f-.5*5.5*f*f,h.z+.1*f);cor2.rotation.set(1.8*f,3.4*f,.4+2.2*f)}
 const kg=ss(1.45,1.95,n);grietas.forEach((g,i)=>{g.visible=kg>.02&&f<=.01;g.position.set(-.20,Y+.055,.1+(i-2)*.13);g.children.forEach(m=>m.visible=kg*5>m.userData.k+i*.15)});
 cascotes.forEach(([m,a,b,d,h],i)=>{const g=f-.0;m.visible=f>0||(kg>.5&&i<4);const ff=f>0?f:(n-1.7)*.4;m.position.set(-.05-1.3*a-.3*a*ff,Y-.10-.3*b+(1.4*h)*ff-7*ff*ff,.1+(d-.5)*1.2);m.rotation.set(ff*7*a,ff*6*b,ff*5)});polvo.m.position.set(-.35,Y,.1);polvo.set(f>0?f:-1);
 const e=io(n/2),dw=ss(2.05,3,n);shot(V(-.80,Y+lp(1.42,1.26,e)-1.05*dw,.1),lp(lp(4.2,3.35,e),4.4,dw),lp(34,40,e),lp(-.10,.30,e),lp(lp(-.30,-.20,e),.52,dw),lp(.03,-.03,e),.4+1.4*tem+1.5*Math.exp(-f*6)*(f>0?1:0),t);
 W.cielo(t,70,.22);W.copos.set(t,V(-.8,Y+1,.8),.7);light(env,0,V(-1.6,Y+2.3,1.3),'#ffcf90',3.0,.45);Object.assign(post,{bloom:.68,bt:.66,vig:1,shutter:.55,dof:.4,focus:lejos(V(-.9,Y+1,.1)),range:5});
 return{scene:S,over:hud(t),texts:[eti(c,{z:58,alto:.50,a:1-ss(2.3,2.7,n),libre:0})]}}
/* ========== 14. DISCIPLINE ya no puede ========== */
export function disc(t){limpia();const n=q(t)-11,Y=160,c=Q.D;W.luz(.28);W.pared(Y);const baja=.10*ou((n-1.5)/.35)*(n>1.5?1:0)+.13*ou((n-2.75)/.35)*(n>2.75?1:0),f=Math.max(0,t-X.resbalaD),cae=.55*f+.5*3.6*f*f;
 const tb=Math.sin(t*41)*.008*ss(.2,1,n),res=Math.sin(t*3.2)*.018,ll=ss(2.6,3.4,n);
 const p1=pose({hip:[-.15,.86+res,0],lean:-.06+tb,bend:.20+res,hp:lp(.30,.62,ss(.6,1.6,n))-.9*ss(3.7,4,n),hy:-.35,hl:[.22,1.74+baja*.3,.035],hrr:[.22,1.55+baja*.3,-.035],fl:[.36,.30+.02*Math.sin(t*9),.14],fr:[.36,.55,-.13],pl:-1,pr:-1,kl:[.35,1,.42],kr:[.35,1,-.42],el:[-.3,-1,.6],er:[-.3,-1,-.6]}),
 p2=pose({...p1,hip:[-.12,.90,0],lean:-.42,bend:0,hp:-.35,hl:[.50,1.86,.22],hrr:[.30,1.90,-.10],fl:[.30+.05*Math.sin(t*20),.34,.16],fr:[.18,.16,-.16],pl:.2,pr:.4,el:[-.1,-.8,.6],er:[-.1,-.8,-.6]});
 L.carril(c,Y-baja-cae,{x:XR-.45*ss(0,.5,f),z:ZL.D+.15*f});c.set(mixP(p1,p2,ss(.0,.22,f)),{eyes:1,cat:1,brow:lp(.7,1.5,ss(0,.2,f)),pena:1,blink:f>0?0:(n>1.0&&n<1.45)||(n>3.0&&n<3.3)?1:0,t});L.vive(c,t,{viento:.6,lz:.8});L.alumbra(c,.5,{up:-.2,L:1.8});L.tensa('D',Y+1.8,t);
 polvo.m.position.set(-.1,Y+.4-baja,ZL.D);polvo.set(n>2.75&&n<4?(n-2.75)*PULSO:-1);
 const e=io(n/4.6),cF=ss(3.9,4.4,n);shot(V(lp(-.62,-.60,e)-.42*ss(0,.55,f),Y+lp(.95,1.12,e)-cae*.72,1.72),lp(lp(3.7,2.35,e),2.9,cF),lp(34,38,e),lp(.78,.42,e),lp(.30,.62,e),lp(.02,-.05,e),.45+.5*ll,t);
 W.cielo(t,76,.28);W.copos.set(t,V(-.8,Y+1,2),.8);W.ventisca.set(t,V(-.8,Y+1,1.9),.4);light(env,0,V(-1.1,Y+2.2,2.7),'#ffd9a0',2.8,.45);
 Object.assign(post,{bloom:.64,bt:.67,vig:1.05,shutter:.5,dof:.7,focus:lejos(V(-.5,Y+1.2,1.75)),range:2.8,sat:lp(1,.85,e)});
 return{scene:S,over:hud(t,{a:1-.0*e}),texts:[eti(c,{z:52,a:1-ss(3.9,4.2,n)}),{s:"I CAN'T HOLD ON.",x:540,y:1390,z:64,a:dur(t,X.nopuedo,X.resbalaD+.12,.2,.14)}]}}
/* ========== 15. "I've got you." ========== */
export function manos(t){limpia();const n=q(t)-16,r=t-X.atrapa,Y=162,d=Q.D,c=Q.F;W.luz(.34);dora(.55);W.pared(Y);const reb=-.16*Math.sin(Math.min(1,r/.42)*Math.PI)*Math.exp(-r*1.4)+.02*Math.sin(t*2.2),pen=.10*Math.sin(r*2.4)*Math.exp(-r*.6),W0=V(-.86+pen,Y+1.02+reb,1.92),xs=-1.46;
 const sb=ss(2.6,4,n);const s=.9,yF=Y+.34+reb*.95;c.g.visible=true;c.at(xs+.03,yF-.06,1.88,-.42);const mr=V(xs+.10,yF+1.70,1.80);
 const pf=pose({hip:[-.02,.86,0],lean:.50,bend:.16,hp:.10,hy:-.18,tw:-.10,hl:loc(c,mr),hrr:loc(c,W0.clone().add(V(.002,.000,.040))),fl:[-.06,.34,.08],fr:[-.02,.26,-.06],pl:.3,pr:.2,kl:[1,.5,.5],kr:[1,.5,-.5],el:[-.7,.2,.7],er:[-.2,-.8,-.6]});c.set(pf,{eyes:1,cat:1,brow:lp(-1,.4,ss(.5,1.5,n)),pena:.4,smile:.75*ss(1.5,2.3,n),blink:n>2.9&&n<3.1?1:0,t});L.vive(c,t,{viento:.7,lz:0});
 luzRecta(t,xs+.10,1.80,Y-7,Y+16,1,.015);
 d.g.visible=true;const yD=W0.y-1.90*1.02;d.at(W0.x+.12,yD,W0.z-.02,-2.50,-.05*Math.sin(r*2.4));const pd=pose({hip:[0,.88,0],lean:-.05,bend:-.05,hp:-.42,hy:.30,hr:0,hl:[.10+.03*Math.sin(t*5),1.02,.36],hrr:loc(d,W0.clone().add(V(.008,-.030,-.020))),fl:[-.10+.09*Math.sin(t*4),.10,.11],fr:[.08+.09*Math.sin(t*4+2),.16,-.11],pl:.8,pr:.6,kl:[1,.1,.15],kr:[1,.1,-.15],el:[-.4,-.6,.8],er:[-.3,-.8,-.7]});
 d.set(pd,{eyes:1,cat:1,brow:1.2,pena:1-ss(1.5,2.5,n),smile:.5*ss(2.2,3,n),blink:n>1.7&&n<1.9?1:0,t});L.vive(d,t,{viento:.6,lz:.6});L.tensa('D',Y+3,t,{x:XR+.05});
 chispa.m.position.copy(W0);chispa.set(r+.12);const e=io((n-.75)/1.5);shot(V(lp(W0.x,-1.06,e),lp(W0.y+.02,Y+.98,e),1.86),K(n,[[0,1.05],[.7,.92],[2.25,3.15],[4,2.95]]),lp(30,36,e),lp(.10,.28,e),lp(.05,.20,e),lp(.10,-.02,e),.4+1.6*Math.exp(-r*6),t);
 W.cielo(t,80,.34);W.copos.set(t,V(-1,Y+1,2),.7);W.motas.set(t,V(-1.1,Y+1.2,2.2),.7);light(env,0,V(-1.5,Y+2.2,2.8),'#ffc266',3.4,.8);light(env,1,W0.clone().add(V(0,.1,.5)),'#ffe2a6',1.2,.35+.35*Math.exp(-r*3));
 Object.assign(post,{bloom:lp(.42,.74,ss(.3,1.2,r)),bt:lp(.80,.64,ss(.3,1.2,r)),vig:1,shutter:.5,dof:.7,focus:lejos(V(-1,Y+1,1.88)),range:2.6,flash:.22*Math.exp(-r*10)});post.flashC.set('#ffe9b8');
 return{scene:S,over:hud(t,{a:ss(1.2,2,n)}),texts:[eti(c,{z:46,a:ss(1.9,2.3,n)}),eti(d,{z:42,a:ss(1.9,2.3,n),alto:.36}),{luz:1,s:"I'VE GOT YOU.",x:540,y:1500,z:92,a:dur(t,X.yotengo-.1,E.juntos-.02,.25,.15)}]}}
/* ========== 16. Suben juntos: se abren las nubes ========== */
const nb=[];{const r=rng(19);for(let i=0;i<16;i++){const m=new T.Sprite(new T.SpriteMaterial({map:null,transparent:true,depthWrite:false}));m.userData=[r(),r(),r(),r()];m.renderOrder=4;S.add(m);nb.push(m)}}LIMPIA.push(()=>nb.forEach(m=>m.visible=false));
export function juntos(t){limpia();const n=q(t)-20,al=ss(.3,2.6,n);W.luz(lp(.36,1,al));dora(.5);const Y=176,tope=Y+7.4;const y0=Y+K(n,[[0,0,'lin'],[4,2.6,'in']]);W.pared(Y+2,true,1e9);
 const D=trepar('D',n*1.5+10,y0-.33*10*1.02-.55,t,{H:.34,z:1.35,lz:1-al,cara:{brow:-.6,smile:.5}});const c=Q.F,s=.9,tr=trepaLuz(n*1.5+9,{wx:L.wxDe(c)});const x=XR-.25,z=.35;c.g.visible=true;c.at(x-.22*s,y0+(tr.y-.36*9)*s-.35,z,0);c.set(tr.p,{...caraF,smile:.6,t});L.vive(c,t,{viento:.8,lz:0});luzRecta(t,x,z,Y-6,Y+30);
 const e=io(n/4);const ty=y0+lp(.9,2.6,e);shot(V(lp(-.75,-1.15,e),ty,lp(.85,.75,e)),lp(4.6,5.6,e),lp(40,52,e),lp(.85,.30,e),lp(-.12,-.62,e),lp(-.04,.03,e),.5,t);W.cielo(t,lp(84,110,al),al);
 nb.forEach((m,i)=>{const[a,b,cc,d]=m.userData;m.material.map=W.nubeT(al>.5,i);const op=ss(.2,1.2,n);m.visible=true;const lado=i%2?1:-1;m.position.set(-.3-1.6*a,ty+1.0+4.8*b-1.5*n,.6+lado*(1.2+1.7*cc+1.9*op*op+.5*n));const w=2.2+2.2*d;m.scale.set(w,w*.55,1);m.material.opacity=(i%4==0?.42:.75)*(1-ss(1.4,3.0,n)*.8)*ss(0,.3,n+.3)});
 W.copos.set(t,V(-1,ty,1),.6*(1-al*.6));W.motas.set(t*1.6,V(-1.2,ty,1),.9);light(env,0,V(-1.6,y0+2.6,1.4),'#ffc266',4,.6);light(env,1,V(-2,Y+9,1),'#ffd27a',9,.9*al);
 Object.assign(post,{bloom:lp(.72,.95,al),bt:lp(.65,.62,al),vig:.95,shutter:.55,dof:.3,focus:lejos(V(-.6,y0+1,.8)),range:7,flash:.8*ss(3.55,4,n)});post.flashC.set('#fff0cc');
 return{scene:S,over:hud(t),texts:[eti(c,{z:46,a:1-ss(2.9,3.5,n)}),eti(Q.D,{z:46,a:1-ss(2.9,3.5,n)})]}}
