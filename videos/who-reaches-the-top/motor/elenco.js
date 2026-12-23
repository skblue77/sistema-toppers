// Los cinco. La misma persona con cinco voces: cambia lo que llevan puesto y como trepan
import * as M from './motor.js';import {T,V,C,cl,lp,ss,io,ou,TAU,mat,inkMat,mesh,glow,Ribbon,noise,rng,cam,H} from './motor.js';
import {Char,pose,mixP,cone,orient} from './personajes.js';import {S,env,Soga,Haz,mancha} from './pared.js';import {sobre} from './textos.js';
export const XR=-.27,ZL={M:-1.7,T:-.85,E:0,F:.85,D:1.7};   // cuerda y carriles
export const COL={M:'#ff7a2e',T:'#b07bff',E:'#ff4b4b',D:'#4f9dff',F:'#ffe2a0'},NOM={M:'MOTIVATION',T:'TALENT',E:'EGO',D:'DISCIPLINE',F:'FAITH'};
const TAG={M:{c:'#ffc79a',gl:'rgba(255,120,40,.95)'},T:{c:'#dcc4ff',gl:'rgba(160,100,255,.95)'},E:{c:'#ffb0a6',gl:'rgba(255,60,50,.95)'},D:{c:'#a9d2ff',gl:'rgba(60,140,255,.95)'},F:{c:'#fff3cf',gl:'rgba(255,200,90,.95)'}};
const sk='#f6f0df',m=(e,c,o)=>mat(e,c,o);
// kt = grosor del contorno (1 = tamaño normal; en miniatura mucho menos)
export function hazElenco(par,e,kt=1){
 const q={};const ik=(t=.013)=>inkMat(e,t*kt),iT=.0165*kt;
 q.M=new Char(par,e,{inkT:iT,eyes:1,shadow:1,sleeve:0,col:{skin:sk,top:'#ff6a24',top2:'#d94c12',pant:'#3a2f3f',shoe:'#ffb02e',sole:'#fff2dc'}});
 q.T=new Char(par,e,{inkT:iT,eyes:1,shadow:1,col:{skin:sk,top:'#7d52c9',top2:'#5e3aa0',pant:'#2b2a45',shoe:'#d9d3ea',sole:'#ffffff'}});
 q.E=new Char(par,e,{inkT:iT,eyes:1,shadow:1,s:1.1,w:1.16,col:{skin:sk,top:'#a81e2c',top2:'#f0b63a',pant:'#2a1a26',shoe:'#f0b63a',sole:'#fff0c8'}});
 q.D=new Char(par,e,{inkT:iT,eyes:1,shadow:1,s:1.02,w:1.05,boots:1,col:{skin:sk,top:'#2f62b0',top2:'#234a8a',pant:'#262d40',shoe:'#6b4a33',sole:'#33261f'}});
 q.F=new Char(par,e,{inkT:iT,eyes:1,shadow:1,s:.9,hoodie:1,snk:0,col:{skin:sk,top:'#c9bfa6',top2:'#a89c82',pant:'#5a5648',shoe:'#8a7a60',sole:'#d9cfb8'}});
 const cinta=(c,y=.07,col='#1c2233',h=.05)=>{const g=mesh(new T.CylinderGeometry(.196,.202,h,32,1,true),m(e,col,{side:T.DoubleSide}),ik(.010),c.H);g.position.y=y;g.rotation.z=.10;return g};
 for(const k in q){const c=q[k];c.id=k;c.nom=NOM[k];
  // faro en la frente
  if(k!='E'&&k!='T')cinta(c,.085,k=='M'?'#e8f0ff':'#1c2233',k=='M'?.065:.042);const f=c.faro=new T.Group();c.H.add(f);f.position.set(.192,k=='E'?.12:.10,0);f.rotation.z=.10;const cj=mesh(new T.CylinderGeometry(.036,.044,.05,16),m(e,'#2a3044'),ik(.008),f);cj.rotation.z=-Math.PI/2;c.foco=new T.Mesh(new T.CircleGeometry(.034,18),new T.MeshBasicMaterial({color:C('#fff6da')}));c.foco.rotation.y=Math.PI/2;c.foco.position.x=.027;f.add(c.foco);c.fg=glow(f,[.05,0,0],.62,'#ffe2a6',.8);c.lz=1}
 // MOTIVATION: vincha con puntas al viento
 {const c=q.M,rm=m(e,'#e8f0ff',{side:T.DoubleSide});c.puntas=[new Ribbon(c.g,rm),new Ribbon(c.g,rm)]}
 // TALENT: audifonos grandes
 {const h=q.T.H,b=mesh(new T.TorusGeometry(.222,.020,8,30,Math.PI),m(e,'#f2ecff'),ik(.010),h);b.rotation.y=Math.PI/2;b.position.y=.02;for(const z of[-1,1]){const p=mesh(new T.CylinderGeometry(.078,.078,.055,22),m(e,'#c9a6ff'),ik(.010),h);p.rotation.x=Math.PI/2;p.position.set(0,-.01,z*.215);const d=mesh(new T.CylinderGeometry(.05,.05,.02,18),m(e,'#7d52c9'),null,h);d.rotation.x=Math.PI/2;d.position.set(0,-.01,z*.248)}}
 // EGO: corona y capa
 {const c=q.E,cr=c.corona=new T.Group();c.H.add(cr);const au=m(e,'#ffc93c'),au2=m(e,'#e09a1c',{side:T.DoubleSide});const an=mesh(new T.CylinderGeometry(.170,.162,.085,30,1,true),m(e,'#ffc93c',{side:T.DoubleSide}),ik(.010),cr);an.position.y=.0;for(let i=0;i<7;i++){const a=i/7*TAU,p=mesh(new T.ConeGeometry(.05,.12,4),au,ik(.009),cr);p.position.set(Math.cos(a)*.168,.085,Math.sin(a)*.168);const b=mesh(new T.SphereGeometry(.019,10,8),m(e,i%2?'#ff5a5a':'#fff3cf',{glow:.3}),null,cr);b.position.set(Math.cos(a)*.170,.150,Math.sin(a)*.170)}cr.add(c.faro);c.faro.position.set(.168,.0,0);c.faro.rotation.z=0;c.faro.scale.setScalar(.8);cr.position.set(-.015,.185,0);cr.rotation.z=.10;c.corona0=[cr.position.clone(),cr.rotation.clone()];
  const n=14,w=7,g=new T.BufferGeometry();c.capaP=new Float32Array(n*w*3);g.setAttribute('position',new T.BufferAttribute(c.capaP,3));g.setAttribute('normal',new T.BufferAttribute(new Float32Array(n*w*3),3));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(n*w*2),2));const ix=[];for(let i=0;i<n-1;i++)for(let j=0;j<w-1;j++){const a=i*w+j;ix.push(a,a+1,a+w,a+1,a+w+1,a+w)}g.setIndex(ix);c.capa=new T.Mesh(g,m(e,'#c8202f',{side:T.DoubleSide}));c.capa.frustumCulled=false;c.g.add(c.capa);const ti=inkMat(e,.017*kt);ti.side=T.BackSide;c.capaK=new T.Mesh(g,ti);const t2=inkMat(e,-.017*kt);t2.side=T.FrontSide;c.capaK2=new T.Mesh(g,t2);c.capaK.frustumCulled=c.capaK2.frustumCulled=false;c.g.add(c.capaK);c.g.add(c.capaK2);c.capaN=[n,w]}
 // DISCIPLINE: gorro y mochila
 {const c=q.D,hc=new T.SphereGeometry(.216,36,16,0,TAU,0,1.32);mesh(hc,m(e,'#1f3f78'),ik(),c.H).position.set(-.004,.018,0);const v=mesh(new T.CylinderGeometry(.214,.216,.07,34,1,true),m(e,'#2f62b0',{side:T.DoubleSide}),ik(.010),c.H);v.position.y=.082;v.rotation.z=.05;const b=new T.Group();c.p.ch.add(b);const mo=mesh(new T.CapsuleGeometry(.135,.17,6,18),m(e,'#e0a04a'),ik(),b);mo.scale.set(.78,1,1.08);mo.position.set(-.225,.05,0);const ta=mesh(new T.CapsuleGeometry(.05,.20,5,14),m(e,'#5b7a4a'),ik(.011),b);ta.rotation.x=Math.PI/2;ta.position.set(-.235,.235,0);for(const z of[-1,1]){const s=mesh(new T.TorusGeometry(.155,.016,6,18,Math.PI*1.1),m(e,'#8a5a24'),null,b);s.position.set(-.03,.06,z*.105);s.rotation.z=-Math.PI/2-.15}}
 // FAITH: cruz de madera al cuello, remiendo
 {const c=q.F,g=c.cruz=new T.Group();c.p.ch.add(g);const w=m(e,'#8a5a30'),a=mesh(new T.BoxGeometry(.018,.105,.026),w,ik(.007),g),b=mesh(new T.BoxGeometry(.018,.026,.072),w,ik(.007),g);b.position.y=.018;g.position.set(.178,.055,0);g.rotation.z=.05;for(const z of[-1,1]){const s=mesh(cone(.006,.006,.17,8),m(e,'#4a3018'),null,c.p.ch);orient(s,V(.175,.105,z*.005),V(.10,.245,z*.075))}
  const p=mesh(new T.BoxGeometry(.012,.09,.10),m(e,'#8c95a8'),ik(.006),c.p.ch);p.position.set(-.166,.09,-.02);p.rotation.set(.2,0,.06)}
 for(const k in q){const c=q[k];c.capaSet&&0}
 return q}
