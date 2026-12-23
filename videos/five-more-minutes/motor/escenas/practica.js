import * as M from '../motor.js';import {T,V,C,cl,lp,ss,io,ou,inn,back,K,TAU,noise,cam,post,shot,glow,light,H} from '../motor.js';import {E,X,P,PULSO,S0} from '../tiempos.mjs';
import * as W from '../cancha.js';import {S,env,RB} from '../cancha.js';import * as L from '../elenco.js';import {Q,TODOS,pon,eti} from '../elenco.js';import {pose,mixP,KP} from '../personajes.js';import * as F from '../futbol.js';
import {lugar,refl,enfoca,pre,lejos,mira,prende,apagaL,rueda,ZP,agua,pastoB,polvo,estalla,local} from './comun.js';import {hud} from '../hud.js';import {dur} from '../textos.js';
const n0=t=>(t-P(0))/PULSO;
// que reflectores siguen prendidos en el segundo t
export const LUZ=t=>({M:apagaL(t-X.apagaM),T:apagaL(t-X.apagaT),X:apagaL(t-X.apagaX),E:apagaL(t-X.apagaE),D:1});
// cada luz que se va deja la cancha un poco mas oscura
export function penumbra(t){const l=LUZ(t),q=(Math.min(1,l.M)+Math.min(1,l.T)+Math.min(1,l.X)+Math.min(1,l.E))/4,k=lp(.70,1,q);env.uAmb.value.multiplyScalar(k);env.uShade.value.multiplyScalar(lp(.66,1,q));W.pisoU.uGA.value.multiplyScalar(lp(.72,1,q));refl(l,{haz:lp(.24,.15,q),kl:lp(.44,.27,q)});return q}
const OR=['M','T','D','X','E'];
const TX=(s,a,b,t,o={})=>({s,x:540,y:1550,z:62,a:dur(t,a,b,.16,.16),...o});
/* ========== 0. Los cinco de espaldas: la camara lee sus nombres y se abre ========== */
export function base(t){lugar('noche');refl(LUZ(t));
 OR.forEach((k,i)=>{const c=Q[k],on=t>=X.nombres[i]-.05,g=on?.9*Math.exp(-(t-X.nombres[i])*4):0;c.at(6.2,0,ZP(k)*1.0,Math.PI);const b={M:{hip:[0,.94+.012*Math.abs(Math.sin(t*9)),0]},T:{hip:[0,.94,.03],roll:.04},E:{hl:[.02,1.0,.36],hrr:[.02,1.0,-.36],el:[-.2,-.2,1],er:[-.2,-.2,-1]},X:{hrr:[.10,.92,-.20],roll:-.03},D:{}}[k];pon(c,F.respira(F.parado({hl:[.04,.80,.26],hrr:[.04,.80,-.26],...b}),t+i),t);c.dorso.material.uniforms.uGlow.value=g;c.dorso.material.uniforms.uColor.value.set(on?'#ffffff':'#5a6488');W.balones[i].set(V(5.72,RB,ZP(k)*1.0+.12),[i,i*2,i*.7])});
 const ks=[[0,2.22]];OR.forEach((k,i)=>{const q=X.nombres[i],z=ZP(k)*1.0;ks.push([q-.13,i?ZP(OR[i-1]):2.05,'ss'],[q+.02,z,'ss'])});const z=K(t,ks),ab=io((t-1.93)/.97);
 shot(V(lp(6.2,4.4,ab),lp(1.30,2.75,ab),lp(z,0,ab)),lp(2.05,10.3,ab),lp(30,42,ab),-Math.PI/2+lp(-.16*Math.sin(t*2),0,ab),lp(-.02,-.02,ab),lp(.02,0,ab),.4,t);
 enfoca(V(6.4,.3,0),4.2);W.hojas.set(V(6.6,0,lp(z,0,ab)),t);W.motas.set(t,V(4,3,0),.45);Object.assign(post,{bloom:.62,bt:.70,vig:.85,shutter:.32});
 return{scene:S,pre,over:hud(t),texts:OR.map((k,i)=>eti(Q[k],{z:34,m:26,alto:(i%2?.62:.34)+(k=='E'?.12:0),incl:0,a:ss(2.05+.06*i,2.3+.06*i,t),pop:1+.3*Math.exp(-Math.max(0,t-2.1-.06*i)*9)}))}}
