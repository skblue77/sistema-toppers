// Lo que comparten todas las escenas de pista: carros, cabina, agua y la forma de moverlos y filmarlos
import * as M from '../motor.js';import {T,V,C,cl,lp,ss,io,ou,noise,cam,post,light,glow,TAU,canvas,flat,Burst,rng} from '../motor.js';
import {Auto,Futuro,YO,RIV} from '../autos.js';import * as P from '../pista.js';import {Cabina} from '../cabina.js';import {Rocio,Lluvia,Salpica,Chispas} from '../agua.js';import {Cabeza} from '../piloto.js';import {sobre} from '../textos.js';
export const {S,G,env}=P;
export const A=new Auto(G,env,YO),Z=new Futuro(G,env),R={};for(const k in RIV)R[k]=new Auto(G,env,RIV[k]);
export const Ca=new Cabina(A,env),Ro=new Rocio(S,1100),Ll=new Lluvia(S),Sa=new Salpica(S),Ch=new Chispas(S);
export const CK=new Cabeza(A.b,env,{tinta:.0075});CK.g.scale.setScalar(.80);CK.g.position.set(-.10,.845,0);CK.g.visible=false;
const TODOS=[A,Z,...Object.values(R)];let NS=0;
// deja todo apagado y pone el clima (0 tormenta .. 1 sol)
// cosas que solo salen en una escena: base() las esconde y la escena las prende
export const OCULTA=[];
let KC=0;export function base(t,k=0,o={}){KC=k;for(const q of OCULTA)q.visible=false;Ll.u.tau.value=.016;Ll.set(t,0,V());Sa.set(t,V(),0);P.lado.izq=P.lado.der=true;P.lado.lejos=300;cam.near=.1;Ca.usa(false);CK.g.visible=false;for(const c of TODOS)c.ver(false);for(let i=0;i<3;i++)light(env,i,V(0,-99,0),'#000',1,0);Ro.ini();Ch.ini();NS=0;P.luz5(0);P.malla(1);P.publico(Math.floor(t/.3875));Object.assign(post,{bloom:.5,bt:.85,vig:.35,ca:.4,grain:.018,shutter:.6,...o});const l=lp(1.14,1.02,k);post.tint.setRGB(l,l,l*1.01)}
// f(t)->[s,o,giro extra] ; pone el carro con su rumbo, sus llantas, su cabeceo y su rocio
export const est=(f,t)=>{const q=f(t),e=.016,b=f(t+e),a=f(t-e),v=(b[0]-a[0])/(2*e),vo=(b[1]-a[1])/(2*e);return{s:q[0],o:q[1],d:q[2]||0,v,vo,p:P.pos(q[0],q[1]),h:P.rumbo(q[0])-Math.atan2(vo,Math.max(12,Math.abs(v)))}};
export function pon(c,f,t,o={}){const e=est(f,t),e2=est(f,t+.05),e1=est(f,t-.05),ac=(e2.v-e1.v)/.1,k=P.curvaEn(e.s),al=e.v*e.v*k+(e2.vo-e1.vo)/.1;c.ver(true);const vb=Math.min(1,Math.abs(e.v)/60);
 const cab=cl(ac*.0006,-.016,.016)+noise(t*31,c.id||1)*.0022*vb,rol=cl(-al*.0007,-.03,.03)+noise(t*27,(c.id||1)+4)*.0016*vb;
 c.set(e.p,e.h+e.d,{giro:o.giro??e.s,giroD:o.giroD,dir:-(k*3.6*2.4+(e2.vo-e1.vo)*.010)+(o.dir||0),cab,rol,alto:noise(t*23,(c.id||1)+9)*.004*vb+(o.alto||0),mira:o.mira,ladea:o.ladea,agacha:o.agacha,luz:o.luz??((t*7|0)%2?1:.45),cara:o.cara});c.e=e;
 if(o.roc!==0)Ro.carro(tt=>{const q=est(f,tt),ch=o.chorro?o.chorro(tt):0;if(ch>.02)return{p:q.p,h:q.h+q.d,hv:q.h+q.d+Math.PI,v:ch};return{p:q.p,h:q.h+q.d*(o.rocd??0),hv:q.h,v:Math.abs(q.v)}},t,{sem:NS++,k:o.roc??1,n:o.rn,g:o.rg,cerca:o.cerca,vk:o.vk,rojo:c==Z?0:(o.rojo??.6),vida:o.vida});return e}