export const Q=hazElenco(S,env),TODOS=['M','T','E','F','D'];
export const cuerdas={};for(const k of TODOS)cuerdas[k]=new Soga(S,C(COL[k]).lerp(C('#ffffff'),.18));
export const haces={},manchas={};for(const k of TODOS){haces[k]=new Haz(S,'#ffe6b4',.55);manchas[k]=mancha('#ffe2a6',.5)}
/* ---------- trepar por la cuerda: una mano por pulso, el cuerpo sube despues de cada agarre ---------- */
// u en pasos. Devuelve la pose; ch.sube = altura ganada (unidades del personaje)
export function trepa(u,o={}){const H=o.H??.27,R=o.R??1.83,Fh=o.F??.70,rx=.22,wx=o.wx??.45,n=Math.floor(u),f=u-n,by=k=>H*k;
 const eb=ss(.20,.95,f),y=H*(n+eb),k=((n%2)+2)%2;
 const mh=ss(.02,.46,f),mano=side=>{const mv=side==k;if(mv){const y0=by(n-2)+R,y1=by(n)+R;return[rx-.10*Math.sin(Math.PI*mh),lp(y0,y1,mh)-y,(side?-1:1)*(.035+.07*Math.sin(Math.PI*mh))]}return[rx,by(n-1)+R-y,(side?-1:1)*.035]};
 const mf=ss(.30,.86,f),pie=side=>{const mv=side!=k;const z=(side?-1:1)*.125;if(mv){const y0=by(n-2)+Fh,y1=by(n)+Fh;return[wx-.095-.15*Math.sin(Math.PI*mf),lp(y0,y1,mf)-y,z]}return[wx-.095,by(n-1)+Fh-y,z]};
 const c=(k?-1:1)*Math.sin(Math.PI*cl(f*1.15)),tir=Math.sin(Math.PI*eb);
 const p=pose({hip:[-.07-.03*tir,.90,.02*c],lean:(o.lean??-.03)+.05*tir,bend:.10,tw:.20*c,ptw:-.12*c,hp:o.hp??-.34,hl:mano(0),hrr:mano(1),fl:pie(0),fr:pie(1),pl:-1.0,pr:-1.0,kl:[.35,1,.42],kr:[.35,1,-.42],el:[-.55,-1,.55],er:[-.55,-1,-.55]});
 return{p,y}}
