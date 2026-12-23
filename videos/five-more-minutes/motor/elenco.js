// El equipo: cinco jugadores, cada uno con su nombre en la espalda; el velador, la mama, el niño y el resto de la gente
import * as M from './motor.js';import {T,V,C,cl,lp,ss,TAU,mat,inkMat,mesh,glow,Ribbon,canvas,cam,H} from './motor.js';
import {Char,pose,cone,orient,L as LL} from './personajes.js';import {S,env,sombrea} from './cancha.js';import {sobre} from './textos.js';
const sk='#f6f0df',m=(c,o)=>mat(env,c,o),ik=(t=.013)=>inkMat(env,t);
export const TODOS=['M','T','X','E','D'],NOM={M:'MOTIVATION',T:'TALENT',X:'EXCUSES',E:'EGO',D:'DISCIPLINE'},NUM={M:'11',T:'10',X:'5',E:'9',D:'12'};
export const COL={M:'#ff7a2e',T:'#b07bff',X:'#ffd23a',E:'#ff4b4b',D:'#4f9dff'};
export const TAG={M:{c:'#ffc79a',gl:'rgba(255,120,40,.95)'},T:{c:'#dcc4ff',gl:'rgba(160,100,255,.95)'},X:{c:'#ffeaa0',gl:'rgba(240,190,30,.95)'},E:{c:'#ffb0a6',gl:'rgba(255,60,50,.95)'},D:{c:'#a9d2ff',gl:'rgba(60,140,255,.95)'}};
const espalda=(n,k,c='#ffffff',b='rgba(8,12,30,.55)')=>canvas(1024,640,(x,w,h)=>{x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';let z=150;x.font=`900 ${z}px Inter`;while(x.measureText(n).width>w*.93){z-=4;x.font=`900 ${z}px Inter`}x.strokeStyle=b;x.lineWidth=z*.18;x.strokeText(n,w/2,110);x.fillStyle=c;x.fillText(n,w/2,110);x.font='900 420px Inter';x.lineWidth=44;x.strokeText(k,w/2,410);x.fillText(k,w/2,410)});
// uniforme de futbol encima del muñeco: short, piernas, medias, tachones, nombre
export function uniforme(c,o){const w=c.o.w||1,P=c.p;c.mSock=c.M(o.media);c.mShort=c.M(o.corto);for(const k of['L','R']){P['th'+k].material=c.mSkin;P['sh'+k].material=c.mSock;const s=mesh(new T.CylinderGeometry(.122*w,.103*w,.25,26,1,true),c.M(o.corto,{side:T.DoubleSide}),c.ink,P['th'+k]);s.material=c.mShort;c.mShort.side=T.DoubleSide;s.position.y=.095;const d=mesh(new T.CylinderGeometry(.082*w,.080*w,.035,22),c.M(o.borde||'#ffffff'),null,P['sh'+k]);d.position.y=.055;(c.bordes||=[]).push(d);
  for(const[a,b]of[[.13,.03],[.13,-.03],[-.05,.03],[-.05,-.03]]){const t=mesh(new T.CylinderGeometry(.014,.010,.035,8),c.mSole,null,P['ft'+k]);t.position.set(a,-.098,b)}}
 P.pel.material=c.mShort;
 if(o.nombre){const g=new T.CylinderGeometry(.187*w,.176*w,.245,30,1,true,-Math.PI/2-1.02,2.04),t=espalda(o.nombre,o.num,o.letra);c.dorso=new T.Mesh(g,c.M('#ffffff',{map:t,tr:true}));c.dorso.position.y=.082;P.ch.add(c.dorso)}
 // franja en el pecho
 return c}
export function viste(c,a,b,corto,media,borde='#ffffff'){c.setTop(a,b);c.mShort.uniforms.uColor.value.set(corto);c.mSock.uniforms.uColor.value.set(media);c.bordes.forEach(d=>d.material.uniforms.uColor.value.set(borde))}
// mano abierta de cinco dedos (se pega a la muñeca)
export function dedos(c,k){const h=c.p['h'+k],g=new T.Group();h.add(g);const pm=mesh(new T.SphereGeometry(.056,20,16),c.mSkin,c.ink,g);pm.scale.set(1.08,1.05,.55);pm.position.y=.048;const F=[];[[-.044,.085,.060,.30],[-.016,.100,.074,.09],[.015,.099,.070,-.10],[.043,.084,.056,-.32]].forEach(([x,y,l,a])=>{const f=mesh(cone(.0185,.0165,l,14),c.mSkin,c.ink,g);f.position.set(x,y,0);f.rotation.z=a;F.push(f)});const th=mesh(cone(.0195,.0175,.052,14),c.mSkin,c.ink,g);th.position.set(.050,.030,0);th.rotation.z=-1.02;F.push(th);g.visible=false;const base=h.children.filter(q=>q!==g);
 return{g,F,ver(on,ry=0){g.visible=on;base[0].visible=base[1].visible=!on;g.rotation.y=ry}}}
const cinta=(c,y,col,h=.05,rz=.1)=>{const g=mesh(new T.CylinderGeometry(.196,.202,h,32,1,true),m(col,{side:T.DoubleSide}),ik(.010),c.H);g.position.y=y;g.rotation.z=rz;return g};
export const gorro=(c,a='#1f3f78',b='#2f62b0')=>{const g=new T.Group();c.H.add(g);const hc=new T.SphereGeometry(.216,36,16,0,TAU,0,1.32);mesh(hc,m(a),ik(),g).position.set(-.004,.018,0);const v=mesh(new T.CylinderGeometry(.214,.216,.07,34,1,true),m(b,{side:T.DoubleSide}),ik(.010),g);v.position.y=.082;v.rotation.z=.05;const p=mesh(new T.SphereGeometry(.045,16,12),m('#dfe9ff'),ik(.009),g);p.position.set(-.03,.245,0);return g};
const nuevo=(o)=>new Char(S,env,{eyes:1,sleeve:0,...o,col:{skin:sk,...o.col}});
export const Q={};
Q.M=uniforme(nuevo({col:{top:'#ff6a24',top2:'#d94c12',pant:'#2b2438',shoe:'#ffb02e',sole:'#fff2dc'}}),{corto:'#2f2740',media:'#ff8a3c',nombre:NOM.M,num:NUM.M});
Q.T=uniforme(nuevo({col:{top:'#7d52c9',top2:'#5e3aa0',pant:'#2b2a45',shoe:'#e8dcff',sole:'#ffffff'}}),{corto:'#2b2a4c',media:'#9b74e6',nombre:NOM.T,num:NUM.T});
Q.X=uniforme(nuevo({s:.98,w:1.06,col:{top:'#e0b020',top2:'#a87e10',pant:'#3a3322',shoe:'#8a8f9c',sole:'#d9dbe2'}}),{corto:'#3a3426',media:'#e8c44a',nombre:NOM.X,num:NUM.X});
Q.E=uniforme(nuevo({s:1.08,w:1.12,col:{top:'#c02434',top2:'#f0b63a',pant:'#2a1a26',shoe:'#ffc93c',sole:'#fff0c8'}}),{corto:'#2a1826',media:'#d83a44',nombre:NOM.E,num:NUM.E});
Q.D=uniforme(nuevo({s:1.0,w:1.02,col:{top:'#2f62b0',top2:'#234a8a',pant:'#1d2740',shoe:'#20263c',sole:'#c9ccd2'}}),{corto:'#1c2743',media:'#3a72c8',nombre:NOM.D,num:NUM.D});
for(const k of TODOS){const c=Q[k];c.id=k;c.nom=NOM[k];c.mano={L:dedos(c,'L'),R:dedos(c,'R')}}
// MOTIVATION: vincha con puntas al viento
{const c=Q.M;cinta(c,.085,'#fff4e6',.065);const rm=m('#fff4e6',{side:T.DoubleSide});c.puntas=[new Ribbon(c.g,rm),new Ribbon(c.g,rm)]}
// TALENT: audifonos
{const c=Q.T,h=c.aud=new T.Group();c.H.add(h);const b=mesh(new T.TorusGeometry(.222,.020,8,30,Math.PI),m('#f2ecff'),ik(.010),h);b.rotation.y=Math.PI/2;b.position.y=.02;for(const z of[-1,1]){const p=mesh(new T.CylinderGeometry(.078,.078,.055,22),m('#c9a6ff'),ik(.010),h);p.rotation.x=Math.PI/2;p.position.set(0,-.01,z*.215);const d=mesh(new T.CylinderGeometry(.05,.05,.02,18),m('#7d52c9'),null,h);d.rotation.x=Math.PI/2;d.position.set(0,-.01,z*.248)}}
// EXCUSES: vendas en la cabeza y en la rodilla (no le duele nada)
{const c=Q.X;const v=cinta(c,.075,'#fffaf0',.085,-.16);const cu=mesh(new T.BoxGeometry(.012,.05,.075),m('#ff9c8a'),ik(.006),c.H);cu.position.set(.182,-.075,.075);cu.rotation.set(.7,-.42,0);const ro=mesh(new T.CylinderGeometry(.096,.094,.13,24),m('#fffaf0'),ik(.009),c.p.thR);ro.position.y=.40;
 // paraguas
 const g=c.para=new T.Group();S.add(g);const palo=mesh(cone(.013,.013,1.05,10),m('#5a4630'),ik(.007),g);const pts=[];for(let i=0;i<=12;i++){const a=i/12*1.18;pts.push(new T.Vector2(.78*Math.sin(a),.78*Math.cos(a)*.62))}const lg=new T.LatheGeometry(pts,8);lg.computeVertexNormals();const te=mesh(lg,m('#ffd23a',{side:T.DoubleSide}),ik(.014),g);te.position.y=.60;const pu=mesh(new T.ConeGeometry(.02,.10,10),m('#5a4630'),ik(.007),g);pu.position.y=1.13;g.visible=false}
// EGO: corona, brazalete de capitan
{const c=Q.E,cr=c.corona=new T.Group();c.H.add(cr);const an=mesh(new T.CylinderGeometry(.170,.162,.085,30,1,true),m('#ffc93c',{side:T.DoubleSide}),ik(.010),cr);for(let i=0;i<7;i++){const a=i/7*TAU,p=mesh(new T.ConeGeometry(.05,.12,4),m('#ffc93c'),ik(.009),cr);p.position.set(Math.cos(a)*.168,.085,Math.sin(a)*.168);const b=mesh(new T.SphereGeometry(.019,10,8),m(i%2?'#ff5a5a':'#fff3cf',{glow:.3}),null,cr);b.position.set(Math.cos(a)*.170,.150,Math.sin(a)*.170)}cr.position.set(-.015,.185,0);cr.rotation.z=.10;const br=mesh(new T.CylinderGeometry(.080,.077,.075,22),m('#ffd23a'),ik(.008),c.p.uaL);br.position.y=.12}
// DISCIPLINE: el gorro azul que usa desde niño y una cinta en el tobillo
{const c=Q.D;c.gorro=gorro(c);for(const k of['L','R']){const t=mesh(new T.CylinderGeometry(.074,.072,.05,20),m('#e9eefb'),null,c.p['sh'+k]);t.position.y=.27}}
/* ---------- los demas ---------- */
export const DON=(()=>{const c=nuevo({s:.99,w:1.1,sleeve:1,boots:1,col:{top:'#6b7a5a',top2:'#4e5c42',pant:'#3c4660',shoe:'#5a4230',sole:'#2c221c'}});c.id='V';c.mano={L:dedos(c,'L'),R:dedos(c,'R')};
 const g=new T.Group();c.H.add(g);const hc=new T.SphereGeometry(.214,36,16,0,TAU,0,1.22);mesh(hc,m('#46506e'),ik(),g).position.set(-.012,.040,0);const v=mesh(new T.CylinderGeometry(.135,.135,.018,28),m('#39425e'),ik(.010),g);v.scale.set(1.0,1,.98);v.position.set(.130,.142,0);v.rotation.z=.10;g.rotation.z=.10;
 // bigote blanco pegado a la cara, cejas blancas y patillas
 for(const z of[-1,1]){const b=mesh(new T.SphereGeometry(.05,20,14),m('#f7f8fc'),ik(.007),c.H);b.scale.set(.42,.44,1.12);b.position.set(.176,-.062,z*.046);b.rotation.set(z*.42,-z*.26,0);const p=mesh(new T.SphereGeometry(.036,12,10),m('#e9ecf2'),ik(.008),c.H);p.position.set(-.01,-.005,z*.192);p.scale.set(1.1,1.5,.5)}
 // llaves
 const ll=c.llaves=new T.Group();c.p.pel.add(ll);ll.position.set(.04,.0,.16);const ar=mesh(new T.TorusGeometry(.035,.007,8,18),m('#d9c27a'),ik(.005),ll);for(let i=0;i<3;i++){const k=mesh(new T.BoxGeometry(.018,.085,.008),m(i%2?'#d9c27a':'#c9d2e6'),ik(.005),ll);k.position.set((i-1)*.02,-.07,.0);k.rotation.z=(i-1)*.25}
 // chaleco
 return c})();
export const NINO=(()=>{const c=uniforme(nuevo({s:.62,inkT:.0165,col:{top:'#6fa3e0',top2:'#4f7fc0',pant:'#7a5a3a',shoe:'#c9763a',sole:'#f2e4c8'}}),{corto:'#7a5a3a',media:'#f3eddc',borde:'#f3eddc'});c.id='N';c.gorro=gorro(c);c.gorro.scale.setScalar(1.10);c.gorro.position.y=.012;c.mano={L:dedos(c,'L'),R:dedos(c,'R')};const pa=mesh(new T.BoxGeometry(.012,.08,.09),m('#e0b86a'),ik(.006),c.p.ch);pa.position.set(.168,.03,.05);return c})();
export const MAMA=(()=>{const c=nuevo({s:.95,sleeve:1,bun:1,hair:'#4a2f2a',skirt:'#b5566a',apron:'#fff1d6',col:{top:'#d98a6a',top2:'#b86a4e',pant:'#8a4a5a'}});c.id='A';return c})();
export const PROFE=(()=>{const c=nuevo({s:1.04,w:1.14,sleeve:1,col:{top:'#2c3350',top2:'#e9b83a',pant:'#20263c',shoe:'#f2f4fa',sole:'#c9ccd2'}});c.id='C';const hc=new T.SphereGeometry(.214,36,16,0,TAU,0,1.25);mesh(hc,m('#2c3350'),ik(),c.H).position.set(-.004,.024,0);const v=mesh(new T.CylinderGeometry(.14,.14,.018,28),m('#e9b83a'),ik(.010),c.H);v.position.set(.15,.09,0);v.rotation.z=-.12;return c})();
export const ARBI=(()=>{const c=uniforme(nuevo({col:{top:'#20242f',top2:'#0f121a',pant:'#14161e',shoe:'#14161e',sole:'#c9ccd2'}}),{corto:'#14161e',media:'#20242f',borde:'#ffd23a'});c.id='R';const f=mesh(new T.CylinderGeometry(.171,.166,.05,28),m('#ffd23a'),null,c.p.ch);f.position.y=.12;f.scale.z=1.0;return c})();
export const RIV=Array.from({length:4},(_,i)=>{const c=uniforme(nuevo({s:1.05,w:1.08,col:{skin:'#c9c6d6',top:'#2a1f33',top2:'#1a1322',pant:'#1a1322',shoe:'#e04a5a',sole:'#f2f2f6'}}),{corto:'#1a1322',media:'#4a2f52',borde:'#e04a5a',nombre:' ',num:['4','6','3','8'][i],letra:'#e04a5a'});c.id='r'+i;return c});
export const ARQ=(()=>{const c=uniforme(nuevo({s:1.12,w:1.12,sleeve:1,col:{skin:'#c9c6d6',top:'#5a2a5a',top2:'#e04a5a',pant:'#1a1322',shoe:'#1a1322',sole:'#f2f2f6'}}),{corto:'#1a1322',media:'#5a2a5a',borde:'#e04a5a'});c.id='q';for(const k of['L','R']){const g=mesh(new T.SphereGeometry(.082,18,14),m('#ff6a7a'),ik(.010),c.p['h'+k]);g.position.y=.045;g.scale.set(.9,1.2,.75)}return c})();
export const GENTE=[...TODOS.map(k=>Q[k]),DON,NINO,MAMA,PROFE,ARBI,ARQ,...RIV];
GENTE.forEach(c=>sombrea(c.g));sombrea(Q.X.para);
export function vive(c,t,o={}){const w=o.viento??.5;if(c.puntas){const h=c.H,b=V(-.20,.09,0).applyEuler(h.rotation).add(h.position);c.puntas.forEach((r,i)=>r.set(k=>{const q=Math.sin(t*(7+w*5)+i*1.7-k*5)*.05*k*(1+w);return[b.x-(.34+.08*i)*k*lp(.4,1,w),b.y+q-(.5-.45*w)*.3*k+.03*i,b.z+(i?-.05:.05)*(1+k)+q*.6]},k=>.055*(1-.3*k)))}if(c.llaves)c.llaves.rotation.z=.25*Math.sin(t*6)*w}
export function apaga(){GENTE.forEach(c=>{c.g.visible=false;c.mano?.L.ver(false);c.mano?.R.ver(false)});Q.X.para.visible=false;Q.D.gorro.visible=true;Q.T.aud.visible=true}
const cara0={M:{brow:.3,smile:1},T:{brow:.4,smile:.6},X:{brow:.8,pena:.6,smile:0},E:{brow:-.8,smile:.7},D:{brow:-.7,smile:0},V:{brow:.4,pena:.4},N:{brow:.4,smile:1},A:{brow:.4,smile:.8},C:{brow:-.7},R:{brow:-.3},q:{brow:-1}};
export function pon(c,p,t,o={}){c.g.visible=true;c.set(p,{eyes:1,cat:1,blink:(t*.8+c.id.charCodeAt(0)*.37)%2.7<.09?1:0,t,...(cara0[c.id]||{brow:-.9}),...o});vive(c,t,{viento:o.viento});return c}
export const eti=(c,o={})=>{const r=sobre(c,c.nom,{z:44,alto:c.id=='E'?.47:c.id=='D'?.36:.33,incl:.25,...TAG[c.id],...o}),v=r.at.clone().project(cam),py=(-v.y*.5+.5)*H+(r.dy||0);return{...r,a:r.a*(o.libre?1:ss(330,400,py))*(1-ss(1640,1720,py))*(Math.abs(v.x)<1.05||o.libre?1:0)*(v.z<1?1:0)}};
