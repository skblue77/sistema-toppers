import * as M from '../motor.js';import {T,V,C,cl,lp,ss,io,ou,inn,back,K,TAU,noise,cam,post,shot,glow,light,mat,inkMat,mesh,box} from '../motor.js';import {E,X,P,V as VV,PULSO,S0,V0} from '../tiempos.mjs';
import * as W from '../cancha.js';import {S,env,RB} from '../cancha.js';import * as CA from '../calle.js';import * as L from '../elenco.js';import {Q,pon,eti,DON,NINO,MAMA} from '../elenco.js';import {pose,mixP,KP,cone} from '../personajes.js';import * as F from '../futbol.js';
import {lugar,refl,enfoca,pre,lejos,mira,prende,apagaL,ZP,agua,nievB,pastoB,polvo,chispa,estalla,local} from './comun.js';import {hud} from '../hud.js';import {dur} from '../textos.js';import {llueve,enPiso} from './practica.js';
const TX=(s,a,b,t,o={})=>({s,x:540,y:1550,z:62,a:dur(t,a,b,.2,.2),...o});
export const X0=6.4;   // donde intenta la chilena
const solaD=(k,o)=>refl({D:k},o);
// cinco dedos arriba: k 0..1 levanta el brazo derecho; m = [x,y,z] de la mano ya arriba
const MANO=[.30,1.78,-.30];
const levanta=(p,k,m=MANO)=>({...p,hrr:p.hrr.map((v,i)=>lp(v,m[i],k)+(i==0?.18*Math.sin(Math.PI*k):0)),er:[-.2,-1,-.6]});
/* ========== 6. Se quedo solo ========== */
export function solo(t){lugar('noche',{amb:'#a9bbf0',shade:'#475490',GA:'#1f2d5a'});solaD(1.15,{haz:.30,kl:.62});const u=t-S0;llueve(t,V(5.5,3,0),.75);
 const s=t-X.falla,c=Q.D,yaw=0;let p;const x0=X0;
 // levanta el balon con el pie, salta... y no le pega
 if(s<-.80){p=mixP(F.parado({hp:.35}),F.domina(ss(0,1,(u-.15)/.5)*.0+0).p,Math.sin(Math.PI*ss(.12,.75,u)));p=mixP(p,F.chilena(-.8).p,ss(.72,.95,u));c.at(x0,0,0,yaw);pon(c,p,t,{pena:0})}
 else pon(c,F.ponChilena(c,s,x0,0,yaw),t,{blink:s>.44&&s<.75?1:undefined,brow:s>.44?.6:-.7});
 const b=u<.42?V(x0+.40,RB+.25*ss(.2,.42,u),0):s<.02?(()=>{const a=(u-.42)/(X.falla-S0+.02-.42);return F.vuelo(V(x0+.40,.42,0),V(x0-.62,1.70,.10),a,1.45)})():(()=>{const q=s-.02;let y=1.70-4.2*q-4.9*q*q,x=x0-.62-1.0*q;if(y<RB){const h=q-.27;y=RB+Math.abs(Math.sin(h*7))*.42*Math.exp(-h*2.6);}return V(x,Math.max(RB,y),.10+.35*q)})();
 W.balones[0].set(b,[0,0,u*7]);estalla(agua,V(x0-.95,.02,0),t-X.cae);
 const g=ou(u/3.15),im=Math.exp(-Math.max(0,t-X.cae)*6)*(t>X.cae);{const q=io((u-.10)/1.35),e=ss(1.3,3.15,u);shot(V(lp(4.2,x0-.45,q)-.42*e,lp(2.55,lp(1.45,.95,e),q),0),lp(9.2,lp(4.9,4.5,e),q),lp(48,34,q),lp(-1.57,lp(-.62,-.40,e),q),lp(-.03,.05,q),.0,.4+2.2*im,t)}
 enfoca(V(x0-.3,.8,0),2.6);W.hojas.set(V(x0+.4,0,.4),t);Object.assign(post,{bloom:.62,bt:.70,vig:.95,shutter:.5,sat:.92});
 return{scene:S,pre,over:hud(t),texts:[eti(c,{z:48,a:dur(t,S0-.3,S0+3.15,.2,.01),alto:.34})]}}
