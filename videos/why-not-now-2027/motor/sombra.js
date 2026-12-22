// TOMORROW: la sombra gigante con cara de telefono
import {T,V,C,TAU,glow,canvas,rng} from './motor.js';import {Char} from './personajes.js';
export const caraTex=canvas(256,400,(x,w,h)=>{x.fillStyle='#d9efff';x.beginPath();x.roundRect(6,6,w-12,h-12,42);x.fill();x.fillStyle='#8cc6ff';x.fillRect(40,70,w-80,120);x.fillStyle='#a9d5ff';for(let i=0;i<4;i++)x.fillRect(40,215+i*36,(w-80)*(i%2?.7:1),18)});
export class Sombra extends Char{
 constructor(par,env,s,n=20){super(par,env,{s,w:1.12,inkT:.02,inkC:'#02030a',col:{skin:'#0b0d18',top:'#0a0c16',top2:'#0a0c16',pant:'#070911',shoe:'#070911',sole:'#070911'}});this.disC.value.set('#ffc868');this.mTop.uniforms.uNR.value=0;
  this.face=new T.Mesh(new T.PlaneGeometry(.17,.27),new T.MeshBasicMaterial({map:caraTex,transparent:true}));this.face.rotation.y=Math.PI/2;this.face.position.set(.212,0,0);this.H.add(this.face);this.faceG=glow(this.H,[.25,0,0],1.05,'#5fa4ff',.55);
  const r=rng(5);this.hs=[];for(let i=0;i<n;i++){const q=glow(par,[0,0,0],1,'#04050d',.5,false);q.renderOrder=1;this.hs.push([q,r(),r(),r(),r()])}this.ver(false)}
 ver(v){this.g.visible=v;this.hs.forEach(h=>h[0].visible=v)}
 // brillo de la cara (k 0..1) y donde esta, para poner la luz
 cara(k){this.face.visible=k>.02;this.face.material.color.setScalar(Math.min(1,.15+k));this.faceG.material.opacity=.5*k;return this.world(this.headW.clone().add(V(.32,.02,0)))}
 humo(t,k=1,vx=0,vy=.7){this.g.updateMatrixWorld();const p=this.p,z0=this.g.scale.x/2.3;this.hs.forEach(([q,a,b,c,d],i)=>{const src=[p.ch,p.hip,this.H,p.uaL,p.uaR,p.thL,p.thR][i%7].getWorldPosition(V()),f=(t*(.42+.35*a)+b)%1;q.position.set(src.x+f*vx-(a-.5)*.45*z0,src.y+(c-.3)*.7*z0+f*vy*z0,src.z+(d-.5)*.6*z0-.12);const z=(.75+1.1*f)*(.8+a*.6)*z0;q.scale.set(z,z,1);q.material.opacity=.55*Math.sin(Math.PI*f)*k;q.visible=k>.01})}
}
export const loc=(ch,w)=>{ch.g.updateMatrixWorld();const v=ch.g.worldToLocal(w.clone());return[v.x,v.y,v.z]};
