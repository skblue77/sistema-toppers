// Textos en pantalla. Tres voces, tres letras:
//  tag  = etiqueta pegada a la cabeza (DEPRESSION, TOMORROW, MOM, DAY 1...), se inclina con ella y puede romperse en polvo
//  luz  = la voz de Dios, dorada
//  resto= lo que dicen los personajes
import {W,H,cl,lp,ss,ou,noise,rng,cam,TAU} from './motor.js';
const F={tag:z=>`800 ${z}px Etiqueta`,luz:z=>`700 ${z}px Luz`,voz:(z,w)=>`${w||800} ${z}px Inter`};
export const cargaFuentes=()=>Promise.all([F.tag(40),F.luz(60),F.voz(46,700),F.voz(46,800),F.voz(46,500),'700 60px Nota','700 40px Etiqueta2'].map(f=>document.fonts.load(f,'AÉ1?')));
function lugar(o){let x,y;if(o.at){const v=o.at.clone().project(cam);x=(v.x*.5+.5)*W;y=(-v.y*.5+.5)*H}else{x=o.x??W/2;y=o.y}return[x+(o.dx||0),y+(o.dy||0)]}
const puntosC=new Map();   // pixeles de cada letra, para deshacerla en polvo
function puntos(ch,f,z){const key=ch+f;if(puntosC.has(key))return puntosC.get(key);const n=Math.ceil(z*1.5),c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d',{willReadFrequently:true});g.font=f;g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(ch,n/2,n/2);const d=g.getImageData(0,0,n,n).data,P=[];const s=Math.max(2,Math.round(z/15));for(let y=0;y<n;y+=s)for(let x=0;x<n;x+=s)if(d[(y*n+x)*4+3]>120)P.push([x-n/2,y-n/2]);puntosC.set(key,P);return P}
const dot=(()=>{const c=document.createElement('canvas');c.width=c.height=32;return c})();{const g=dot.getContext('2d'),r=g.createRadialGradient(16,16,0,16,16,16);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.25,'rgba(255,240,200,.95)');r.addColorStop(.55,'rgba(255,196,96,.35)');r.addColorStop(1,'rgba(255,170,60,0)');g.fillStyle=r;g.fillRect(0,0,32,32)}
export const cajas=[];     // donde quedo cada texto (para la revision automatica)
function etiqueta(x,k,o,t){const z=o.z||42,f=F.tag(z),n=o.s.length,ls=z*(o.ls??.17),a0=cl(o.a)*(o.op??1);x.save();x.scale(k,k);x.font=f;x.textAlign='center';x.textBaseline='middle';const cw=x.measureText('M').width+ls,w=cw*n-ls,m=o.m??54;let[px,py]=lugar(o);px=cl(px,w/2+m,W-w/2-m);py=cl(py,150,1560);
 cajas.push({s:o.s,a:a0*(1-ss(0,.25,o.brk||0)),x0:px-w/2,x1:px+w/2,y0:py-z*.55,y1:py+z*.55,k:'tag'});x.translate(px,py);x.rotate(o.rot||0);const pop=o.pop??1;x.scale(pop,pop);const b=o.brk||0,c=o.c||'#f2f5ff',gl=o.gl||'rgba(176,206,255,.85)';
 const L=[];for(let i=0;i<n;i++){if(o.s[i]==' ')continue;let ox=0,oy=0,r=0,a=a0;const jt=(o.jit||0)*(b?1-ss(.2,.8,b):1);if(jt){ox=noise(t*19,i*3.7)*jt;oy=noise(t*23,i*5.1+2)*jt;r=noise(t*17,i*2.3)*jt*.018}const bi=b?cl(b*1.75-(i/n)*.75):0;if(bi){a*=1-ss(.02,.42,bi);oy-=12*bi*bi}L.push([o.s[i],(i-(n-1)/2)*cw+ox,oy,r,a,bi,i])}
 const pasa=(fn)=>{for(const[ch,lx,ly,r,a]of L){if(a<.01)continue;x.save();x.translate(lx,ly);if(r)x.rotate(r);x.globalAlpha=a;fn(ch);x.restore()}};
 x.lineJoin='round';x.shadowColor='rgba(3,5,12,.8)';x.shadowBlur=z*.42*k;x.strokeStyle=o.st||'rgba(7,9,17,.78)';x.lineWidth=z*.2;pasa(ch=>x.strokeText(ch,0,0));x.shadowColor=gl;x.shadowBlur=z*.62*k;x.fillStyle=c;pasa(ch=>x.fillText(ch,0,0));x.shadowBlur=z*.2*k;pasa(ch=>x.fillText(ch,0,0));
 if(b>0){x.shadowColor='transparent';x.globalCompositeOperation='lighter';for(const[ch,lx,,,,bi,i]of L){if(bi<=0)continue;const P=puntos(ch,f,z),r=rng(i*31+7);for(const[a,c2]of P){const d=r()*.34,v=r(),u=r(),q=cl((bi-d)/.66);if(q<=0||q>=1)continue;const e=1-Math.pow(1-q,1.8),dx=(u-.35)*z*2.6*e+noise(t*1.8+u*9,v*30)*z*.5*q,dy=-(z*(.7+2.9*v)*e)+noise(t*2.1+v*7,u*30)*z*.35*q;const s=z*(.10+.13*u)*(1-.45*q)*(1.3+.6*Math.sin(t*18+u*40));x.globalAlpha=a0*Math.min(1,q*9)*Math.pow(1-q,1.15);x.drawImage(dot,lx+a+dx-s,c2+dy-s,2*s,2*s)}}}
 x.restore()}