/* ========== 7. GO HOME, KID. ========== */
const XD=V(6.92,0,-3.48);   // el velador, junto a la caja de la luz
const lev=()=>W.caja.pal.localToWorld(V(0,.24,0));
function palanca(on){W.palanca(on);W.caja.updateMatrixWorld(true)}
function velador(t,on,o={}){const c=DON;c.at(XD.x,0,XD.z,o.yaw??-1.15);palanca(on);const h=local(c,lev().add(V(0,.02,.05)));let p=F.respira(F.parado({hrr:h,er:[-.1,-1,-.5],hl:[.10,.80,.28],hp:.05,hy:o.hy??-.25,...o.p}),t);pon(c,p,t,{brow:o.brow??.3,pena:o.pena??.3,smile:o.smile||0,blink:o.blink});return c}
export function vete(t){const u=t-E.velador,of=t-(E.velador+1.75),on=of<0?1:0,k=on?1.1:apagaL(of);lugar(on?'noche':'oscuro',on?{amb:'#b4c2f0',shade:'#4e5b98',GA:'#24336a'}:{});solaD(k,{haz:.24,kl:.6});llueve(t,V(6.8,2.4,-1.5),.6);
 const ba=ss(1.45,1.75,u);velador(t,1-inn(ba),{hy:-.15,brow:.5,pena:.8,p:{lean:.03+.05*ba}});
 // DISCIPLINE adelante, de espaldas, todavia en el piso
 const d=Q.D,p=enPiso(t,{hy:.35,hp:-.05});d.at(5.72,0,.35,.62);pon(d,p,t);W.balones[0].set(V(5.1,RB,.15));
 const g=ss(0,2.5,u);shot(V(lp(6.58,6.62,g),lp(1.12,1.16,g),-3.0),lp(3.30,3.05,g),36,lp(.24,.16,g),lp(.035,.02,g),0,.35,t);
 light(env,0,V(7.4,1.9,-2.6),'#ffcf8a',3.2,.55*on);enfoca(V(6.3,.7,-1.6),3);W.hojas.set(V(6.4,0,-.6),t);Object.assign(post,{bloom:.6,bt:.72,vig:.95,shutter:.4,sat:.92,dof:.75,focus:lejos(V(6.9,1.3,-3.4)),range:3.4});
 return{scene:S,pre,over:hud(t),texts:[TX('GO HOME, KID.',X.vete,E.cinco-.02,t,{at:null})]}}
/* ========== 8. FIVE MORE MINUTES. ========== */
export function cinco(t){const u=t-E.cinco;lugar('oscuro',{amb:'#7f96d8',shade:'#3a4678'});solaD(.10,{haz:0,kl:.4});llueve(t,V(6,2,0),.5);
 const c=Q.D,k=back(ss(.12,.62,u)),a=ss(0,.5,u);let p=pose({hip:[-.02,lp(.30,.52,a),0],lean:.04,bend:.06,hp:lp(.15,-.16,a),hl:[.14,.62,.20],hrr:[.10,.62,-.22],fl:[.34,.09,.12],fr:[-.30,.10,-.10],pr:1.1,kl:[1,.3,.1],kr:[1,-.3,-.1]});p=levanta(p,cl(k,0,1.08),[.36,1.40,-.26]);
 c.at(5.6,0,0,1.21);pon(c,F.respira(p,t,1.6),t,{brow:-.5,pena:0,smile:0});c.mano.R.ver(true,Math.PI/2+.1);W.balones[0].set(V(5.02,RB,-.35));
 const h=c.world(c.wR),z=io((u-1.55)/.75);const tg=V(5.70,.92,-.05).lerp(h.clone().add(V(.02,.10,0)),z);shot(tg,lp(lp(2.35,2.10,ss(0,1.6,u)),.62,z),30,Math.PI+lp(.92,.62,ss(0,2.3,u)),lp(.04,.02,z),lp(-.02,.02,u/2.3),.35,t);
 light(env,0,V(7.0,1.9,-1.9),'#a9c6ff',4,.60);light(env,1,V(4.6,1.8,1.2),'#9fc0ff',2.6,.7);enfoca(V(5.7,.6,0),1.8);W.hojas.set(V(5.9,0,.3),t);Object.assign(post,{bloom:.6,bt:.80,vig:.95,shutter:.4,flash:.55*inn((u-2.08)/.22)});post.flashC.set('#ffe2b0');
 return{scene:S,pre,over:hud(t),texts:[TX('FIVE MORE MINUTES.',X.mano-.42,E.calle-.02,t),eti(c,{z:42,a:(1-ss(1.2,1.5,u))*ss(0,.2,u),dy:0,alto:.30})]}}
