// lagrimas: gota con contorno y brillo, el rastro mojado que deja en la cara y la salpicadura al caer
import {T,V,lp,mat,inkMat,mesh,cam,rng} from './motor.js';import {cone,orient} from './personajes.js';
// perfil de gota: redonda abajo y punta arriba (radio 1, punta en y=2.08)
export const gotaG=(()=>{const p=[];for(let i=0;i<=10;i++){const a=lp(-Math.PI/2,.45,i/10);p.push(new T.Vector2(Math.max(0,Math.cos(a)),Math.sin(a)))}for(const q of[[.75,.80],[.54,1.18],[.32,1.55],[.13,1.88],[0,2.08]])p.push(new T.Vector2(...q));return new T.LatheGeometry(p,24)})();
export class Lagrima{
 constructor(par,env,r=.0145){this.r=r;this.m=mesh(gotaG,mat(env,'#b4e2ff',{glow:.8}),inkMat(env,.0036,{c:'#20305c'}),par);this.br=mesh(new T.SphereGeometry(.27,12,10),mat(env,'#ffffff',{glow:1}),null,this.m);this.br.scale.y=1.5;
  const mt=mat(env,'#c4e4ff',{glow:.7});this.tr=Array.from({length:10},()=>mesh(cone(.0031,.0031,1,8),mt,null,par));
  const R=rng(11);this.sp=Array.from({length:7},(_,i)=>{const a=i/7*Math.PI*2+R()*.5,v=.22+R()*.22;return[mesh(new T.SphereGeometry(.0068,10,8),mat(env,'#cdeaff',{glow:.9}),null,par),V(Math.cos(a)*v,.55+R()*.45,Math.sin(a)*v)]});this.ver(false)}
 ver(v){this.m.visible=v;if(!v){this.tr.forEach(o=>o.visible=false);this.sp.forEach(([o])=>o.visible=false)}}
 // p centro, up hacia donde apunta la punta, k tamano, e estirada. Llamar despues de mover la camara
 pon(p,up,k=1,e=1){this.m.visible=k>.03;if(!this.m.visible)return;const c=cam.position.clone().sub(p).normalize(),y=up.clone().normalize(),x=y.clone().cross(c).normalize(),z=x.clone().cross(y).normalize();this.m.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z));this.m.position.copy(p);const s=this.r*k,w=s/Math.sqrt(e);this.m.scale.set(w,s*e,w);this.br.position.set(-.36,.16,.86)}
 // pts: puntos de la cara por donde ya paso; g grosor 0..1 (se seca)
 rastro(pts,g=1){this.tr.forEach((o,i)=>{const a=pts[i],b=pts[i+1];o.visible=!!b&&g>.03;if(o.visible){orient(o,a,b);o.scale.set(g,Math.max(1e-4,a.distanceTo(b)),g)}})}
 salpica(p,u,D=.30){this.sp.forEach(([o,v])=>{o.visible=u>0&&u<D;if(o.visible){o.position.set(p.x+v.x*u,p.y+v.y*u-4.9*u*u,p.z+v.z*u);o.scale.setScalar(1.15-.85*u/D)}})}
}