/* ========== 1. Golpe: los cinco patean. Se ve desde atras de la red ========== */
const ORT=['M','T','X','D','E'],DEST={M:V(-1.35,1.75,1.45),T:V(-1.2,2.0,.75),X:V(-3.2,3.6,-1.4),D:V(-1.45,1.0,.05),E:V(-1.4,1.55,-1.55)};
export function salida(t){lugar('noche');refl(LUZ(t));let ul=[V(0,-9,0),-1];const n=n0(t);
 ORT.forEach((k,i)=>{const c=Q[k],q=X.tiros[i],z=ZP(k)*1.0,s=t-q,B0=V(4.9,RB,z+.10),k1=cl((s+.40)/.80),x=K(s,[[-.9,6.2,'lin'],[-.42,5.9,'ss'],[0,5.36,'lin'],[.4,5.05,'ou']]);c.at(x,0,z,Math.PI);let p;if(s<-.42)p=mixP(F.respira(F.parado(),t+i),F.corre(t*2.6,{D:1.2,lean:.12}),ss(-1.0,-.7,s));else p=F.patea(k1);if(s>.45)p=mixP(p,F.respira(F.parado(),t),ss(.45,.8,s));pon(c,p,t,{viento:.8});c.dorso.material.uniforms.uGlow.value=0;
  const D=DEST[k],T_=.30;let b;if(s<0)b=B0.clone();else if(s<T_)b=F.vuelo(B0,D,s/T_,.12);else{const f=s-T_;b=k=='X'?V(D.x-9*f,D.y+1.5*f-4.9*f*f,D.z-1.2*f):V(D.x+.35*ou(f*2)-.1,Math.max(RB,D.y-4.9*f*f*.8),D.z*.97)}W.balones[i].set(b,[s*9*(s>0),i,s>0?s*14:0]);if(k!='X'&&s>=T_-.02&&s<1.2)ul=[D,s-T_+.02]});
 W.porteria.set(ul[0].clone().setX(ul[0].x+.2),ul[1],.85);const k=ss(0,4,n);
 shot(V(lp(3.2,3.0,k),lp(1.45,1.55,k),lp(-.25,.25,k)),lp(7.9,7.0,k),lp(58,54,k),Math.PI/2+lp(.10,-.12,k),lp(-.05,.02,k),lp(.03,-.02,k),.6+1.2*Math.exp(-Math.max(0,ul[1])*8)*(ul[1]>0?1:0),t);
 enfoca(V(4.6,.3,0),4.6);W.hojas.set(V(3.4,0,0),t);Object.assign(post,{bloom:.6,bt:.72,vig:.85,shutter:.6,flash:.30*Math.exp(-Math.max(0,n)*6)});post.flashC.set('#fff3d8');
 return{scene:S,pre,over:hud(t),texts:ORT.map((k,i)=>eti(Q[k],{z:33,m:26,alto:(k=='T'||k=='X'?.72:.34)+(k=='E'?.12:0),incl:0}))}}
