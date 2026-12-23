// lo que comparten todas las escenas: limpiar, poner el lugar y su luz, y atajos de actuacion
import * as M from '../motor.js';import {T,V,C,cl,lp,ss,K,noise,cam,post,Burst,TAU,light} from '../motor.js';import * as W from '../cancha.js';import {S,env,pisoU as U,foco} from '../cancha.js';import * as ES from '../estadio.js';import * as CA from '../calle.js';import * as L from '../elenco.js';import {Q,TODOS} from '../elenco.js';import * as F from '../futbol.js';
export const LZ={M:4,T:3,D:2,X:1,E:0},ZP=k=>(LZ[k]-2);          // de quien es cada reflector (izquierda a derecha: M T D X E)
export const polvo=new Burst(S,{n:200,c:'#cfe0c8',c2:'#ffffff',size:.09,life:1.0,stag:.08,grav:-1.6,add:false,src:r=>[(r()-.5)*.7,.03,(r()-.5)*.5],vel:r=>{const a=r()*TAU,k=.4+1.3*r();return[Math.cos(a)*k,.4+1.5*r(),Math.sin(a)*k]}}),
 agua=new Burst(S,{n:260,c:'#cfe4ff',c2:'#ffffff',size:.050,life:.85,stag:.05,grav:-9,add:false,trail:.045,src:r=>[(r()-.5)*1.0,.03,(r()-.5)*.6],vel:r=>{const a=r()*TAU,k=.5+2.2*r();return[Math.cos(a)*k,1.3+2.8*r(),Math.sin(a)*k]}}),
 nievB=new Burst(S,{n:260,c:'#f2f6ff',c2:'#ffffff',size:.11,life:1.2,stag:.08,grav:-3,add:false,src:r=>[(r()-.5)*1.1,.04,(r()-.5)*.7],vel:r=>{const a=r()*TAU,k=.5+1.8*r();return[Math.cos(a)*k,.8+2.2*r(),Math.sin(a)*k]}}),
 pastoB=new Burst(S,{n:110,c:'#3fa862',c2:'#7ad08c',size:.050,life:.9,stag:.03,grav:-8,add:false,src:r=>[(r()-.5)*.3,.05,(r()-.5)*.3],vel:r=>{const a=r()*TAU,k=.4+1.6*r();return[Math.cos(a)*k,1.2+2.2*r(),Math.sin(a)*k]}}),
 chispa=new Burst(S,{n:320,c:'#ffd27a',c2:'#ffffff',size:.055,life:.9,stag:.04,trail:.05,src:()=>[0,0,0],vel:r=>{const a=r()*TAU,b=r()*TAU,k=4.6*r();return[Math.cos(a)*k,Math.sin(a)*k,Math.sin(b)*k*.7]}});
const BU=[polvo,agua,nievB,pastoB,chispa];
export const estalla=(b,p,s)=>{b.m.position.copy(p);b.set(s)};
const AMB={
 noche:{amb:'#e6ecff',shade:'#6672a8',L:[-.75,.75,.45],rim:'#bcd8ff',rimD:[-.9,.35,-.3],fog:'#14204a',fn:26,ff:120,GA:'#2a3a6a',GC:'#fff0c8',Pa:'#2f9256',Pb:'#257a49',gas:1},
 oscuro:{amb:'#6f86c8',shade:'#33406e',L:[-.6,.7,-.35],rim:'#a9c6ff',rimD:[-.7,.5,-.6],fog:'#0b1330',fn:16,ff:80,GA:'#1c2b56',GC:'#fff0c8',Pa:'#2a7a55',Pb:'#226748',gas:1},
 nevada:{amb:'#eef2ff',shade:'#7a88bc',L:[-.75,.75,.45],rim:'#dcebff',rimD:[-.9,.35,-.3],fog:'#33447a',fn:12,ff:70,GA:'#33457a',GC:'#fff0d4',Pa:'#2f7a60',Pb:'#286a54',gas:1},
 estadio:{amb:'#f2f5ff',shade:'#7482b8',L:[-.45,.85,.40],rim:'#dcebff',rimD:[.8,.35,-.5],fog:'#1a2858',fn:40,ff:170,GA:'#33447c',GC:'#f6f8ff',Pa:'#36a55c',Pb:'#2a8e4e',gas:0},
 calle:{amb:'#f4cdb4',shade:'#94608a',L:[-.55,.70,.55],rim:'#ffd9a0',rimD:[-.9,.4,-.4],fog:'#e39a86',fn:30,ff:90,GA:'#8d7288',GC:'#ffd894',Pa:'#2f9256',Pb:'#257a49',gas:0}};
export const LIMPIA=[];
export function lugar(kind,o={}){const a={...AMB[kind],...o};L.apaga();W.balones.forEach(b=>b.g.visible=false);W.lluvia.m.visible=W.nieve.m.visible=W.motas.m.visible=false;BU.forEach(b=>b.m.visible=false);ES.confeti.m.visible=false;ES.tablero.visible=false;ES.tunel.visible=false;ES.banca.visible=true;for(let i=0;i<3;i++)light(env,i,V(0,-99,0),'#000',1);
 W.GP.visible=kind=='noche'||kind=='oscuro'||kind=='nevada';W.GE.visible=kind=='estadio';W.GC.visible=kind=='calle';W.campo.visible=kind!='calle';W.hojas.m.visible=kind!='calle';W.porteria.g.visible=kind!='calle';
 env.uAmb.value.set(a.amb);env.uShade.value.set(a.shade);env.uL.value.set(...a.L);env.uRim.value.set(a.rim);env.uRimD.value.set(...a.rimD);env.uFogC.value.set(a.fog);env.uFogN.value=a.fn;env.uFogF.value=a.ff;U.uGA.value.set(a.GA);U.uGC.value.set(a.GC);U.uPa.value.set(a.Pa);U.uPb.value.set(a.Pb);U.uGas.value=a.gas;U.uNie.value=a.nie||0;U.uMoj.value=a.moj||0;W.porteria.u.luz.value=a.red??1;W.porteria.set(null,-1);
 M.cam.far=400;LIMPIA.forEach(f=>f());post.lift.set('#02040a')}
// reflectores de la practica por jugador: {M:1,T:1,...}
export const refl=(k,o)=>W.reflectores(['E','X','D','T','M'].map(q=>k[q]??0),o);
export const pre=W.pre;
export const enfoca=(p,r)=>{foco.p.copy(p);foco.r=r};
// punto del mundo en las medidas del personaje (para que la mano toque algo de verdad)
export const local=(c,p)=>{c.g.updateMatrixWorld();const v=c.g.worldToLocal(p.clone());return[v.x,v.y,v.z]};
export const lejos=p=>cam.position.distanceTo(p);
export const mira=(c,q)=>Math.atan2(-(q.z-c.z),q.x-c.x);       // rumbo para que "c" mire a "q"
// un parpadeo electrico al encender (s = segundos desde el clic)
export const prende=s=>s<0?0:s<.035?.9:s<.07?.25:1+.55*Math.exp(-(s-.07)*7);
export const apagaL=s=>s<0?1:s<.04?.35:s<.08?.8:s<.12?.15:Math.max(0,.10-(s-.12)*.5);
export const rueda=(d,r=W.RB)=>[0,0,-d/r];
