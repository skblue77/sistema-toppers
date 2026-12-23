// Motor de estilo: mundo 3D con aspecto de dibujo 2D
import * as T from 'three';
import {mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
T.ColorManagement.enabled=false;
export {T};
export const W=1080,H=1920,FPS=30;
export const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),C=c=>new T.Color(c);
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lp=(a,b,k)=>a+(b-a)*k,TAU=Math.PI*2;
export const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},ou=x=>1-Math.pow(1-cl(x),3),inn=x=>Math.pow(cl(x),3),back=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const E={io,ou,in:inn,back,lin:x=>cl(x),ss:x=>ss(0,1,x)};
const mix=(a,b,k)=>typeof a=='number'?a+(b-a)*k:Array.isArray(a)?a.map((v,i)=>v+(b[i]-v)*k):b;
// curva por claves: [[t,valor,ease?],...]
export function K(t,ks){if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<=ks[i][0]){const a=ks[i-1],b=ks[i];return mix(a[1],b[1],(E[b[2]||'io'])((t-a[0])/(b[0]-a[0])))}return ks.at(-1)[1]}
export function rng(s=1){s=(s*7919+13)%2147483647;return()=>(s=s*16807%2147483647)/2147483647}
export const noise=(t,s=0)=>Math.sin(t*1.7+s*3.1)*.5+Math.sin(t*2.9+s*7.7)*.3+Math.sin(t*5.3+s*1.3)*.2;

/* ---------- luz y materiales ---------- */
export function Env(o={}){const u={uAmb:{value:C(o.amb||'#ffffff')},uShade:{value:C(o.shade||'#8a90b0')},uL:{value:V(...(o.L||[-.4,.8,.6]))},uRim:{value:C(o.rim||'#000000')},uRimD:{value:V(...(o.rimD||[1,.3,-.4]))},uFogC:{value:C(o.fog||'#05070d')},uFogN:{value:o.fn??30},uFogF:{value:o.ff??80},uInk:{value:C(o.ink||'#07080d')}};
 for(let i=0;i<3;i++){u['uP'+i]={value:V(0,-99,0)};u['uPC'+i]={value:C('#000')};u['uPR'+i]={value:1}}return u}
