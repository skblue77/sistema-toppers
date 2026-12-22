import * as T from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
const W=1080,H=1920,V=(x,y,z)=>new T.Vector3(x,y,z);
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);document.body.append(R.domElement);
const S=new T.Scene();S.background=new T.Color('#05070d');S.fog=new T.Fog('#070b16',7,16);
const cam=new T.PerspectiveCamera(30,W/H,.1,60);
const M=(c,o={})=>new T.MeshBasicMaterial({color:c,...o});
const INK=M('#07080c',{side:T.BackSide});
function cv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
function add(g,m,p,r){const o=new T.Mesh(g,m);p&&o.position.copy(p);r&&o.rotation.set(...r);S.add(o);return o}
// caja y extremidad con contorno de tinta (casco invertido)
function box(w,h,d,c,p,k=.016){const o=add(new T.BoxGeometry(w,h,d),Array.isArray(c)?c.map(x=>M(x)):M(c),p);if(k)o.add(new T.Mesh(new T.BoxGeometry(w+2*k,h+2*k,d+2*k),INK));return o}
function limb(a,b,r,c,k=.017){const l=a.distanceTo(b),m=a.clone().add(b).multiplyScalar(.5),q=new T.Quaternion().setFromUnitVectors(V(0,1,0),b.clone().sub(a).normalize());
 for(const[rr,mt]of[[r,M(c)],[r+k,INK]]){const o=add(new T.CapsuleGeometry(rr,l,10,28),mt,m);o.quaternion.copy(q)}}
function glow(p,s,c,o=1){const t=cv(256,256,(x)=>{const g=x.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.42)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,256,256)});
 const q=new T.Sprite(new T.SpriteMaterial({map:t,color:c,opacity:o,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));q.position.copy(p);q.scale.set(s,s,1);S.add(q);return q}