/* ========== encuadre de las cuatro salidas: el jugador adelante y los cinco reflectores detras ========== */
const cuadro=(x,z,o={})=>{env.uL.value.set(.66,.70,.28);shot(V(x,1.083+(o.y||0),z),4.02*(o.k??1),54,-Math.PI/2+(o.yaw??0),-.021+(o.p||0),o.r??0,o.sh??.35,o.t)};
/* ========== 2. MOTIVATION: el primero en correr y el primero en sentarse ========== */
const doblado=pose({hip:[-.10,.80,0],lean:.72,bend:.30,hp:-.75,hl:[.22,.60,.16],hrr:[.22,.60,-.16],fl:[.10,.09,.15],fr:[-.02,.09,-.15],el:[-.2,.2,.9],er:[-.2,.2,-.9]});
export const enPiso=(t,o={})=>pose({hip:[0,.15,0],lean:-.30+.03*Math.sin(t*3.2),bend:.34,hp:.10,hl:[-.36,.05,.32],hrr:[-.36,.05,-.32],fl:[.58,.09,.15],fr:[.44,.09,-.15],kl:[.2,1,.25],kr:[.2,1,-.25],el:[-1,.2,.3],er:[-1,.2,-.3],pl:-.15,pr:-.05,...o});
export function motiv(t){lugar('noche');penumbra(t);const n=(t-P(4))/PULSO,c=Q.M,x1=9.6;
 const v=K(n,[[0,-9.2,'lin'],[1.35,-1.1,'lin'],[1.9,0,'ou'],[2,0]]),x=x1+v,z=.55;const u=(v+20)/2.5;let p=mixP(F.corre(u,{lean:.34,arm:.40}),doblado,ss(1.30,1.75,n));const s1=ss(2.05,2.75,n);p=mixP(p,enPiso(t),s1);p.hip=[p.hip[0],p.hip[1]+.07*Math.sin(Math.PI*s1)*0,p.hip[2]];const an=ss(5.2,5.7,n);if(n>1.6&&n<2.6)p.bend+=.05*Math.sin(t*16);
 c.at(x,0,z,-.0);pon(c,p,t,{viento:lp(1,.15,ss(1.2,2,n)),smile:1-ss(1.2,1.6,n),pena:ss(1.3,1.8,n),brow:lp(.3,1,ss(1.3,1.8,n)),blink:n>1.7&&n<2.4?1:undefined});
 W.balones[0].set(n<1.4?V(x+.55+.12*Math.sin(u*TAU*2),RB,z-.05):V(x1+K(n,[[1.4,.0],[4.5,2.1,'ou']]),RB,z-.05-.25*ss(1.4,4,n)),rueda(n<1.4?-x:-(x1+3*ou((n-1.4)/3))));
 // DISCIPLINE pasa trotando detras, siempre al mismo paso
 const d=Q.D,dx=lp(-3.5,16,n/6);d.at(dx,0,-1.35,0);pon(d,F.corre((dx+20)/1.9,{D:1.9,lean:.14,lift:.26,arm:.26}),t);W.balones[1].set(V(dx+.55,RB,-1.40),rueda(-dx));
 const g=ss(1.05,2.4,n),g2=ss(2.5,6,n);env.uL.value.set(lp(-.75,.66,g),.72,lp(.45,.28,g));shot(V(lp(x+.22,x1+.15,g),lp(1.12,.90,g),lp(.0,.50,g)),lp(3.5,lp(3.95,3.7,g2),g),lp(32,54,g),lp(-.30,-Math.PI/2+lp(.16,-.04,g2),g),lp(.05,-.03,g),lp(-.03,.0,g),.7-.3*g,t);
 enfoca(V(lp(x,x1,g),.4,0),3.4);W.hojas.set(V(lp(x+1,x1+1.4,g),0,.3),t);W.motas.set(t,V(x1,1.5,0),.3);Object.assign(post,{bloom:.62,bt:.70,vig:.85,shutter:.55});
 const ap=t>=X.apagaM?1:0;return{scene:S,pre,over:hud(t),texts:[eti(c,{z:50,op:ap?.45:1,a:ss(-.01,.02,n)}),TX("I'LL START MONDAY.",P(5.9),P(10)-.02,t)]}}