/* ========== 9. La calle: la misma mano, muchos años antes ========== */
const NP=V(.72,0,.50),MP=V(CA.PUERTA.x-.10,CA.PUERTA.y,CA.PUERTA.z+.12);
export function calle(t){const u=t-E.calle,pr=t-X.foco,on=prende(pr);lugar('calle');CA.luzCalle(pr>0?on:0);const cal=ss(0,.5,pr);env.uAmb.value.lerp(C('#fff0d8'),cal*.55);env.uShade.value.lerp(C('#b07a92'),cal*.5);W.pisoU.uGA.value.multiplyScalar(lp(1,.92,cal));
 const c=NINO,s=t-(X.brincaN+.40),ymom=mira(NP,MP);let bp;
 if(s<-.85){const k=1-ss(1.75,2.05,u),br=ss(1.72,1.95,u)*(1-ss(2.15,2.4,u));let p=F.respira(F.parado({hp:-.22,hl:[.08,.82,.26]}),t,1.5);p=levanta(p,k,MANO);p=mixP(p,F.parado({hip:[0,.94+.10*Math.sin(Math.PI*br),0],hl:[.05,1.62,.42],hrr:[.05,1.62,-.42],hp:-.25}),br);c.at(NP.x,Math.max(0,.13*Math.sin(Math.PI*br)),NP.z,lp(ymom,0,ss(2.1,2.45,u)));pon(c,p,t,{smile:lp(.5,1,ss(1.7,1.9,u)),brow:.5,pena:.6*k});c.mano.R.ver(k>.5,Math.PI/2);bp=V(NP.x+.24,RB*.86,NP.z+.05)}
 else{const e=ss(.95,1.35,s);let p;if(s<1.0){p=F.ponChilena(c,s,NP.x,NP.z,0,{salto:.80})}else{p=F.tirado(t,{bend:.02+.05*Math.abs(Math.sin(t*9)),hl:[.12,.86,.30]});F.acuesta(c,p,NP.x-.82*.62,NP.z,0)}pon(c,p,t,{smile:s>.5?1:.4,blink:s>.44?1:undefined,brow:.5});
  const q0=-.72;bp=s<q0?V(NP.x+.24,RB*.86,NP.z+.05):s<.0?F.vuelo(V(NP.x+.24,.12,NP.z+.05),V(NP.x-.30,1.42,NP.z),(s-q0)/-q0,.55):(()=>{const f=s/.30;if(f<1)return V(lp(NP.x-.30,-.62,f),1.42+.35*f-.35*f*f,lp(NP.z,CA.ZW+.14,f));const q=s-.30;let y=1.42-.3*q-4.9*q*q,z=CA.ZW+.14+1.5*q;if(y<.13){const h=q-.49;y=.13+Math.abs(Math.sin(h*6.5))*.34*Math.exp(-h*2)}return V(-.62-.15*q,Math.max(.13,y),Math.min(z,.9))})()}
 W.balones[0].set(bp,[t*2,0,-t*5*(s>-.7)]);estalla(polvo,V(NP.x-.55,.02,NP.z),t-X.caeN);
 // la mama: mira, y prende el foco
 const m=MAMA,to=ss(1.25,1.65,u)*(1-ss(2.0,2.4,u));m.at(MP.x,MP.y,MP.z,mira(MP,NP));let pm=F.respira(F.parado({hl:[.10,.98,.10],hrr:[.10,.98,-.10],hp:.18,el:[-.3,-1,.6],er:[-.3,-1,-.6]}),t);const sw=local(m,V(MP.x-.42,1.52,CA.ZW+.10));pm=mixP(pm,{...pm,hrr:sw,er:[-.2,-1,-.5],hp:.0},to);if(s>.4)pm=mixP(pm,F.parado({hl:[.14,1.36,.10],hrr:[.14,1.34,-.10],hp:.12,el:[-.2,-1,.6],er:[-.2,-1,-.6],bend:.12}),ss(.4,.75,s));pon(m,pm,t,{smile:lp(.35,1,ss(1.6,2,u)),blink:s>.5?1:undefined});
 const h=NINO.world(NINO.wR);const a=io(u/1.15),b=io((u-1.55)/1.6),d=ss(2.4,4.6,u),d2=ss(2.2,3.45,u);const t1=h.clone().add(V(.02,.07,0)),t2=V(1.02,1.42,-.45),t3=V(lp(.88,.78,d2),1.36,-.5);const tg=t1.lerp(t2,a).lerp(t3,b);shot(tg,lp(lp(.62,5.2,a),lp(5.3,6.35,d2),b),lp(30,34,a),lp(lp(.95,.30,a),lp(-.10,-.22,d),b),lp(.02,.05,a),lp(.02,0,a),.35,t);
 light(env,0,CA.FOCO.clone().add(V(-.2,-.1,.6)),'#ffd28a',3.0,.42*on*(pr>0));light(env,1,V(2.4,1.4,-1.0),'#ffcf8a',1.8,.4);enfoca(V(.6,.7,0),2.9);
 Object.assign(post,{bloom:.55,bt:.86,vig:.7,shutter:.5,flash:.34*Math.exp(-u*8)+.10*Math.exp(-Math.max(0,pr)*8)*(pr>0)});post.flashC.set('#ffe2b0');post.tint.set('#fff6ec');
 return{scene:S,pre,over:hud(t),texts:[TX('FIVE MORE MINUTES, MOM!',X.nino,X.brincaN+.15,t),L.eti(m,{s:'MOM',z:44,c:'#fff1d6',gl:'rgba(255,190,110,.8)',alto:.33,a:dur(t,E.calle+.95,E.duda-.05,.25,.2)})]}}