// paredes con luz pintada
const wall=(lx,ly,c1,c2,extra)=>cv(1024,768,(x,w,h)=>{x.fillStyle=c2;x.fillRect(0,0,w,h);const g=x.createRadialGradient(lx*w,ly*h,10,lx*w,ly*h,w*.55);g.addColorStop(0,c1);g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,w,h);extra&&extra(x,w,h)});
add(new T.PlaneGeometry(9,5.2),new T.MeshBasicMaterial({map:wall(.55,.62,'#33486f','#101728')}),V(-1,2.6,-1.7));
add(new T.PlaneGeometry(8,5.2),new T.MeshBasicMaterial({map:wall(.55,.75,'#5d4a3a','#0f1524')}),V(3.5,2.6,2.3),[0,-Math.PI/2,0]);
add(new T.PlaneGeometry(9,8),new T.MeshBasicMaterial({map:cv(1024,1024,(x,w)=>{for(let i=0;i<14;i++){x.fillStyle=i%2?'#121a2b':'#151e31';x.fillRect(0,i*w/14,w,w/14);x.fillStyle='#0a0f1b';x.fillRect(0,i*w/14,w,3)}const g=x.createRadialGradient(620,500,20,620,500,420);g.addColorStop(0,'rgba(88,128,205,.5)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,w,w)})}),V(-1,0,2.3),[-Math.PI/2,0,0]);
// ventana con ciudad, fuegos de anio nuevo
add(new T.PlaneGeometry(1.5,1.7),new T.MeshBasicMaterial({map:cv(600,680,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0c1836');g.addColorStop(1,'#41598f');x.fillStyle=g;x.fillRect(0,0,w,h);let s=7;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<16;i++){const bh=130+r()*230,bx=i*40-10;x.fillStyle='#0a1122';x.fillRect(bx,h-bh,46,bh);for(let k=0;k<12;k++)if(r()>.5){x.fillStyle=r()>.4?'#ffcf7a':'#7fa4d8';x.fillRect(bx+6+(k%3)*12,h-bh+12+(k/3|0)*24,6,9)}}
 for(const[cx,cy,c]of[[170,150,'#ffd27a'],[430,210,'#8fd0ff']])for(let i=0;i<26;i++){const a=i/26*6.283,l=60+r()*30;x.strokeStyle=c;x.lineWidth=3;x.beginPath();x.moveTo(cx+Math.cos(a)*22,cy+Math.sin(a)*22);x.lineTo(cx+Math.cos(a)*l,cy+Math.sin(a)*l);x.stroke()}})}),V(-.55,2.35,-1.68));
for(const[w,h,x,y]of[[1.62,.07,-.55,3.22],[1.62,.07,-.55,1.48],[.07,1.75,-1.32,2.35],[.07,1.75,.22,2.35],[.045,1.7,-.55,2.35],[1.5,.045,-.55,2.4]])box(w,h,.06,'#26314a',V(x,y,-1.64),.012);
// calendario
add(new T.PlaneGeometry(.62,.8),new T.MeshBasicMaterial({map:cv(310,400,(x,w,h)=>{x.fillStyle='#c9cfdd';x.fillRect(0,0,w,h);x.fillStyle='#b8433b';x.fillRect(0,0,w,95);x.fillStyle='#fff';x.textAlign='center';x.font='800 60px Inter';x.fillText('DEC',w/2,70);x.fillStyle='#1b2030';x.font='800 190px Inter';x.fillText('31',w/2,290);x.font='700 46px Inter';x.fillText('2026',w/2,365)})}),V(.98,2.62,-1.67));
// cama
box(2.7,.34,1.5,['#25304a','#1a2338','#33415f','#151c2e','#212b43','#1a2338'],V(-1.55,.3,0));
box(2.66,.2,1.46,['#5b6e97','#33415f','#6f84b0','#222c44','#4a5c85','#33415f'],V(-1.55,.57,0));
box(.5,.2,.9,['#8fa1c6','#6d7fa6','#a5b5d6','#4b5a7c','#8294ba','#6d7fa6'],V(-2.55,.78,0));box(.1,1.25,1.6,'#141b2d',V(-2.95,.62,0));
// pesas con polvo, olvidadas
for(const z of[1.05]){limb(V(.95,.13,z),V(1.45,.13,z),.022,'#5b647a',.012);for(const x of[.93,1.03,1.38,1.48]){const o=add(new T.CylinderGeometry(.13,.13,.07,32),M('#2a3245'),V(x,.14,z),[0,0,Math.PI/2]);o.add(new T.Mesh(new T.CylinderGeometry(.148,.148,.1,32),INK))}}
// puerta entreabierta: la luz que espera
add(new T.PlaneGeometry(1.15,2.35),new T.MeshBasicMaterial({map:cv(200,400,(x,w,h)=>{const g=x.createLinearGradient(0,0,w,0);g.addColorStop(0,'#fff3cf');g.addColorStop(1,'#ffc46b');x.fillStyle=g;x.fillRect(0,0,w,h)})}),V(3.47,1.18,.1),[0,-Math.PI/2,0]);
{const d=box(.06,2.35,.98,'#2a3247',V(3.36,1.18,.36));d.rotation.y=.18}
for(const[h,w,y,z]of[[2.5,.1,1.25,-.53],[2.5,.1,1.25,.73],[.1,1.36,2.42,.1]])box(.1,h,w,'#3b4460',V(3.45,y,z),.012);
{const t=cv(512,256,(x,w,h)=>{const g=x.createLinearGradient(w,0,0,0);g.addColorStop(0,'rgba(255,205,120,.75)');g.addColorStop(1,'rgba(255,190,90,0)');x.fillStyle=g;x.beginPath();x.moveTo(w,100);x.lineTo(w,150);x.lineTo(0,250);x.lineTo(0,10);x.fill()});add(new T.PlaneGeometry(3.4,1.5),new T.MeshBasicMaterial({map:t,transparent:true,blending:T.AdditiveBlending,depthWrite:false}),V(1.75,.012,-.25),[-Math.PI/2,0,0])}
glow(V(3.2,1.3,-.35),3.2,'#ffb85e',.5);
// personaje
const SK='#ebe6d6',HO='#59647d',PA='#232a3b',hip=V(-.32,.8,0),ch=V(-.16,1.36,0),nk=V(-.05,1.5,0),hd=V(.12,1.71,0);
for(const s of[-1,1]){const z=.13*s;limb(hip.clone().setZ(z),V(.24,.8,z*1.25),.1,PA);limb(V(.24,.8,z*1.25),V(.2,.2,z*1.25),.082,PA);limb(V(.18,.09,z*1.25),V(.36,.075,z*1.25),.066,SK);
 const sh=V(-.1,1.4,.2*s),el=V(-.02,1.04,.25*s),ha=V(.34,1.13,.06*s);limb(sh,el,.071,HO);limb(el,ha,.062,HO);limb(ha,V(.39,1.15,.05*s),.05,SK)}
limb(hip,ch,.165,HO);limb(V(-.2,1.44,-.09),V(-.2,1.44,.09),.085,'#4a5469');limb(nk,hd,.06,SK);
add(new T.SphereGeometry(.2,48,32),M(SK),hd);add(new T.SphereGeometry(.218,48,32),INK,hd);
const ph=box(.02,.24,.13,['#1a1f2c','#cfe6ff','#1a1f2c','#1a1f2c','#1a1f2c','#1a1f2c'],V(.45,1.25,0),.01);ph.rotation.z=.45;
glow(V(.36,1.33,0),1.5,'#6fa8ff',.55);
// texto anclado en 3D
const tag=new T.Sprite(new T.SpriteMaterial({depthTest:false,transparent:true,map:cv(1200,150,(x)=>{x.font='700 74px Inter';x.letterSpacing='5px';x.textAlign='center';x.lineWidth=12;x.lineJoin='round';x.strokeStyle='rgba(5,7,12,.9)';x.strokeText("I'LL START TOMORROW",600,100);x.fillStyle='#e9e6da';x.fillText("I'LL START TOMORROW",600,100)})}));tag.scale.set(1.35,.169,1);tag.position.set(.12,2.1,0);S.add(tag);
// polvo + silla desenfocada en primer plano
{let s=3;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<60;i++)glow(V(-2+r()*5,r()*3.2,-1.2+r()*4),.02+r()*.035,'#a9c2f5',.5)}
const fg=new T.Sprite(new T.SpriteMaterial({depthTest:false,transparent:true,map:cv(512,256,(x)=>{x.filter='blur(16px)';x.fillStyle='#03050a';x.fillRect(30,120,190,200);x.beginPath();x.arc(360,190,80,0,7);x.fill()})}));fg.scale.set(1.9,.95,1);S.add(fg);
const C=new EffectComposer(R,new T.WebGLRenderTarget(W,H,{samples:4,type:T.HalfFloatType}));C.addPass(new RenderPass(S,cam));C.addPass(new UnrealBloomPass(new T.Vector2(W/2,H/2),.3,.6,.93));
C.addPass(new OutputPass());
const G=new ShaderPass({uniforms:{tDiffuse:{value:null},t:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`uniform sampler2D tDiffuse;uniform float t;varying vec2 u;float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23))+t)*43758.5);}
void main(){vec2 d=u-.5;float r=dot(d,d);vec3 c=vec3(texture2D(tDiffuse,u+d*r*.006).r,texture2D(tDiffuse,u).g,texture2D(tDiffuse,u-d*r*.006).b);c*=1.-smoothstep(.08,.42,r)*.85;c+=(h(gl_FragCoord.xy)-.5)*.022;gl_FragColor=vec4(c,1.);}`});C.addPass(G);
const ez=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
window.draw=(t)=>{const k=ez(Math.min(1,Math.max(0,(t-.6)/2.8))),a=k*1.12,d=6.7-k*.9+Math.sin(t*1.1)*.02,L=V(.18+k*.45,1.5+Math.sin(t*.9)*.01,0);
 cam.position.set(L.x-Math.sin(a)*d,1.5+k*.75,Math.cos(a)*d);cam.lookAt(L);cam.updateMatrixWorld();
 fg.position.copy(V(-.35-k*.5,-.62,-2.3).applyMatrix4(cam.matrixWorld));G.uniforms.t.value=t;C.render();return R.domElement.toDataURL('image/jpeg',.94)};
await document.fonts.load('700 74px Inter');window.ready=1;