/* ========== 3. TALENT: domina, mete un taco sin mirar y se va ========== */
export function talent(t){lugar('noche');penumbra(t);const n=(t-P(10))/PULSO,c=Q.T,x1=8.9,z=-.35;const k=(n-.5)*2;let p,b;
 if(n<3.5){const q=F.domina(k,{h:.62+(n>1.4&&n<2.6?.18:0)});p=q.p;b=V(x1,0,z).add(q.b);if(k<0)b.y=Math.max(RB,b.y)}
 // cuello, y taco de espaldas a la porteria
 const nk=ss(3.35,3.9,n);const cu=pose({hip:[-.05,.86,0],lean:.62,bend:.30,hp:-.45,hl:[-.10,1.15,.62],hrr:[-.10,1.15,-.62],fl:[.10,.09,.13],fr:[-.02,.09,-.13]}),ta=pose({hip:[.02,.88,0],lean:.18,bend:.12,hp:.05,hy:.35,hl:[.10,1.10,.55],hrr:[.05,1.10,-.55],fl:[.02,.09,.10],fr:[-.52,.62,-.10],pr:1.6,kr:[1,-.2,-.2]});
 if(n>=3.0)p=mixP(F.domina(5).p,cu,ss(3.0,3.4,n));if(n>=3.8)p=mixP(cu,pose({hip:[0,.88,0],lean:.05,fl:[.04,.09,.10],fr:[.26,.34,-.10],hl:[.05,1.1,.5],hrr:[.05,1.1,-.5]}),ss(3.8,4.15,n));if(n>=4.15)p=mixP(p,ta,inn((n-4.15)/.28));if(n>=4.6)p=mixP(ta,F.parado({hl:[-.05,1.0,.30],hrr:[-.05,1.0,-.30],hp:-.12,lean:-.05}),ss(4.6,5.1,n));
 const nuca=V(x1+.16,1.62,z);if(n>=3.0)b=K1(n,[[3.0,V(x1+.40,.42,z+.09)],[3.42,nuca],[3.8,nuca],[4.38,V(x1-.34,.52,z)]],[1.0,0,.12]);const s=(t-X.tiroT);if(s>=0)b=s<.42?F.vuelo(V(x1-.34,.52,z),V(-1.35,1.85,-1.35),s/.42,1.0):V(-1.2,Math.max(RB,1.85-4.5*Math.pow(s-.42,2)),-1.3);
 c.at(x1,0,z,0);pon(c,p,t,{smile:.8,brow:.4});W.balones[0].set(b,[t*3,0,-t*7]);W.porteria.set(V(-1.1,1.85,-1.35),s-.42,.8);
 const d=Q.D;d.at(4.6,0,1.7,Math.PI);const kd=((n*.5)%1);pon(d,F.patea(kd<.75?kd/.75:0),t);const f=(kd-.375)*2*PULSO;W.balones[1].set(f<0?V(4.18,RB,1.6):V(4.18-Math.min(f/.3,1)*5.3,RB+Math.min(f/.3,1)*.9-(f>.3?Math.min(.9,(f-.3)*4):0),1.6-.6*Math.min(f/.3,1)),[0,0,f*12]);
 const g=n/6;cuadro(x1,lp(-.05,-.25,g),{y:lp(.04,0,g),k:lp(1.08,1.0,g)*(1-.05*Math.exp(-Math.max(0,s)*5)*(s>0)),yaw:lp(-.17,.08,g),r:lp(.02,-.01,g),t});
 enfoca(V(x1-.6,.4,.3),3.8);W.hojas.set(V(x1+1.0,0,0),t);W.motas.set(t,V(x1,1.5,0),.3);Object.assign(post,{bloom:.62,bt:.70,vig:.85,shutter:.5});
 return{scene:S,pre,over:hud(t),texts:[eti(c,{z:50,op:t>=X.apagaT?.45:1}),TX("I'M ALREADY GOOD.",P(12.05),P(16)-.02,t)]}}