/* ========== 10. La mano en la palanca ========== */
export function duda(t){const u=t-E.duda,d=V0-E.duda;lugar('oscuro',{amb:'#8ba0dc',shade:'#414d82'});solaD(.08,{haz:0});llueve(t,V(7,2,-2),.45);const su=ss(d-.30,d,u);velador(t,su*.9,{hy:lp(-.55,-.05,ss(.75,1.25,u)),brow:.6,pena:lp(.8,.1,ss(.8,1.3,u)),smile:ss(.95,1.35,u),blink:u>.55&&u<.78?1:0,p:{lean:.02-.05*su}});
 const k=ss(0,d,u);shot(V(lp(7.16,7.24,k),lp(1.50,1.46,k),-3.62),lp(1.75,1.28,k),30,lp(.02,.20,k),.02,lp(.02,-.02,k),.3,t);
 light(env,0,V(7.0,1.6,-2.5),'#b9ceff',2.6,.65);light(env,1,V(7.8,1.5,-3.5),'#59ff8a',.9,.0);enfoca(V(7.2,1,-3.5),1.6);W.hojas.set(V(7,0,-2),t,.075,false);Object.assign(post,{bloom:.6,bt:.80,vig:1,shutter:.4});
 return{scene:S,pre,over:hud(t)}}