export function light(env,i,p,c,r,k=1){env['uP'+i].value.copy(p);env['uPC'+i].value.set(c).multiplyScalar(k);env['uPR'+i].value=r}
const MM=`
#ifdef USE_INSTANCING
mat4 mm=modelMatrix*instanceMatrix;
#else
mat4 mm=modelMatrix;
#endif
`,NN='mat3(mm)*(normal/vec3(dot(mm[0].xyz,mm[0].xyz),dot(mm[1].xyz,mm[1].xyz),dot(mm[2].xyz,mm[2].xyz)))';
const VS=`varying vec3 vN,vW,vO;varying vec2 vU;
#ifdef VC
attribute vec4 tinte;varying vec4 vC;
#endif
#ifdef LIV
attribute float liv;varying float vL;varying vec3 vNo;
#endif
void main(){${MM}vO=position;vU=uv;
#ifdef VC
vC=tinte;
#ifdef USE_INSTANCING_COLOR
vC.rgb*=instanceColor.rgb;
#endif
#endif
#ifdef LIV
vL=liv;vNo=normal;
#endif
vec4 w=mm*vec4(position,1.);vW=w.xyz;vN=${NN};gl_Position=projectionMatrix*viewMatrix*w;}`;
const DIS=`uniform float uDis;uniform vec3 uDisC;float hh(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
const FS=`uniform vec3 uColor,uAmb,uShade,uL,uRim,uRimD,uFogC,uP0,uP1,uP2,uPC0,uPC1,uPC2;uniform float uFogN,uFogF,uPR0,uPR1,uPR2,uGlow,uOp,uSoft,uBand,uNR;varying vec3 vN,vW,vO;varying vec2 vU;${DIS}
#ifdef MAP
uniform sampler2D uMap;uniform vec2 uRep;
#endif
#ifdef VC
varying vec4 vC;
#endif
#ifdef LIV
uniform sampler2D uLiv;uniform vec3 uAcc;varying float vL;varying vec3 vNo;
#endif
#ifdef GLOS
uniform vec3 uGlo;uniform float uGk;
#endif
vec3 pl(vec3 P,vec3 c,float r,vec3 N){vec3 d=P-vW;float a=clamp(1.-length(d)/r,0.,1.);a*=a;return c*a*mix(smoothstep(-.15,.3,dot(N,normalize(d))),1.,uSoft);}
void main(){vec3 N=normalize(vN),Vv=normalize(cameraPosition-vW);if(!gl_FrontFacing)N=-N;vec3 b=uColor;float al=uOp;
#ifdef MAP
vec4 m=texture2D(uMap,vU*uRep);b*=m.rgb;al*=m.a;
#endif
float gw=uGlow;
#ifdef VC
b*=vC.rgb;gw=max(gw,vC.a);
#endif
#ifdef LIV
if(vL>1.5)b=uAcc;else if(vL>.5){vec3 n=normalize(vNo);float X=(vO.x+2.95)/5.9;vec2 q=abs(n.y)>.80?vec2(X,(.5-vO.z/2.1)*.44):n.z>0.?vec2(X,.44+.28*vO.y/1.25):vec2(X,.72+.28*vO.y/1.25);b=texture2D(uLiv,q).rgb;}
#endif
float d=dot(N,normalize(uL));float s=mix(smoothstep(-.03,.07,d),.75+.25*N.y,uBand);vec3 c=b*uAmb*mix(uShade,vec3(1.),s);
c+=b*(pl(uP0,uPC0,uPR0,N)+pl(uP1,uPC1,uPR1,N)+pl(uP2,uPC2,uPR2,N));
float r=1.-max(dot(N,Vv),0.);float rk=1.;
#ifdef GLOS
rk=1.-smoothstep(.72,.92,abs(N.y));
#endif
c+=uRim*rk*smoothstep(.5,.62,r)*smoothstep(.05,.35,dot(N,normalize(uRimD)))*(1.-uBand)*(1.-uNR);

#ifdef GLOS
{vec3 Rr=reflect(-Vv,N);float hz=smoothstep(.10,.16,Rr.y)*(1.-smoothstep(.34,.46,Rr.y)),sp=smoothstep(.90,.93,dot(Rr,normalize(uL)));c+=uGlo*(hz*.16+sp*.55)*uGk*(1.-gw);}
#endif
c=mix(c,b,gw);
if(uDis>0.){float n=ns(vO*9.)*.7+ns(vO*23.)*.3;if(n<uDis)discard;c=mix(uDisC,c,smoothstep(0.,.09,n-uDis));}
float mx=max(c.r,max(c.g,c.b));if(gw<.5&&mx>.92){float k=.92+.16*(1.-exp(-(mx-.92)*1.6));c*=k/mx;}c=mix(c,uFogC,smoothstep(uFogN,uFogF,length(cameraPosition-vW))*(1.-gw*.75));gl_FragColor=vec4(c,al);}`;
// o: map, glow, op, soft(luz sin orientacion), band(caras planas), side, rep
export function mat(env,c,o={}){const u={...env,uColor:{value:C(c)},uGlow:{value:o.glow||0},uOp:{value:o.op??1},uSoft:{value:o.soft??0},uBand:{value:o.band??0},uNR:{value:o.nr??(o.soft?1:0)},uDis:o.dis||{value:0},uDisC:o.disC||{value:C('#ffd27a')}};
 const D={};if(o.map)D.MAP=1;if(o.vc)D.VC=1;if(o.liv){D.LIV=1;u.uLiv={value:o.liv};u.uAcc={value:C(o.acc||'#fff')}}if(o.glos){D.GLOS=1;u.uGlo=env.uGlo||{value:C('#bcd4ff')};u.uGk={value:o.glos}}
 if(o.map){u.uMap={value:o.map};u.uRep={value:new T.Vector2(...(o.rep||[1,1]))}}
 return new T.ShaderMaterial({uniforms:u,vertexShader:VS,fragmentShader:FS,defines:D,side:o.side??T.FrontSide,transparent:!!(o.tr||(o.op??1)<1),depthWrite:o.dw??true,depthTest:o.dt??true,blending:o.add?T.AdditiveBlending:T.NormalBlending})}
const IVS=`uniform float uT;varying vec3 vO,vW;void main(){${MM}vO=position;vec4 w=mm*vec4(position,1.);vec3 n=normalize(${NN});vW=w.xyz;vec4 v=viewMatrix*w;float d=-v.z;float px=d/projectionMatrix[1][1];w.xyz+=n*uT*mix(1.,px/2.,.55);gl_Position=projectionMatrix*viewMatrix*w;}`;
const IFS=`uniform vec3 uInkC,uFogC;uniform float uFogN,uFogF;varying vec3 vO,vW;${DIS}void main(){if(uDis>0.&&ns(vO*9.)*.7+ns(vO*23.)*.3<uDis+.04)discard;gl_FragColor=vec4(mix(uInkC,uFogC,smoothstep(uFogN,uFogF,length(cameraPosition-vW))),1.);}`;
export const inkMat=(env,t=.017,o={})=>new T.ShaderMaterial({uniforms:{...env,uInkC:o.c?{value:C(o.c)}:env.uInk,uT:{value:t},uDis:o.dis||{value:0},uDisC:{value:C('#fff')}},vertexShader:IVS,fragmentShader:IFS,side:T.BackSide,polygonOffset:true,polygonOffsetFactor:1.5,polygonOffsetUnits:2});
const hullC=new WeakMap();export function hull(g){if(hullC.has(g))return hullC.get(g);let h=g.clone();for(const k of Object.keys(h.attributes))if(k!='position')h.deleteAttribute(k);h=mergeVertices(h,1e-4);h.computeVertexNormals();hullC.set(g,h);return h}
export function mesh(g,m,ink,par){const o=new T.Mesh(g,m);if(ink){const k=new T.Mesh(hull(g),ink);o.add(k);o.ink=k}par&&par.add(o);return o}
export function box(par,env,w,h,d,c,p,o={}){const m=mesh(new T.BoxGeometry(w,h,d),mat(env,c,{band:o.band??1,...o}),o.ink===0?null:inkMat(env,o.ink??.013),par);m.position.set(...p);if(o.r)m.rotation.set(...o.r);return m}
export function canvas(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');f(x,w,h);const t=new T.CanvasTexture(c);t.anisotropy=8;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;return t}
export const blob=canvas(256,256,x=>{const g=x.createRadialGradient(128,128,0,128,128,128);for(let i=0;i<=16;i++){const k=i/16;g.addColorStop(k,`rgba(255,255,255,${Math.pow(1-k,2.2)})`)}x.fillStyle=g;x.fillRect(0,0,256,256)});
export const softDisc=canvas(256,256,x=>{const g=x.createRadialGradient(128,128,0,128,128,128);for(let i=0;i<=16;i++){const k=i/16;g.addColorStop(k,`rgba(255,255,255,${.5+.5*Math.cos(Math.PI*k)})`)}x.fillStyle=g;x.fillRect(0,0,256,256)});
export function glow(par,p,s,c,o=1,add=true){const q=new T.Sprite(new T.SpriteMaterial({map:blob,color:C(c),opacity:o,blending:add?T.AdditiveBlending:T.NormalBlending,depthWrite:false,transparent:true}));q.position.set(...p);q.scale.set(...(Array.isArray(s)?s:[s,s]),1);par.add(q);return q}
export function plane(par,w,h,m,p,r){const o=new T.Mesh(new T.PlaneGeometry(w,h),m);o.position.set(...p);r&&o.rotation.set(...r);par.add(o);return o}
export const flat=(map,o={})=>new T.MeshBasicMaterial({map,color:C(o.c||'#fff'),transparent:o.tr??true,opacity:o.op??1,depthWrite:o.dw??false,depthTest:o.dt??true,blending:o.add?T.AdditiveBlending:T.NormalBlending,side:o.side??T.DoubleSide,fog:false});
// cono/haz de luz
export const beamTex=canvas(256,512,(x,w,h)=>{const d=x.createImageData(w,h);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const v=j/h,half=.12+.38*v,u=Math.abs(i/w-.5)/half,a=Math.pow(cl(1-u),.8)*Math.pow(1-v,1.3)*ss(0,.03,v);const k=(j*w+i)*4;d.data[k]=d.data[k+1]=d.data[k+2]=255;d.data[k+3]=a*255}x.putImageData(d,0,0)});

/* ---------- particulas/rayas (lluvia, nieve, polvo, lineas de velocidad) ---------- */
export class Streaks{constructor(par,{n=300,box=[8,8,6],vel=[0,-9,0],len=.35,w=.008,c='#9fb4d8',op=.5,add=true,seed=1,sway=0,disc=false,fade=0}){
 const r=rng(seed),g=new T.InstancedBufferGeometry(),b=new T.PlaneGeometry(1,1);g.index=b.index;g.attributes.position=b.attributes.position;g.attributes.uv=b.attributes.uv;const a=new Float32Array(n*4);for(let i=0;i<n*4;i++)a[i]=r();g.setAttribute('s',new T.InstancedBufferAttribute(a,4));g.instanceCount=n;
 this.u={t:{value:0},box:{value:V(...box)},vel:{value:V(...vel)},len:{value:len},w:{value:w},col:{value:C(c)},op:{value:op},ctr:{value:V()},sway:{value:sway},off:{value:V()},mv:{value:V()}};
 this.m=new T.Mesh(g,new T.ShaderMaterial({uniforms:this.u,transparent:true,depthWrite:false,blending:add?T.AdditiveBlending:T.NormalBlending,side:T.DoubleSide,vertexShader:`attribute vec4 s;uniform vec3 box,vel,ctr,off;uniform float t,len,w,sway;varying vec2 q;varying float a;void main(){q=uv;vec3 p=s.xyz*box+vel*t*(.75+.5*s.w)+off;p+=sway*vec3(sin(t*1.3+s.x*40.),sin(t*.9+s.y*40.)*.5,cos(t*1.1+s.z*40.));p=mod(p-ctr,box)-box*.5+ctr;vec4 v=viewMatrix*vec4(p,1.);vec3 d=(viewMatrix*vec4(normalize(vel+vec3(1e-4)),0.)).xyz;vec2 dd=length(d.xy)>.01?normalize(d.xy):vec2(0,1);vec2 nn=vec2(-dd.y,dd.x);float L=max(len*length(d.xy),w);v.xy+=dd*(uv.y-.5)*L*(.6+.8*s.w)+nn*(uv.x-.5)*w*(.6+.9*s.y);a=(.35+.65*s.z)*smoothstep(.3,1.6,-v.z);gl_Position=projectionMatrix*v;}`,
 fragmentShader:`uniform vec3 col;uniform float op;varying vec2 q;varying float a;void main(){vec2 d=abs(q-.5)*2.;float k=${disc?'1.-smoothstep(0.,1.,length(d))':'(1.-smoothstep(.2,1.,d.x))*(1.-smoothstep(.4,1.,d.y))'};gl_FragColor=vec4(col,k*a*op);}`}));this.m.frustumCulled=false;par.add(this.m)}
 set(t,ctr,op){this.u.t.value=t;ctr&&this.u.ctr.value.copy(ctr);if(op!=null){this.u.op.value=op;this.m.visible=op>.004}}}
// estallido de particulas: nacen en puntos y vuelan
export class Burst{constructor(par,{n=400,c='#ffd58a',c2='#ffffff',size=.05,src,vel,grav=0,life=2,seed=3,stag=.6,trail=0,add=true}){const r=rng(seed),g=new T.InstancedBufferGeometry(),b=new T.PlaneGeometry(1,1);g.index=b.index;g.attributes.position=b.attributes.position;g.attributes.uv=b.attributes.uv;
 const p=[],v=[],s=[];for(let i=0;i<n;i++){p.push(...src(r,i));v.push(...vel(r,i));s.push(r(),r())}
 g.setAttribute('p',new T.InstancedBufferAttribute(new Float32Array(p),3));g.setAttribute('v',new T.InstancedBufferAttribute(new Float32Array(v),3));g.setAttribute('s',new T.InstancedBufferAttribute(new Float32Array(s),2));g.instanceCount=n;
 this.u={t:{value:0},g:{value:grav},life:{value:life},sz:{value:size},c:{value:C(c)},c2:{value:C(c2)},stag:{value:stag},tr:{value:trail}};
 this.m=new T.Mesh(g,new T.ShaderMaterial({uniforms:this.u,transparent:true,depthWrite:false,blending:add?T.AdditiveBlending:T.NormalBlending,vertexShader:`attribute vec3 p,v;attribute vec2 s;uniform float t,g,life,sz,stag,tr;varying vec2 q;varying float a,k;vec3 P(float tt,float L){float u=clamp(tt/L,0.,1.);float dr=(1.-exp(-2.2*u))/2.2*L*1.6;return (modelMatrix*vec4(p,1.)).xyz+v*dr+vec3(0,g*tt*tt*.5,0)+.12*vec3(sin(tt*4.+s.y*30.),sin(tt*3.+s.x*30.),cos(tt*4.+s.x*50.))*u;}void main(){q=uv;k=s.x;float L=life*(.6+.6*s.y),tt=t-s.x*stag,u=clamp(tt/L,0.,1.);a=tt<0.?0.:smoothstep(0.,.06,u)*pow(1.-u,1.2);vec4 e=viewMatrix*vec4(P(tt,L),1.);if(tr>0.){vec4 z=viewMatrix*vec4(P(max(0.,tt-tr),L),1.);vec2 d=e.xy-z.xy;float n=length(d);d=n>1e-4?d/n:vec2(0,1);float w=sz*(.5+.8*s.y);e.xy=mix(z.xy-d*w*.5,e.xy+d*w*.5,uv.y)+vec2(d.y,-d.x)*(uv.x-.5)*w;}else e.xy+=(uv-.5)*sz*(.5+1.3*s.y);gl_Position=projectionMatrix*e;}`,
 fragmentShader:`uniform vec3 c,c2;uniform float tr;varying vec2 q;varying float a,k;void main(){float d=length(q-.5)*2.;float m=tr>0.?pow(max(0.,1.-abs(q.x-.5)*2.),1.1)*q.y*q.y*(1.-smoothstep(.88,1.,q.y))*1.6:pow(max(0.,1.-d),1.4);gl_FragColor=vec4(mix(c,c2,step(.7,k)),a*m);}`}));this.m.frustumCulled=false;par.add(this.m)}
 set(t){this.u.t.value=t;this.m.visible=t>0&&t<this.u.life.value*1.3+this.u.stag.value}}
export class Ribbon{constructor(par,m,n=10){this.n=n;this.g=new T.BufferGeometry();this.a=new Float32Array(n*6);this.g.setAttribute('position',new T.BufferAttribute(this.a,3));this.g.setAttribute('normal',new T.BufferAttribute(new Float32Array(n*6).map((_,i)=>i%3==2?1:0),3));this.g.setAttribute('uv',new T.BufferAttribute(new Float32Array(n*4),2));const ix=[];for(let i=0;i<n-1;i++)ix.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);this.g.setIndex(ix);this.m=new T.Mesh(this.g,m);this.m.frustumCulled=false;par.add(this.m)}
 set(f,w){for(let i=0;i<this.n;i++){const k=i/(this.n-1),p=f(k),h=w(k)/2;this.a.set([p[0],p[1]-h,p[2],p[0],p[1]+h,p[2]],i*6)}this.g.attributes.position.needsUpdate=true}}

/* ---------- camara ---------- */
export const cam=new T.PerspectiveCamera(30,W/H,.05,400);
// h = altura visible en el objetivo; yaw 0 = perfil; yaw>0 rodea hacia atras
export function shot(tg,h,fov=22,yaw=0,pitch=0,roll=0,sh=0,t=0){const d=h/(2*Math.tan(fov*Math.PI/360)),cp=Math.cos(pitch);cam.fov=fov;
 cam.position.set(tg.x-Math.sin(yaw)*cp*d,tg.y+Math.sin(pitch)*d,tg.z+Math.cos(yaw)*cp*d);cam.up.set(0,1,0);cam.lookAt(tg);cam.rotateZ(roll+noise(t*2.1,5)*sh*.006);
 if(sh){cam.rotateX(noise(t*3,1)*sh*.006);cam.rotateY(noise(t*3,2)*sh*.006)}cam.updateProjectionMatrix();cam.updateMatrixWorld()}

/* ---------- postproceso ---------- */
export const post={blur:1,shutter:.6,bloom:.55,bt:.72,vig:.9,grain:.03,ca:.8,flash:0,flashC:C('#ffffff'),fade:0,tint:C('#ffffff'),lift:C('#000000'),sat:1,con:1,focus:0,dof:0,range:3,zoom:0};
const DEF={...post,flashC:null,tint:null,lift:null};
export function postReset(){for(const k in DEF)if(DEF[k]!=null)post[k]=DEF[k];post.flashC.set('#ffffff');post.tint.set('#ffffff');post.lift.set('#000000')}
const qs=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qm=new T.Mesh(new T.PlaneGeometry(2,2));qs.add(qm);
const Q=(f,u)=>new T.ShaderMaterial({uniforms:u,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;'+f,depthTest:false,depthWrite:false});
// para el reflejo se da vuelta el mundo (y=-1) y se esconde el piso
function espejo(g,piso,envs,k){g.scale.y=k;piso.forEach(o=>o.visible=k>0);for(const e of envs){e.uL.value.y*=-1;e.uRimD.value.y*=-1;for(let i=0;i<3;i++)e['uP'+i].value.y*=-1}g.updateMatrixWorld(true)}
export class Out{constructor(sc=1){this.w=Math.round(W*sc);this.h=Math.round(H*sc);const R=this.R=new T.WebGLRenderer({antialias:false,powerPreference:'high-performance'});R.outputColorSpace=T.LinearSRGBColorSpace;R.setSize(this.w,this.h);R.autoClear=true;
 const rt=(w,h,o={})=>new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,...o});this.s=rt(this.w,this.h,{depthTexture:new T.DepthTexture(this.w,this.h)});this.a=rt(this.w,this.h);this.rf=rt(this.w>>1,this.h>>1);const q=(d)=>[Math.round(this.w/d),Math.round(this.h/d)];
 this.d0=rt(...q(2));this.d1=rt(...q(2));this.b=[4,8,16].map(d=>[rt(...q(d)),rt(...q(d))]);
 this.mAcc=Q('uniform sampler2D t;uniform float k;void main(){gl_FragColor=vec4(min(texture2D(t,u).rgb,vec3(4.))*k,k);}',{t:{value:null},k:{value:1}});this.mAcc.blending=T.CustomBlending;this.mAcc.blendSrc=T.OneFactor;this.mAcc.blendDst=T.OneFactor;this.mAcc.transparent=true;
 this.mBr=Q('uniform sampler2D t;uniform float th;uniform vec2 px;void main(){vec3 c=vec3(0);for(int i=0;i<4;i++)c+=texture2D(t,u+px*vec2(i%2==0?-1.:1.,i<2?-1.:1.)).rgb*.25;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(th,th+.3,l),1.);}',{t:{value:null},th:{value:.7},px:{value:new T.Vector2(1/this.w,1/this.h)}});
 this.mBl=Q('uniform sampler2D t;uniform vec2 d;void main(){vec3 c=texture2D(t,u).rgb*.1964;c+=(texture2D(t,u+d*1.41).rgb+texture2D(t,u-d*1.41).rgb)*.2969;c+=(texture2D(t,u+d*3.29).rgb+texture2D(t,u-d*3.29).rgb)*.0945;c+=(texture2D(t,u+d*5.18).rgb+texture2D(t,u-d*5.18).rgb)*.0104;gl_FragColor=vec4(c,1.);}',{t:{value:null},d:{value:new T.Vector2()}});
 const coc='uniform sampler2D z;uniform float n,f,fo,ra;float coc(vec2 p){float d=texture2D(z,p).x;float e=n*f/(f-d*(f-n));return clamp((abs(e-fo)-ra*.35)/ra,0.,1.);}';
 this.mDo=Q(coc+'uniform sampler2D t;uniform vec2 px;uniform float am;void main(){float c0=coc(u);vec3 s=texture2D(t,u).rgb;float w=1.;for(int i=0;i<18;i++){float a=float(i)*2.39996,r=sqrt((float(i)+.5)/18.);vec2 p=u+vec2(cos(a),sin(a))*r*px*am;float k=coc(p);k=max(k*.9,.0)+.02;s+=texture2D(t,p).rgb*k;w+=k;}gl_FragColor=vec4(s/w,1.);}',{t:{value:null},z:{value:null},n:{value:.05},f:{value:400},fo:{value:8},ra:{value:3},px:{value:new T.Vector2(1/this.w,1/this.h)},am:{value:16}});
 this.mF=Q(coc+`uniform sampler2D t,dd,b0,b1,b2;uniform float bl,vg,gr,ca,fl,fa,sa,co,dof,sd,zm;uniform vec3 fc,ti,li;float hs(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23))+sd)*43758.5);}
 vec3 px3(vec2 p){vec3 c=texture2D(t,p).rgb;if(dof>0.)c=mix(c,texture2D(dd,p).rgb,smoothstep(.02,.45,coc(p))*dof);return c;}
 void main(){vec2 d=u-.5;float r=dot(d,d);vec3 c;vec2 o=d*r*ca*.012;c=vec3(px3(u+o).r,px3(u).g,px3(u-o).b);if(zm>0.){vec3 z=c;for(int i=1;i<7;i++)z+=texture2D(t,u-d*zm*float(i)/7.).rgb;c=z/7.;}
 vec3 g=texture2D(b0,u).rgb*.5+texture2D(b1,u).rgb*.6+texture2D(b2,u).rgb*.7;c=1.-(1.-min(c,1.))*(1.-min(g*bl,vec3(1.)));
 float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,sa);c=(c-.5)*co+.5;c=c*ti+li*(1.-c);
 vec2 e=d*vec2(1.,.86);float vv=smoothstep(.06,.36,dot(e,e))*.82*vg;c*=mix(vec3(1.),vec3(.0,.0,.02)+c*.16*(1.-l),vv);c=min(c*(1.+2.2*fl),vec3(1.));c=1.-(1.-c)*(1.-fc*pow(fl,3.6));c*=1.-fa;c+=(hs(gl_FragCoord.xy)-.5)*gr;gl_FragColor=vec4(c,1.);}`,
 {t:{value:null},dd:{value:null},b0:{value:null},b1:{value:null},b2:{value:null},z:{value:null},n:{value:.05},f:{value:400},fo:{value:8},ra:{value:3},bl:{value:.5},vg:{value:1},gr:{value:.03},ca:{value:1},fl:{value:0},fa:{value:0},sa:{value:1},co:{value:1},dof:{value:0},sd:{value:0},zm:{value:0},fc:{value:post.flashC},ti:{value:post.tint},li:{value:post.lift}});
 this.c=document.createElement('canvas');this.c.width=this.w;this.c.height=this.h;this.x=this.c.getContext('2d',{willReadFrequently:true})}
 q(m,rt){qm.material=m;this.R.setRenderTarget(rt);this.R.render(qs,qc)}
 frame(upd,N,t){this.t=t;const R=this.R,p=post;R.setClearColor(0,0);R.setRenderTarget(this.a);R.clear();let sc,tx;
  let ov;for(let i=0;i<N;i++){const r=upd(N>1?(i/(N-1)-.5):0);sc=r.scene;if(i==(N>>1)){tx=r.texts;ov=r.over}r.pre&&r.pre(R,this);const j=[[0,0],[.25,-.25],[-.25,.25],[-.35,-.35],[.35,.35],[.1,.45],[-.45,.1],[.45,-.1]][i%8];cam.setViewOffset(this.w,this.h,N>1?j[0]*1.2:0,N>1?j[1]*1.2:0,this.w,this.h);
   if(r.refl&&i%(r.refl.cada||1)==0){const{g,piso,env,f}=r.refl;f&&f(true);espejo(g,piso,env,-1);R.setRenderTarget(this.rf);R.render(sc,cam);espejo(g,piso,env,1);f&&f(false);r.refl.u.value=this.rf.texture}
   R.setRenderTarget(this.s);R.render(sc,cam);if(i==(N>>1)){this.vi=cam.matrixWorldInverse.clone();this.vf=cam.fov}R.autoClear=false;this.mAcc.uniforms.t.value=this.s.texture;this.mAcc.uniforms.k.value=1/N;this.q(this.mAcc,this.a);R.autoClear=true}
  cam.clearViewOffset();const F=this.mF.uniforms;
  if(p.dof>0){const D=this.mDo.uniforms;for(const U of[D,F]){U.z.value=this.s.depthTexture;U.fo.value=p.focus;U.ra.value=p.range;U.n.value=cam.near;U.f.value=cam.far}D.t.value=this.a.texture;D.am.value=17*p.dof*this.w/W;this.q(this.mDo,this.d0);F.dd.value=this.d0.texture}
  this.mBr.uniforms.t.value=this.a.texture;this.mBr.uniforms.th.value=p.bt;this.q(this.mBr,this.b[0][0]);
  this.b.forEach(([a,b],i)=>{const u=this.mBl.uniforms;const go=(s,d,x,y)=>{u.t.value=s.texture;u.d.value.set(x/a.width,y/a.height);this.q(this.mBl,d)};if(i)go(this.b[i-1][0],a,.01,.01);go(a,b,1.3,0);go(b,a,0,1.3);go(a,b,2.6,0);go(b,a,0,2.6);F['b'+i].value=a.texture});
  F.t.value=this.a.texture;Object.entries({bl:p.bloom,vg:p.vig,gr:p.grain,ca:p.ca,fl:p.flash,fa:p.fade,sa:p.sat,co:p.con,dof:cl(p.dof),sd:(t*30%97)*1.37,zm:p.zoom}).forEach(([k,v])=>F[k].value=v);
  this.q(this.mF,null);this.x.drawImage(R.domElement,0,0);if(ov){this.x.save();this.x.scale(this.w/W,this.w/W);ov(this.x,this.c);this.x.restore()}
  // los nombres se colocan con la camara del medio del cuadro, no con la del final: si no, se atrasan cuando la camara va rapido
  const f=cam.fov;if(this.vi){cam.matrixWorldInverse.copy(this.vi);cam.fov=this.vf;cam.updateProjectionMatrix()}this.text(tx||[]);cam.fov=f;cam.updateProjectionMatrix();return this.c}
 // los textos se pintan al final, siempre nitidos (ver textos.js)
 text(L){this.pinta&&this.pinta(this.x,this.w/W,L,this.t)}}