const K1=(t,ks,arc)=>{if(t<=ks[0][0])return ks[0][1].clone();for(let i=1;i<ks.length;i++)if(t<=ks[i][0]){const u=(t-ks[i-1][0])/(ks[i][0]-ks[i-1][0]);return F.vuelo(ks[i-1][1],ks[i][1],u,arc[i-1])}return ks.at(-1)[1].clone()};
/* ========== 4. EXCUSES: empieza a llover ========== */
export const llueve=(t,c,k=1)=>{W.lluvia.set(t,c,.55*k);W.pisoU.uMoj.value=k};
export function excusas(t){lugar('noche');penumbra(t);const n=(t-P(16))/PULSO,c=Q.X,x1=8.9;const ra=n<1?Math.exp(-n*4)*(Math.sin(n*40)>-.3?1:.4):0;llueve(t,V(x1+1,3,0),ss(0,.5,n));
 const ab=ss(.75,1.25,n),en=ss(1.9,2.4,n)*(1-ss(3.4,3.9,n)),gi=ss(3.7,4.5,n),x=x1-1.6*ss(4.0,5.5,n)*0,z=lp(.15,-1.15,ss(4.0,5.6,n));
 let p=F.respira(F.parado({hl:[.34,1.18,.34],hp:-.42,lean:-.06,hrr:[.18,1.28,-.20],er:[-.4,-1,-.4]}),t);p=mixP(p,F.parado({hl:[.06,1.02,.62],hrr:[.18,1.30,-.20],hp:.05,hr:.18,bend:.05,el:[-.1,-1,.4],er:[-.4,-1,-.4]}),en);
 if(gi>0){const cam_=F.camina((n-4)*.9,{hipH:.88,lean:.12});cam_.hrr=[.18,1.30,-.20];cam_.er=[-.4,-1,-.4];cam_.roll=.12*Math.sin((n-4)*.9*TAU);cam_.hl=[.12,.62,.16];p=mixP(p,cam_,gi)}
 c.at(x,0,z,lp(0,Math.PI/2,gi));pon(c,p,t,{brow:1,pena:.8});c.para.visible=n>.7;const w=c.world(c.wR);c.para.position.copy(w).add(V(0,-.08,0));c.para.rotation.set(-.10*gi,0,-.10+.04*Math.sin(t*2));const o=lp(.06,1,back(ab));c.para.children[1].scale.set(o,lp(1.7,1,ab),o);
 // DISCIPLINE sigue tirando bajo la lluvia
 const d=Q.D;d.at(4.6,0,1.32,Math.PI);const kd=((n*.5+.2)%1);pon(d,F.patea(kd<.75?kd/.75:0),t);const f=(kd-.375)*2*PULSO;W.balones[1].set(f<0?V(4.18,RB,1.22):V(4.18-Math.min(f/.3,1)*5.3,RB+Math.min(f/.3,1)*1.1-(f>.3?Math.min(1.1,(f-.3)*4):0),1.22-.6*Math.min(f/.3,1)),[0,0,f*12]);W.porteria.set(V(-1.0,1.2,.85),f-.3,.7);
 const g=n/5.5;cuadro(x1,lp(.0,-.12,g),{y:lp(.05,.13,ou(g)),k:lp(1.02,1.13,ou(g)),yaw:lp(.17,-.08,g),r:lp(-.02,.015,g),t});
 enfoca(V(x1-.6,.4,.3),3.8);W.hojas.set(V(x1+1,0,0),t);light(env,0,V(x1+3,4,2),'#cfe0ff',9,.9*ra);Object.assign(post,{bloom:.62,bt:.70,vig:.88,shutter:.55,flash:.42*ra});post.flashC.set('#dce8ff');
 return{scene:S,pre,over:hud(t),texts:[eti(c,{z:50,alto:lp(.33,.74,ab),op:t>=X.apagaX?.45:1}),TX("BUT IT'S RAINING.",P(17.2),P(21.5)-.02,t)]}}