/* ========== 11. Se prende la luz: noche tras noche ========== */
const silla=(()=>{const g=new T.Group();S.add(g);const m=c=>mat(env,c),ik=inkMat(env,.012);const as=mesh(new T.BoxGeometry(.46,.05,.46),m('#c9603a'),ik,g);as.position.y=.44;const re=mesh(new T.BoxGeometry(.05,.44,.46),m('#c9603a'),ik,g);re.position.set(-.23,.74,0);re.rotation.z=.12;for(const x of[-.2,.2])for(const z of[-.2,.2]){const p=mesh(cone(.016,.016,.42,8),m('#8a94b8'),ik,g);p.position.set(x,.02,z)}const te=mesh(new T.CylinderGeometry(.045,.05,.24,16),m('#3a8a6a'),ik,g);te.position.set(.08,.13,.38);const ta=mesh(new T.CylinderGeometry(.04,.045,.07,16),m('#dfe6ff'),ik,g);ta.position.set(.08,.285,.38);return g})();
import {LIMPIA} from './comun.js';LIMPIA.push(()=>silla.visible=false);
const PSI=V(4.55,0,-2.75);
function acompana(t,o={}){silla.visible=true;silla.position.copy(PSI);silla.rotation.y=-.75;const c=DON;c.at(PSI.x,0,PSI.z,-.75);const ar=o.fest||0;let p=F.sentado(t,{hip:[-.04,.52,0],hl:[.20,.86,.10],hrr:[.20,.86,-.10]});p=mixP(p,F.parado({hip:[.18,.96+.05*Math.abs(Math.sin(t*12)),0],hl:[.12,1.90,.40],hrr:[.12,1.90,-.40],hp:-.2}),ar);pon(c,p,t,{smile:lp(.4,1,ar),brow:.4,pena:0});return c}
const todas=(k,o)=>refl({M:k,T:k,D:k,X:k,E:k},o);
// chilena con el balon que llega; caida = segundo en que toca el piso
function intento(t,caida,o={}){const s=t-caida+.46,c=Q.D,x0=o.x0??X0;let p;if(s<1.05)p=F.ponChilena(c,s,x0,0,0);pon(c,p,t,{blink:s>.44&&s<.8&&!o.gol?1:undefined,brow:-.8,...o.cara});
 const mb=V(x0-.40,F.ALTO_CONTACTO,0);let b;if(o.gol){b=s<0?mb.clone().add(V(-s*4.4,-s*1.5-3.2*s*s,s*.8)):F.vuelo(mb,V(-1.2,1.55,.9),Math.min(1,s/.29),.05);if(s>.29)b=V(-1.15,Math.max(RB,1.55-5*Math.pow(s-.29,2)),.9)}else{const e=o.err??V(0,.35,.12);b=s<.05?mb.clone().add(e).add(V(-(s-.05)*4.4,-(s-.05)*1.2-3.4*Math.pow(s-.05,2),0)):(()=>{const q=s-.05;return V(mb.x+e.x-4.6*q,Math.max(RB,mb.y+e.y-1.2*q-4.9*q*q),e.z+.4*q)})()}
 W.balones[0].set(b,[0,0,s*9*(o.gol?-3:1)]);return{s,c,x0}}
export function m1(t){const s=t-V0;lugar('noche',{L:[-.35,.80,.50]});const k=prende(s);todas(k*1.05,{haz:.20,kl:.27});
 // se prenden TODAS. el se levanta de un salto y corre por el balon
 const c=Q.D,n=s/PULSO;const j=ss(.05,.45,s);let p=mixP(enPiso(t),F.corre((s+1)*2.3,{lean:.30}),j);c.at(lp(6.0,2.6,cl((s-.25)/.95)),.18*Math.sin(Math.PI*cl((s-.05)/.4)),0,Math.PI);pon(c,p,t);W.balones[0].set(V(lp(4.75,1.9,ss(.55,1.17,s)),RB,.12),[0,0,s*6]);const g=ou(s/1.17);
 shot(V(lp(4.6,3.2,g),lp(3.6,2.6,g),0),lp(9.4,8.0,g),lp(52,48,g),-Math.PI/2+lp(-.10,.12,g),lp(-.18,-.11,g),lp(-.04,.02,g),.5+3*Math.exp(-s*7),t);
 enfoca(V(4.6,.5,0),3.2);W.hojas.set(V(7,0,0),t);Object.assign(post,{bloom:.8,bt:.64,vig:.8,shutter:.5,flash:.72*Math.exp(-s*6)});post.flashC.set('#fff6df');return{scene:S,pre,over:hud(t),texts:[eti(c,{z:46})]}}