// lo pone en su carril: y = altura del piso del personaje
export function carril(c,y,o={}){const s=c.g.scale.x;c.g.visible=true;c.at((o.x??XR)-.22*s,y,o.z??ZL[c.id],o.yaw||0,o.rz||0,o.rx||0)}
export const wxDe=c=>(.24+.22*c.g.scale.x)/c.g.scale.x;
// detalles que se mueven solos: vincha, capa, faro
export function vive(c,t,o={}){const w=o.viento??.6;
 if(c.puntas){const h=c.H,b=V(-.20,.09,0).applyEuler(h.rotation).add(h.position);c.puntas.forEach((r,i)=>r.set(k=>{const q=Math.sin(t*(7+w*5)+i*1.7-k*5)*.05*k*(1+w);return[b.x-(.34+.08*i)*k*lp(.4,1,w),b.y+q-(.5-.45*w)*.3*k+.03*i,b.z+(i?-.05:.05)*(1+k)+q*.6]},k=>.055*(1-.3*k)))}
 if(c.capa){const[n,W]=c.capaN,P=c.capaP,ch=c.p.ch,a=o.capa??0;ch.updateMatrix();const q=ch.quaternion,p0=ch.position;for(let i=0;i<n;i++)for(let j=0;j<W;j++){const k=i/(n-1),l=(j/(W-1)-.5)*2;const s=V(-.175-.02*(1-l*l),.215-.01*l*l,l*.17).applyQuaternion(q).add(p0);const on=Math.sin(t*(4+4*w)-k*5.5+l*1.3)*(.03+.09*w)*k,al=lp(1.0,1.75,k);const I=(i*W+j)*3;P[I]=s.x-k*(.16+.62*w+a*.5)*.95-on*.6;P[I+1]=s.y-k*(.98-.42*w-a*.9)+on*.55;P[I+2]=s.z*al+on*.7}
  const g=c.capa.geometry;g.attributes.position.needsUpdate=true;g.computeVertexNormals()}
 const lz=(o.lz??1);c.lz=lz;c.foco.material.color.set('#3a3a44').lerp(C('#fff6da'),lz);c.fg.material.opacity=.85*lz;c.fg.visible=lz>.02}