/* ========== 5. EGO: solo entrena si lo graban ========== */
const POS=[F.parado({hip:[0,.945,0],lean:-.08,hl:[-.05,1.02,.40],hrr:[-.05,1.02,-.40],hp:-.10,el:[-.2,-.2,1],er:[-.2,-.2,-1],fl:[.02,.09,.20],fr:[.02,.09,-.20]}),F.parado({lean:-.10,hl:[.20,1.22,-.06],hrr:[.22,1.18,.08],hp:-.14,el:[.1,-.7,1],er:[.1,-.7,-1],fl:[.05,.09,.16],fr:[-.05,.09,-.18]}),F.parado({lean:-.06,roll:.06,hl:[.10,1.95,.34],hrr:[.0,1.0,-.38],hp:-.20,er:[-.2,-.2,-1],fl:[.10,.09,.16],fr:[-.10,.09,-.16]})];
const fla=[-10.6,-9,-7.8,8.8].map((z,i)=>glow(W.GP,[-12.2,1.55,z],2.2,'#eaf2ff',0));const fl2=[0,1,2,3].map(()=>glow(S,[0,-9,0],3.4,'#eaf2ff',0));
import {LIMPIA} from './comun.js';LIMPIA.push(()=>{fla.forEach(g=>g.material.opacity=0);fl2.forEach(g=>g.material.opacity=0)});
export function ego(t){lugar('noche');penumbra(t);const n=(t-P(21.5))/PULSO,c=Q.E,x1=8.9;llueve(t,V(x1+1,3,0),.8);
 let i=X.flash.filter(q=>t>=q-.02).length;const uf=i?t-X.flash[i-1]:9,A=POS[(Math.max(0,i-1))%3],B=POS[Math.max(0,i)%3];let p=i<6?mixP(A,B,ss(.10,.24,uf)):B;const sal=ss(4.1,4.9,n);p=F.respira(p,t,1.4);
 const yw=K(n,[[0,.0],[.62,.0],[.95,.35,'ss'],[1.2,-.30,'ss'],[2.0,-.30],[2.3,.0,'ss'],[4.0,0],[4.8,Math.PI,'ss']]);if(sal>0){const q=F.camina((n-4.4)*1.1,{lean:-.02});p=mixP(p,q,sal)}const xx=x1-1.6*cl((n-4.5)/2)*1.6;c.at(xx,0,.05,yw);pon(c,p,t,{smile:.9,brow:-.5});c.corona.rotation.y=t*.3;
 const fk=uf<.3?Math.exp(-uf*16):0;fl2.forEach((g,j)=>{const on=(i+j)%2==0;g.position.set(x1+2.55,1.1+.32*j,(j-1.5)*1.35);g.material.opacity=on?fk*.26:0});light(env,0,V(x1+3,2.0,(i%2?1:-1)*1.2),'#eef4ff',7,.60*fk);
 // DISCIPLINE, al fondo, no para
 const d=Q.D;d.at(4.6,0,1.75,Math.PI);const kd=((n*.5+.55)%1);pon(d,F.patea(kd<.75?kd/.75:0),t);const f=(kd-.375)*2*PULSO;W.balones[1].set(f<0?V(4.18,RB,1.65):V(4.18-Math.min(f/.3,1)*5.3,RB+Math.min(f/.3,1)*1.0-(f>.3?Math.min(1.0,(f-.3)*4):0),1.65-.6*Math.min(f/.3,1)),[0,0,f*12]);W.porteria.set(V(-1.0,1.1,1.05),f-.3,.7);
 const g=n/6.5;cuadro(x1,lp(.1,.0,g),{y:lp(.17,.18,g),k:lp(1.06,1.15,g)*(1-.03*fk),yaw:lp(-.16,.08,g),r:lp(.02,-.015,g),t});
 enfoca(V(x1-.6,.4,.3),3.8);W.hojas.set(V(x1+1,0,0),t);Object.assign(post,{bloom:.62,bt:.70,vig:.88,shutter:.5,flash:.13*fk});post.flashC.set('#f2f7ff');
 return{scene:S,pre,over:hud(t),texts:[eti(c,{z:50,alto:.36,op:t>=X.apagaE?.45:1,a:1-ss(5.9,6.4,n)}),TX('DID THEY FILM ME?',P(23.4),P(27.6),t),eti(Q.D,{z:34,a:ss(5.6,6.0,n)})]}}