export function m2(t){lugar('noche',{L:[-.45,.80,.45]});todas(1,{haz:.18,kl:.27});llueve(t,V(5.6,2.6,0),1);W.lluvia.u.op.value=.8;const{s,c,x0}=intento(t,X.caida1);estalla(agua,V(x0-.95,.02,0),t-X.caida1);acompana(t);const u=t-E.m2,im=Math.exp(-Math.max(0,t-X.caida1)*7)*(t>X.caida1);
 shot(V(lp(5.7,5.45,u),lp(1.35,.95,ss(.3,.9,u)),-.2),lp(4.6,3.9,u),38,lp(.42,.20,u),lp(.02,.05,u),-.03,.4+3.5*im,t);enfoca(V(5.4,.7,-.6),3);W.hojas.set(V(5.8,0,.4),t);Object.assign(post,{bloom:.62,bt:.70,vig:.9,shutter:.55,flash:.20*Math.exp(-u*9)});return{scene:S,pre,over:hud(t),texts:[eti(c,{z:46})]}}
export function m3(t){lugar('nevada',{nie:1,L:[-.45,.80,.45]});todas(1,{haz:.22,kl:.15});W.nieve.set(t,V(5.4,2.4,0),.95);const{s,c,x0}=intento(t,X.caida2,{err:V(.05,-.30,-.1)});estalla(nievB,V(x0-.95,.05,0),t-X.caida2);acompana(t);const u=t-E.m3,im=Math.exp(-Math.max(0,t-X.caida2)*7)*(t>X.caida2);
 shot(V(lp(5.6,5.4,u),lp(1.40,1.0,ss(.3,.9,u)),-.2),lp(4.5,4.0,u),38,lp(-.34,-.14,u),lp(.05,.03,u),.03,.4+3.5*im,t);enfoca(V(5.4,.7,-.6),3);W.hojas.set(V(5.8,0,.4),t,.03);Object.assign(post,{bloom:.62,bt:.76,vig:.8,shutter:.55,flash:.20*Math.exp(-u*9)});return{scene:S,pre,over:hud(t),texts:[eti(c,{z:46})]}}
export function m4(t){lugar('noche',{L:[-.45,.80,.45]});todas(1,{haz:.18,kl:.27});W.motas.set(t,V(4.6,2,0),.4);const{s,c,x0}=intento(t,X.pega+.46,{gol:1,x0:5.6,cara:s_=>0});const u=t-E.m4;acompana(t,{fest:ss(X.pega+.10,X.pega+.30,t)});W.porteria.set(V(-1.1,1.55,.9),s-.27,.85);estalla(chispa,V(x0-.4,F.ALTO_CONTACTO,0),t-X.pega);
 const im=Math.exp(-Math.max(0,s)*8)*(s>0);shot(V(lp(4.9,3.95,ss(.75,1.17,u)),lp(1.5,1.45,u),-.3),lp(4.7,5.6,ss(.7,1.17,u))*(1-.05*im),40,lp(.52,.30,u),lp(.03,.05,u),-.02,.4+2.5*im,t);enfoca(V(4.8,.8,-.5),3.4);W.hojas.set(V(5.2,0,.4),t);Object.assign(post,{bloom:.66,bt:.68,vig:.85,shutter:.55,flash:.20*Math.exp(-u*9)+.35*im});return{scene:S,pre,over:hud(t),texts:[eti(c,{z:46})]}}