export const faroW=c=>{c.g.updateMatrixWorld(true);return c.foco.getWorldPosition(V())};
export function alumbra(c,k=1,o={}){const id=c.id,a=faroW(c),d=V(1,0,0).applyQuaternion(c.H.getWorldQuaternion(c.H.quaternion.clone())).add(V(0,o.up??.55,0)).normalize();const h=haces[id],w=manchas[id];h.set(a,d,o.L??2.3,o.w??1.25,k);w.visible=k>.02;if(w.visible){const q=d.x>.1?Math.min(2.6,(-.03-a.x)/d.x):2;w.position.set(-.13,a.y+d.y*q+.25,a.z+d.z*q);w.scale.set(1.5,2.3,1);w.material.opacity=.42*k}}
export function apagaTodo(){for(const k of TODOS){Q[k].g.visible=false;Q[k].g.rotation.set(0,0,0);Q[k].sh.visible=false;cuerdas[k].ver(false);haces[k].m.visible=false;manchas[k].visible=false}const e=Q.E;e.corona.visible=true;e.corona.position.copy(e.corona0[0]);e.corona.rotation.copy(e.corona0[1])}
// cuerda tensa de y0 a y1 que abajo cuelga suelta
export function tensa(k,ym,t,o={}){const z=o.z??ZL[k],up=o.arriba??14,dn=o.abajo??9,x=o.x??XR;cuerdas[k].set(q=>{const y=lp(ym-dn,ym+up,q),s=cl((ym+.6-y)/dn);return[x+.03*s*Math.sin(y*1.7+t*2.1)-.10*s*(1-Math.cos(s*3))-.02*s,y,z+.05*s*Math.sin(y*1.3+t*1.6)]})}
export const eti=(c,o={})=>{const r=sobre(c,c.nom,{z:44,alto:c.id=='E'?.47:.33,incl:.25,...TAG[c.id],...o}),v=r.at.clone().project(cam),py=(-v.y*.5+.5)*H+(r.dy||0);return{...r,a:r.a*(o.libre?1:ss(296,372,py))*(1-ss(1640,1720,py))*(Math.abs(v.x)<1.05||o.libre?1:0)}};
export {TAG};