TODOS.forEach((c,i)=>c.id=i+1);
// camara libre: p y m vectores del mundo
export function toma(p,m,fov=50,o={}){const t=o.t||0,s=o.sh||0;cam.near=o.near||.1;cam.fov=fov;cam.position.copy(p);if(s){cam.position.x+=noise(t*11,1)*.02*s;cam.position.y+=noise(t*13,2)*.025*s;cam.position.z+=noise(t*9,3)*.02*s}cam.up.set(0,1,0);cam.lookAt(m);if(s){cam.rotateX(noise(t*12,5)*.0045*s);cam.rotateY(noise(t*10,6)*.0045*s)}cam.rotateZ((o.r||0)+noise(t*8,7)*.004*s);cam.updateProjectionMatrix();cam.updateMatrixWorld()}
export const ps=(s,o,y=0)=>P.pos(s,o,y);
// punto relativo a un carro (sin su cabeceo): x adelante, y arriba, z derecha
export const rel=(c,x,y,z)=>{const h=c.e.h,p=c.e.p;return V(p.x+Math.cos(h)*x+Math.sin(h)*z,y,p.z-Math.sin(h)*x+Math.cos(h)*z)};
export const cierra=(o={})=>{Ro.fin(o.roc||'#aebce8');Ch.fin();const cb=o.cab;return{scene:S,refl:P.refl,pre:(R,O)=>{P.clima(KC,o.clima);P.tam(R,O);if(cb&&Ca.g.visible)Ca.pre(R,S);o.pre&&o.pre(R,O)},texts:o.texts||[],over:o.over}};
// etiqueta que flota sobre un carro
export const TG={YOU:{c:'#fff6e2',gl:'rgba(255,140,40,.95)',st:'rgba(60,24,6,.78)'},'TOO LATE':{c:'#c4ebff',gl:'rgba(60,150,255,.95)',st:'rgba(4,14,34,.85)'},FEAR:{c:'#ead7ff',gl:'rgba(160,90,240,.95)'},DOUBT:{c:'#d8fff6',gl:'rgba(90,200,190,.9)'},PRESSURE:{c:'#ffdcd4',gl:'rgba(255,70,60,.95)'},MOM:{c:'#fff1d6',gl:'rgba(255,190,110,.8)'},DAD:{c:'#fff1d6',gl:'rgba(255,190,110,.8)'},SON:{c:'#fff1d6',gl:'rgba(255,190,110,.8)'}};
export const tagC=(c,s,o={})=>{const p=c.mundo(o.x??-.3,(c==Z?1.32:1.28)+(o.sube||0),0);const f=p.clone().sub(cam.position),n=V();cam.getWorldDirection(n);const z=o.z||58,dd=f.dot(n),nx=dd>.5?Math.abs(p.clone().project(cam).x):9,vis=ss(1.6,3.4,dd)*(1-ss(.98,1.22,nx));return{tag:1,s,at:p,dy:-z*.7,...TG[s],...o,z,a:(o.a??1)*vis}};
export const marcha=v=>{const k=Math.max(0,v*3.6),g=cl(Math.floor(k/42)+1,1,8);return{m:String(g),rpm:g==8?cl(.80+(k-294)/300,.8,.96):.42+.55*((k/42)%1),kmh:Math.round(k)}};
// estallido azul del rival, y chispas
export const ondaA=(()=>{const g=new T.Mesh(new T.RingGeometry(.82,1,64),new T.MeshBasicMaterial({color:C('#8fd8ff'),transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));S.add(g);OCULTA.push(g);return g})();
