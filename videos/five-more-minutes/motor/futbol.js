// Movimientos: correr con el balon, patear, dominar, la chilena, caer de espaldas, sentarse
import {V,cl,lp,ss,io,ou,inn,TAU,K,noise} from './motor.js';import {pose,mixP,KP,gait} from './personajes.js';
const rot=(x,y,a)=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)];
// coloca al personaje para que su cadera quede en "hip" (mundo) con el cuerpo girado th hacia atras y rumbo yaw
export function porCadera(c,p,hip,th,yaw=0){const s=c.g.scale.x,[x,y]=rot(p.hip[0]*s,p.hip[1]*s,th),z=p.hip[2]*s;c.at(hip.x-(x*Math.cos(yaw)+z*Math.sin(yaw)),hip.y-y,hip.z-(-x*Math.sin(yaw)+z*Math.cos(yaw)),yaw,th)}
export const parado=(o={})=>pose({hip:[0,.94,0],lean:.03,...o});
export const respira=(p,t,k=1)=>({...p,hip:[p.hip[0],p.hip[1]+.008*k*Math.sin(t*2.6),p.hip[2]],bend:p.bend+.02*k*Math.sin(t*2.6)});
// carrera: u ciclos. D = zancada doble
export const corre=(u,o={})=>gait(u,{D:2.5,duty:.30,lift:.34,hipH:.85,bob:.045,lean:.24,arm:.34,kick:.26,headP:-.16,armY:1.13,...o});
// patada con la derecha, k: 0 toma vuelo, .5 toca el balon, 1 termina. El balon esta en x=.42 del personaje
const PT=[[0,pose({hip:[-.10,.88,0],lean:.10,fl:[.12,.09,.12],fr:[-.52,.42,-.12],pr:1.0,pl:0,tw:-.35,ptw:.30,hl:[.32,1.20,.42],hrr:[-.30,1.00,-.40],kr:[1,-.1,-.2],hp:.10})],[.5,pose({hip:[.04,.88,0],lean:-.10,fl:[.10,.09,.12],fr:[.46,.16,-.08],pr:.7,pl:.05,tw:.22,ptw:-.25,hl:[-.10,1.25,.48],hrr:[.12,1.00,-.42],kr:[1,.3,-.1],hp:.20})],[.72,pose({hip:[.12,.92,0],lean:-.22,fl:[.08,.10,.12],fr:[.78,.82,-.02],pr:.15,pl:.25,tw:.40,ptw:-.35,hl:[-.34,1.10,.42],hrr:[.32,1.18,-.36],kr:[1,.6,0],hp:.05})],[1,pose({hip:[.20,.90,0],lean:.02,fl:[.10,.09,.12],fr:[.48,.32,-.08],pr:.1,tw:.15,hl:[-.10,1.0,.40],hrr:[.15,1.05,-.38],hp:-.08})]];
export const patea=k=>KP(cl(k),PT,ss.bind(null,0,1));
// dominar: n = pulsos (un toque por pulso, alternando pie). Devuelve pose y balon (relativo al personaje)
export function domina(n,o={}){const k=Math.floor(n),f=n-k,d=((k%2)+2)%2,h=o.h??.75;const y=.42+h*4*f*(1-f);const toca=q=>Math.max(0,1-Math.abs(q)*3.4);const pl=toca(d==0?f:1-f)*(1),pr=toca(d==1?f:1-f);const P=pose({hip:[-.05,.92,0],lean:-.05+.05*Math.sin(n*Math.PI),bend:.12,hp:.45,fl:[.10+.26*pl,.09+.22*pl,.10],fr:[.10+.26*pr,.09+.22*pr,-.10],pl:-.25*pl,pr:-.25*pr,hl:[.05,1.12,.52+.05*Math.sin(n*3)],hrr:[.05,1.12,-.52-.05*Math.sin(n*3)],el:[-.4,-.5,.6],er:[-.4,-.5,-.6]});return{p:P,b:V(.40,y,(d?-1:1)*lp(.09,-.09,f))}}
/* ---------- la chilena ----------
 s = segundos respecto al contacto (0 = le pega). El personaje mira hacia +x (de espaldas a la porteria) y patea hacia -x.
 Devuelve pose, giro y altura/posicion de la cadera relativas al punto de despegue */