function frase(x,k,o,t){const luz=o.luz,z=o.z||(luz?74:54),f=luz?F.luz(z):F.voz(z,o.w),ln=o.s.split('\n'),lh=z*(o.lh||1.2);x.save();x.scale(k,k);x.font=f;x.letterSpacing=(o.ls??(luz?z*.05:z*.035))+'px';x.textAlign='center';x.textBaseline='alphabetic';const mw=Math.max(...ln.map(l=>x.measureText(l).width));let[px,py]=lugar(o);const m=o.m??56;px=cl(px,mw/2+m,W-mw/2-m);py=cl(py,150,1560);const a=cl(o.a),rise=(1-ou(a))*(luz?0:14);x.globalAlpha=a*(o.op??1);x.lineJoin='round';
 cajas.push({s:o.s.replace('\n',' '),a:a*(o.op??1),x0:px-mw/2,x1:px+mw/2,y0:py-(ln.length-1)*lh-z*.78,y1:py+z*.12,k:luz?'luz':'voz'});
 if(o.rot||o.pop){x.translate(px,py);x.rotate(o.rot||0);x.scale(o.pop||1,o.pop||1);x.translate(-px,-py)}
 const Y=i=>py+rise+(i-(ln.length-1))*lh;
 if(luz){const g=x.createLinearGradient(0,Y(0)-z,0,Y(ln.length-1)+z*.1);g.addColorStop(0,o.claro?'#ffffff':'#fffef4');g.addColorStop(.45,o.claro?'#fff8e2':'#ffe9b4');g.addColorStop(1,o.claro?'#ffdf97':'#ffc560');ln.forEach((l,i)=>{x.shadowColor='rgba(60,26,4,.75)';x.shadowBlur=z*.3*k;x.strokeStyle=o.st||'rgba(70,34,8,.72)';x.lineWidth=z*(o.bor||.12);x.strokeText(l,px,Y(i));x.shadowColor='rgba(255,186,72,.95)';x.shadowBlur=z*.62*k;x.fillStyle=g;x.fillText(l,px,Y(i));x.shadowBlur=z*.24*k;x.fillText(l,px,Y(i))})}
 else ln.forEach((l,i)=>{x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=16*k;x.strokeStyle=o.st||'rgba(6,8,13,.92)';x.lineWidth=z*.19;x.strokeText(l,px,Y(i));x.shadowColor=o.gl||'transparent';x.shadowBlur=(o.gl?z*.5:0)*k;x.fillStyle=o.c||'#f7f4ea';x.fillText(l,px,Y(i))});x.restore()}
export function pinta(x,k,L,t){cajas.length=0;for(const o of L){if(!(o.a>.01)&&!(o.brk>0))continue;(o.tag?etiqueta:frase)(x,k,o,t)}}
// etiqueta sobre la cabeza de un personaje; se inclina con el (suavizado) y sube con su escala
export function sobre(ch,s,o={}){ch.g.updateMatrixWorld();const p=ch.world(ch.headW.clone()),q=ch.H.getWorldQuaternion(ch.H.quaternion.clone()),up=p.clone().set(0,1,0).applyQuaternion(q),sc=ch.g.scale.x;const a=p.clone().project(cam),b=p.clone().addScaledVector(up,.3*sc).project(cam);let r=Math.atan2((b.x-a.x)*W,(b.y-a.y)*H);r=cl(r*(o.incl??.42),-.3,.3);const mix=p.clone().addScaledVector(p.clone().set(0,1,0).lerp(up,o.sigue??.35).normalize(),(o.alto??.3)*sc);return{tag:1,s,at:mix,rot:r,dy:-(o.z||42)*.62,a:1,...o}}
// etiquetas fijas de los personajes
export const DEP=(ch,o={})=>sobre(ch,'DEPRESSION',{z:44,jit:.8,...o});
export const TOM=(ch,o={})=>sobre(ch,'TOMORROW',{z:52,c:'#a6d0ff',gl:'rgba(70,140,255,.95)',alto:.27,...o});
export const FAM=(ch,s,o={})=>sobre(ch,s,{z:44,c:'#fff1d6',gl:'rgba(255,190,110,.8)',alto:.31,incl:.25,...o});
export const DIA=(ch,s,o={})=>sobre(ch,s,{z:50,c:'#fff6e2',gl:'rgba(255,150,50,.95)',st:'rgba(60,24,6,.78)',alto:.3,incl:.3,...o});
// visible entre a y b, con entrada y salida suaves
export const dur=(t,a,b,i=.2,f=.2)=>Math.min(ss(a,a+i,t),1-ss(b-f,b,t));