const loc=(p,dx,dy,z,th)=>{const[x,y]=rot(dx,dy,-th);return[p.hip[0]+x,p.hip[1]+y,z]};
export const ALTO_CONTACTO=2.34;     // altura del balon cuando le pega (con salto = 1)
export function chilena(s,o={}){const sal=o.salto??1,T0=-.40,Tc=.46;               // despega y cae
 const th=K(s,[[-.75,0,'lin'],[-.42,.30,'ss'],[-.18,1.10,'lin'],[0,1.72,'lin'],[.22,1.88,'ss'],[Tc,1.60,'ss'],[Tc+.2,1.57,'ss']]);
 const hy=s<T0?K(s,[[-.8,.94],[-.52,.70,'ss'],[T0,.96,'in']]):s<Tc?(()=>{const u=(s-T0)/(Tc-T0),a=lp(.96,.17,u);return a+lp(0,1,sal)*4*u*(1-u)*.98})():K(s,[[Tc,.17],[Tc+.10,.24,'ou'],[Tc+.22,.165,'in']]);
 const hx=K(s,[[-.8,0,'lin'],[T0,-.12,'lin'],[0,-.42,'lin'],[Tc,-.78,'lin'],[Tc+.3,-.82,'ou']]);
 const p=pose({hip:[0,.945,0],lean:K(s,[[-.8,.10],[-.5,.22],[-.2,-.10],[0,.12],[Tc,.10],[Tc+.3,-.02]]),bend:K(s,[[-.8,.1],[-.2,-.05],[0,.22],[Tc,.18],[Tc+.3,.0]]),hp:K(s,[[-.8,-.5],[-.3,-.25],[0,.45],[.3,.6],[Tc+.05,.35],[Tc+.3,.12]]),kl:[1,.2,.1],kr:[1,.2,-.1]});
 // piernas, en direcciones del mundo respecto a la cadera: R = la que pega, L = la que sube primero
 const R=K(s,[[-.8,[-.05,-.85]],[T0-.02,[.12,-.86],'ss'],[-.22,[.55,-.40],'lin'],[-.10,[.62,.18],'lin'],[-.035,[.36,.68],'lin'],[0,[.02,.84],'lin'],[.05,[-.38,.72],'lin'],[.14,[-.62,.38],'ou'],[.30,[-.10,.62],'ss'],[Tc,[.40,.42],'ss'],[Tc+.22,[.72,-.02],'ss']]);
 const L=K(s,[[-.8,[.12,-.85]],[T0,[.30,-.62],'ss'],[-.24,[.52,.22],'lin'],[-.12,[.34,.62],'ss'],[0,[.60,.28],'ss'],[.14,[.74,.02],'ss'],[.30,[.66,.20],'ss'],[Tc,[.62,.28],'ss'],[Tc+.22,[.70,-.05],'ss']]);
 p.fr=loc(p,R[0],R[1],-.09,th);p.fl=loc(p,L[0],L[1],.10,th);
 if(s<T0){const y0=.09-hy;p.fr=loc(p,-.10-hx,y0,-.09,th);const u=ss(-.52,T0,s);p.fl=loc(p,lp(.12-hx,.30,u),lp(y0,-.62,u),.10,th)}
 p.pr=K(s,[[-.4,0],[-.2,.9],[-.03,.5],[.03,.2],[.3,.4],[Tc+.2,.1]]);p.pl=K(s,[[-.4,.2],[-.2,.5],[.3,.4],[Tc+.2,.1]]);
 // brazos: abiertos para equilibrarse, y al suelo para caer
 const br=K(s,[[-.8,[.05,.80,.30]],[-.52,[-.38,1.02,.34],'ss'],[T0,[.10,1.60,.46],'ss'],[-.15,[.02,1.62,.56],'ss'],[0,[-.12,1.38,.62],'ss'],[.25,[-.34,1.20,.60],'ss'],[Tc,[-.30,1.12,.62],'ss'],[Tc+.25,[-.12,1.20,.66],'ss']]);p.hl=br;p.hrr=[br[0],br[1]-.05,-br[2]];p.el=[-.5,-.2,.9];p.er=[-.5,-.2,-.9];
 return{p,th,hx,hy}}
export function ponChilena(c,s,x0,z,yaw=0,o={}){const q=chilena(s,o),k=c.g.scale.x,d=q.hx*k;porCadera(c,q.p,V(x0+d*Math.cos(yaw),q.hy*k,z-d*Math.sin(yaw)),q.th,yaw);return q.p}
// tirado boca arriba: cadera en (x, z), cabeza hacia -x
export const tirado=(t,o={})=>pose({hip:[0,.945,0],lean:-.02,bend:.02+.02*Math.sin(t*2.2),hp:.10,fl:[-.02,.12,.17],fr:[.22,.32,-.13],pl:.2,pr:.35,kl:[1,.1,.2],kr:[1,.1,-.1],hl:[-.12,1.20,.66],hrr:[-.12,1.15,-.66],el:[-.4,-.1,1],er:[-.4,-.1,-1],...o});
export const TH0=Math.PI/2;
export function acuesta(c,p,x,z,yaw=0,dy=0){porCadera(c,p,V(x,.165*c.g.scale.x+dy,z),TH0,yaw)}
// sentado en una banca de altura h
export const sentado=(t,o={})=>pose({hip:[-.10,.50,0],lean:.16+.02*Math.sin(t*1.9),bend:.16,hp:.1,fl:[.34,.09,.13],fr:[.34,.09,-.13],kl:[.5,1,.1],kr:[.5,1,-.1],hl:[.22,.66,.12],hrr:[.22,.66,-.12],...o});
// caminar tranquilo
export const camina=(u,o={})=>gait(u,{D:1.25,duty:.56,lift:.10,hipH:.90,bob:.02,lean:.06,arm:.18,kick:.06,headP:0,armY:.86,...o});
// tiro parabolico de a hacia b con altura h
export const vuelo=(a,b,k,h)=>a.clone().lerp(b,k).add(V(0,4*h*k*(1-k),0));
