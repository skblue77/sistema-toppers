// La cancha: pasto con sombras de verdad (una por reflector), porteria con red que se mueve, reflectores, balon y el barrio al fondo
import * as M from './motor.js';import {T,V,C,cl,lp,ss,TAU,mat,inkMat,mesh,glow,plane,flat,canvas,rng,cam,blob,beamTex,softDisc} from './motor.js';import {dome,puff,hex} from './mundo.js';import {cone,orient} from './personajes.js';
export const S=new T.Scene();S.background=C('#070d22');
export const env=M.Env({amb:'#e6ecff',shade:'#6672a8',L:[-.75,.75,.45],rim:'#bcd8ff',rimD:[-.9,.35,-.3],fog:'#14204a',fn:26,ff:120,ink:'#060814'});
export const GP=new T.Group(),GE=new T.Group(),GC=new T.Group();S.add(GP,GE,GC);   // practica, estadio, calle
/* ---------- reflectores y mapas de sombra ---------- */
export const NL=5,luces=[];const SZ=768;
const U={uGA:{value:C('#2a3a6a')},uGC:{value:C('#fff0c8')},uFoc:{value:new T.Vector4(0,0,1,0)}};
for(let i=0;i<NL;i++){const rt=new T.WebGLRenderTarget(SZ,SZ,{depthBuffer:false});luces.push({pos:V(-11,9,(i-2)*2.35),k:1,cam:new T.PerspectiveCamera(20,1,1,120),rt,m:new T.Matrix4()});U['uS'+i]={value:rt.texture};U['uM'+i]={value:luces[i].m};U['uK'+i]={value:1};U['uLP'+i]={value:luces[i].pos}}
export const pisoU=U;
export const LUZG=`uniform sampler2D uS0,uS1,uS2,uS3,uS4;uniform mat4 uM0,uM1,uM2,uM3,uM4;uniform vec3 uLP0,uLP1,uLP2,uLP3,uLP4,uGA,uGC;uniform vec4 uFoc;uniform float uK0,uK1,uK2,uK3,uK4;
float som(sampler2D s,mat4 m,vec3 p){vec4 q=m*vec4(p,1.);vec2 r=q.xy/q.w*.5+.5;if(q.w<0.||min(r.x,r.y)<.004||max(r.x,r.y)>.996)return 0.;float a=0.;vec2 e=vec2(1.3/${SZ}.,0.);a+=texture2D(s,r).r*.28+texture2D(s,r+e.xy).r*.18+texture2D(s,r-e.xy).r*.18+texture2D(s,r+e.yx).r*.18+texture2D(s,r-e.yx).r*.18;return smoothstep(.18,.82,a);}
float cae(vec3 l,vec3 p){return 1./(1.+pow(length(l.xz-p.xz)/34.,2.4));}
float luzP(vec3 p){float a=0.;if(uK0>.003)a+=uK0*cae(uLP0,p)*(1.-som(uS0,uM0,p));if(uK1>.003)a+=uK1*cae(uLP1,p)*(1.-som(uS1,uM1,p));if(uK2>.003)a+=uK2*cae(uLP2,p)*(1.-som(uS2,uM2,p));if(uK3>.003)a+=uK3*cae(uLP3,p)*(1.-som(uS3,uM3,p));if(uK4>.003)a+=uK4*cae(uLP4,p)*(1.-som(uS4,uM4,p))*mix(1.,1.-smoothstep(uFoc.z*.72,uFoc.z,length(p.xz-uFoc.xy)),uFoc.w);return a;}`;
const LUZ=LUZG;
const matS=new T.ShaderMaterial({vertexShader:`void main(){
#ifdef USE_INSTANCING
gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);
#else
gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
#endif
}`,fragmentShader:'void main(){gl_FragColor=vec4(1.);}',side:T.DoubleSide,depthTest:false,depthWrite:false});
// marca lo que da sombra (sin contornos)
export const sombrea=o=>{o.traverse(m=>{if(m.isMesh&&m.material.side!==T.BackSide&&!m.material.transparent)m.layers.enable(1)});return o};
export const foco={p:V(0,0,0),r:5};    // lugar de la accion: ahi se calculan las sombras
export function pre(R){const bg=S.background;S.background=null;S.overrideMaterial=matS;R.setClearColor(0,1);for(const l of luces){if(l.k<.004)continue;const d=l.pos.distanceTo(foco.p);l.cam.fov=2*Math.atan(foco.r/d)*360/TAU;l.cam.position.copy(l.pos);l.cam.up.set(0,1,0);l.cam.lookAt(foco.p);l.cam.layers.set(1);l.cam.updateProjectionMatrix();l.cam.updateMatrixWorld();l.cam.matrixWorldInverse.copy(l.cam.matrixWorld).invert();l.m.multiplyMatrices(l.cam.projectionMatrix,l.cam.matrixWorldInverse);R.setRenderTarget(l.rt);R.clear();R.render(S,l.cam)}S.overrideMaterial=null;S.background=bg;R.setClearColor(0,0)}
/* ---------- pasto ---------- */
const noiT=(()=>{const n=256,d=new Uint8Array(n*n*4),r=rng(77);const G_=[8,32,16].map(q=>{const a=[];for(let i=0;i<q*q;i++)a.push(r());return[q,a]});const v=(q,a,x,y)=>{const X=x*q/n,Y=y*q/n,i=Math.floor(X),j=Math.floor(Y),f=X-i,g=Y-j,u=f*f*(3-2*f),w=g*g*(3-2*g),A=(p,o)=>a[((p%q+q)%q)+((o%q+q)%q)*q];return lp(lp(A(i,j),A(i+1,j),u),lp(A(i,j+1),A(i+1,j+1),u),w)};for(let y=0;y<n;y++)for(let x=0;x<n;x++){const k=(y*n+x)*4;d[k]=255*v(...G_[0],x,y);d[k+1]=255*(v(...G_[1],x,y)*.6+r()*.4);d[k+2]=255*v(...G_[2],x,y);d[k+3]=255}const t=new T.DataTexture(d,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t})();
Object.assign(U,{uNoi:{value:noiT},uPa:{value:C('#2f9256')},uPb:{value:C('#257a49')},uTi:{value:C('#8a6a48')},uGas:{value:1},uNie:{value:0},uMoj:{value:0},uCal:{value:0}});
const PASTO=`uniform sampler2D uNoi;uniform vec3 uPa,uPb,uTi;uniform float uGas,uNie;
vec3 pasto(vec2 p,float w){float n1=texture2D(uNoi,p*.021).r,n2=texture2D(uNoi,p*.17).g,n3=texture2D(uNoi,p*.06).b;float f=abs(fract(p.x/5.2+.25)-.5)*2.;vec3 c=mix(uPa,uPb,smoothstep(.5-w/2.6,.5+w/2.6,f));c*=.90+.20*n1+.10*(n2-.5);
 float boca=exp(-pow((p.x-1.1)/1.3,2.)-pow(p.y/1.5,2.))+.8*exp(-pow((p.x-7.)/.5,2.)-pow(p.y/.45,2.));c=mix(c,uTi*(.8+.3*n2),uGas*smoothstep(.55,.85,boca*.85+.35*n3));
 c=mix(c,vec3(.60,.68,.88)*(.94+.10*n1),uNie*smoothstep(.12,.42,uNie*1.1+.5*n3-.45+.12*n2));return c;}`;
export const campo=(()=>{const m=new T.Mesh(new T.PlaneGeometry(240,240),new T.ShaderMaterial({uniforms:{...env,...U},vertexShader:'varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:LUZ+PASTO+`uniform vec3 uFogC,uP0,uP1,uP2,uPC0,uPC1,uPC2;uniform float uFogN,uFogF,uPR0,uPR1,uPR2,uMoj;varying vec3 vW;
float br(float a,float b,float x,float w){return smoothstep(a-w,a+w,x)*(1.-smoothstep(b-w,b+w,x));}vec3 pl(vec3 P,vec3 c,float r){float a=clamp(1.-length(P-vW)/r,0.,1.);return c*a*a;}
void main(){vec2 p=vW.xz;float w=max(length(fwidth(p))*.6,.004);vec3 c=pasto(p,w);float g=.055,L=0.;float az=abs(p.y);
 L=max(L,br(-g,g,p.x,w)*step(az,21.));                                   // linea de gol
 L=max(L,br(5.5-g,5.5+g,p.x,w)*step(az,4.6+g));L=max(L,br(4.6-g,4.6+g,az,w)*br(0.,5.5,p.x,w));   // area chica
 L=max(L,br(13.5-g,13.5+g,p.x,w)*step(az,9.6+g));L=max(L,br(9.6-g,9.6+g,az,w)*br(0.,13.5,p.x,w)); // area grande
 L=max(L,1.-smoothstep(.12-w,.12+w,length(p-vec2(9.,0.))));                                       // punto penal
 float d=length(p-vec2(9.,0.));L=max(L,br(6.4-g,6.4+g,d,w)*step(13.5,p.x));
 L=max(L,br(21.-g,21.+g,az,w)*step(0.,p.x)*step(p.x,76.));L=max(L,br(76.-g,76.+g,p.x,w)*step(az,21.));L=max(L,br(38.-g,38.+g,p.x,w)*step(az,21.));L=max(L,br(6.4-g,6.4+g,length(p-vec2(38.,0.)),w));
 float ga=texture2D(uNoi,p*.23).g;c=mix(c,vec3(.93,.96,1.),L*(.72+.25*ga)*(1.-.75*uNie)*(1.-.35*uGas));
 float l=luzP(vW);vec3 V=normalize(cameraPosition-vW);vec3 o=c*(uGA+uGC*l);
 o+=c*(pl(uP0,uPC0,uPR0)+pl(uP1,uPC1,uPR1)+pl(uP2,uPC2,uPR2));
 // brillo mojado hacia cada reflector
 if(uMoj>0.){vec3 R=reflect(-V,normalize(vec3((texture2D(uNoi,p*.5).g-.5)*.25,1.,(texture2D(uNoi,p*.5+.3).g-.5)*.25)));float s=0.;
 s+=uK0*pow(max(dot(R,normalize(uLP0-vW)),0.),90.);s+=uK1*pow(max(dot(R,normalize(uLP1-vW)),0.),90.);s+=uK2*pow(max(dot(R,normalize(uLP2-vW)),0.),90.);s+=uK3*pow(max(dot(R,normalize(uLP3-vW)),0.),90.);s+=uK4*pow(max(dot(R,normalize(uLP4-vW)),0.),90.);float ch=smoothstep(.45,.62,texture2D(uNoi,p*.045+.2).b);o=mix(o,o*.62+uGA*.35,uMoj*ch*.7);o+=uGC*min(s,1.2)*uMoj*(.10+.62*ch);}
 o=mix(o,uFogC,smoothstep(uFogN,uFogF,length(cameraPosition-vW)));gl_FragColor=vec4(o,1.);}`}));m.rotation.x=-Math.PI/2;m.frustumCulled=false;S.add(m);return m})();
// hojas de pasto cerca de la accion
export class Hojas{constructor(n=9000,A=7){const g=new T.InstancedBufferGeometry(),r=rng(4),a=new Float32Array(n*4);for(let i=0;i<n*4;i++)a[i]=r();g.setAttribute('position',new T.BufferAttribute(new Float32Array([-1,0,0,1,0,0,0,1,0]),3));g.setAttribute('s',new T.InstancedBufferAttribute(a,4));g.instanceCount=n;this.u={...env,...U,ctr:{value:V()},A:{value:A},t:{value:0},alto:{value:.075}};
 this.m=new T.Mesh(g,new T.ShaderMaterial({uniforms:this.u,side:T.DoubleSide,vertexShader:LUZ+PASTO+`attribute vec4 s;uniform vec3 ctr;uniform float A,t,alto;varying vec3 vc;varying float vh;void main(){vec2 b=mod(s.xy*A-ctr.xz,A)-A*.5+ctr.xz;float ed=1.-smoothstep(A*.36,A*.5,length(b-ctr.xz));float h=alto*(.55+.8*s.z)*ed;float an=s.w*6.283;vec2 d=vec2(cos(an),sin(an));vec3 p=vec3(b.x,0.,b.y);p.xz+=d*position.x*.0095;p.y+=position.y*h;p.xz+=position.y*(d.yx*vec2(-1.,1.)*h*.35+vec2(.35,.1)*h*sin(t*1.7+b.x*1.4+b.y*.8)*.5);vec3 c=pasto(b,.02);float l=luzP(vec3(b.x,.0,b.y));vc=c*(uGA+uGC*l);vh=position.y;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,fragmentShader:'varying vec3 vc;varying float vh;void main(){gl_FragColor=vec4(vc*(.72+.62*vh),1.);}'}));this.m.frustumCulled=false;S.add(this.m)}
 set(c,t,alto=.075,on=true){this.m.visible=on;this.u.ctr.value.copy(c);this.u.t.value=t;this.u.alto.value=alto}}
export const hojas=new Hojas();
/* ---------- porteria y red ---------- */
export const GOL={w:2.75,h:2.35,f:1.7};
const redT=canvas(128,128,(x,w,h)=>{x.clearRect(0,0,w,h);x.strokeStyle='rgba(255,255,255,1)';x.lineWidth=11;x.strokeRect(0,0,w,h)});redT.wrapS=redT.wrapT=T.RepeatWrapping;
export class Porteria{constructor(par){const g=this.g=new T.Group();par.add(g);const m=mat(env,'#f7f9ff'),ik=inkMat(env,.016),{w,h,f}=GOL;const po=(a,b,r=.062)=>{const L=a.distanceTo(b),o=mesh(new T.CylinderGeometry(r,r,L,18),m,ik,g);orient(o,a,b);o.position.copy(a).add(b).multiplyScalar(.5);return o};this.trav=[po(V(0,0,-w),V(0,h,-w)),po(V(0,0,w),V(0,h,w)),po(V(0,h,-w-.06),V(0,h,w+.06))];const g2=.028;for(const z of[-w,w]){po(V(0,h,z),V(-f*.55,h,z),g2);po(V(-f*.55,h,z),V(-f,0,z),g2);po(V(0,.03,z),V(-f,.03,z),g2)}po(V(-f,.03,-w),V(-f,.03,w),g2);
 this.u={...env,t:{value:redT},pt:{value:V()},am:{value:0},ola:{value:0},luz:{value:1}};const mt=new T.ShaderMaterial({uniforms:this.u,transparent:true,depthWrite:false,side:T.DoubleSide,vertexShader:`uniform vec3 pt;uniform float am,ola;varying vec2 vu;varying vec3 vW;void main(){vu=uv;vec3 p=position;float li=color_l(uv);vec4 w=modelMatrix*vec4(p,1.);float d=distance(w.xyz,pt);float k=exp(-d*d*1.1);vec3 e=vec3(-1.,.12,0.)*am*k*li;e.x+=-.10*sin(d*4.2-ola*13.)*exp(-ola*2.2)*exp(-d*.7)*li*step(.001,am+ola);w.xyz+=e;vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`.replace('color_l(uv)','1.').replace('uniform vec3 pt','uniform vec3 pt'),fragmentShader:`uniform sampler2D t;uniform float luz;uniform vec3 uFogC;uniform float uFogN,uFogF;varying vec2 vu;varying vec3 vW;void main(){float a=texture2D(t,vu).a;if(a<.02)discard;vec3 c=vec3(.90,.94,1.)*luz;c=mix(c,uFogC,smoothstep(uFogN,uFogF,length(cameraPosition-vW)));gl_FragColor=vec4(c,a*.92);}`});
 const cel=.155,pan=(P,nu,nv,lu,lv)=>{const q=[],u=[],ix=[];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const p=P(i/nu,j/nv);q.push(p.x,p.y,p.z);u.push(i/nu*lu/cel,j/nv*lv/cel)}for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*(nu+1)+i;ix.push(a,a+1,a+nu+1,a+1,a+nu+2,a+nu+1)}const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(q,3));ge.setAttribute('uv',new T.Float32BufferAttribute(u,2));ge.setIndex(ix);const o=new T.Mesh(ge,mt);o.renderOrder=3;o.frustumCulled=false;g.add(o);return o};
 const la=Math.hypot(f*.45,h);pan((a,b)=>V(lp(-f*.55,-f,b)-.10*Math.sin(Math.PI*b)*Math.sin(Math.PI*a),h*(1-b)+.03,lp(-w,w,a)),44,20,2*w,la);pan((a,b)=>V(lp(0,-f*.55,b),h-.07*Math.sin(Math.PI*b),lp(-w,w,a)),30,6,2*w,f*.55);for(const z of[-w,w])pan((a,b)=>V(-a*lp(f*.55,f,b),h*(1-b)+.03,z),10,14,f*.8,h)}
 // pega: punto donde entra el balon, s = segundos desde que toco la red
 set(pt,s,A=.75){this.u.pt.value.copy(pt||V(0,-9,0));const on=s>0;this.u.am.value=on?A*Math.exp(-s*1.9)*(1-Math.exp(-s*26)):0;this.u.ola.value=on?s:0}}
export const porteria=new Porteria(S);
/* ---------- balon ---------- */
const balT=(()=>{const f=(1+Math.sqrt(5))/2,A=[];for(const a of[-1,1])for(const b of[-f,f]){A.push(V(0,a,b),V(a,b,0),V(b,0,a))}A.forEach(v=>v.normalize());const B=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)for(let k=j+1;k<12;k++)if(A[i].distanceTo(A[j])<1.1&&A[j].distanceTo(A[k])<1.1&&A[i].distanceTo(A[k])<1.1)B.push(A[i].clone().add(A[j]).add(A[k]).normalize());
 const w=1024,h=512,c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),D=x.createImageData(w,h);const qa=[...A.map(v=>[v,.052]),...B.map(v=>[v,0])];for(let j=0;j<h;j++)for(let i=0;i<w;i++){const ph=i/w*TAU,th=j/h*Math.PI,dx=-Math.cos(ph)*Math.sin(th),dy=Math.cos(th),dz=Math.sin(ph)*Math.sin(th);let m1=9,m2=9,id=0;for(let q=0;q<32;q++){const[v,o]=qa[q],d=1-(v.x*dx+v.y*dy+v.z*dz)+o*.62;if(d<m1){m2=m1;m1=d;id=q}else if(d<m2)m2=d}const ed=ss(.004,.013,m2-m1),neg=id<12;const g=neg?[26,30,44]:[250,250,246],k=(j*w+i)*4,l=neg?[26,30,44]:[60,66,86];for(let q=0;q<3;q++)D.data[k+q]=lp(l[q],g[q],ed);D.data[k+3]=255}x.putImageData(D,0,0);const t=new T.CanvasTexture(c);t.anisotropy=8;return t})();
export const RB=.135;
export class Balon{constructor(par,r=RB){this.r=r;this.g=new T.Group();par.add(this.g);this.b=mesh(new T.SphereGeometry(r,36,24),mat(env,'#ffffff',{map:balT}),inkMat(env,.015),this.g)}
 set(p,rot=[0,0,0]){this.g.visible=true;this.g.position.copy(p);this.b.rotation.set(...rot);return this}}
export const balones=Array.from({length:7},()=>new Balon(S));
/* ---------- reflectores de la practica ---------- */
export const torres=[];{const m=mat(env,'#3a466e'),ik=inkMat(env,.02);for(let i=0;i<NL;i++){const g=new T.Group();GP.add(g);const z=(i-2)*2.35,h=8.6;g.position.set(-11,0,z);const pt=mesh(new T.CylinderGeometry(.09,.17,h,12),m,ik,g);pt.position.y=h/2;for(let j=1;j<5;j++){const t=mesh(new T.CylinderGeometry(.13,.13,.06,12),mat(env,'#4a5788'),null,g);t.position.y=j*1.7}
 const pn=new T.Group();g.add(pn);pn.position.y=h+.35;pn.rotation.z=-.30;const ma=mesh(new T.BoxGeometry(.16,1.32,1.72),mat(env,'#2b355a',{band:1}),ik,pn);const L=[],lm=new T.MeshBasicMaterial({color:C('#fff6dc'),fog:false}),ca=new T.CircleGeometry(.175,20);for(let a=0;a<3;a++)for(let b=0;b<4;b++){const ar=mesh(new T.CylinderGeometry(.20,.20,.05,18),mat(env,'#55629a'),null,pn);ar.rotation.z=Math.PI/2;ar.position.set(.09,(a-1)*.41,(b-1.5)*.415);const l=new T.Mesh(ca,lm);l.rotation.y=Math.PI/2;l.position.set(.122,(a-1)*.41,(b-1.5)*.415);pn.add(l)}
 const hg=glow(pn,[.35,0,0],5.2,'#ffeec0',.75),h2=glow(pn,[.4,0,0],[11,2.2],'#cfe0ff',.22);
 const hm=new T.MeshBasicMaterial({map:beamTex,color:C('#fff0c4'),transparent:true,opacity:.2,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,fog:false});const hz=new T.Mesh(new T.PlaneGeometry(1,1).translate(0,-.5,0),hm);hz.frustumCulled=false;GP.add(hz);
 torres.push({g,pn,lm,hg,h2,hz,hm,z,cab:V(-11+.3,h+.25,z)})}}
// enciende: K = [k0..k4] 0..1+ ; hz = fuerza de los haces
export function reflectores(K,o={}){torres.forEach((t,i)=>{const k=K[i];t.lm.color.set('#39436a').lerp(C('#fff8e2'),Math.min(1,k));t.hg.material.opacity=.62*Math.min(1.5,k);t.h2.material.opacity=.20*Math.min(1.5,k);t.hz.visible=k>.02;t.hm.opacity=(o.haz??.16)*k;const a=t.cab,d=V(o.dx??16,-9.5,-t.z*.35).normalize(),v=cam.position.clone().sub(a),x=d.clone().cross(v).normalize(),z=x.clone().cross(d);const m=new T.Matrix4().makeBasis(x,d.clone().negate(),z);t.hz.quaternion.setFromRotationMatrix(m);t.hz.position.copy(a);t.hz.scale.set(7.5,19,1);
  const l=luces[i];l.pos.set(-11,9,t.z);l.k=k*(o.kl??.27);U['uK'+i].value=l.k})}
/* ---------- barrio y cielo ---------- */
export const cieloN=dome(GP,{seed:12,stops:[[0,'#060a1e'],[.22,'#0c1536'],[.38,'#1a2756'],[.46,'#3a4a86'],[.495,'#7a6f96'],[.505,'#141d42'],[1,'#0a1026']],stars:420,clouds:[{n:90,y0:.10,y1:.42,r0:26,r1:80,sx:5,c:['#0d1536','#16204a','#1f2c5e'],a:.55},{n:60,y0:.36,y1:.48,r0:12,r1:36,sx:8,c:['#4a5590','#6a6594','#8a7a98'],a:.35}]});
const barrio=canvas(4096,1024,(x,w,h)=>{const r=rng(21);const lo=(y,a,s,c,win)=>{x.fillStyle=c;x.beginPath();x.moveTo(0,h);const f=i=>h*(y-a*(.55*Math.sin(i/w*TAU*2+s)+.3*Math.sin(i/w*TAU*5+s*2)+.15*Math.sin(i/w*TAU*11+s*3)));for(let i=0;i<=w;i+=8)x.lineTo(i,f(i));x.lineTo(w,h);x.fill();if(!win)return;
  // casitas apiladas en el cerro, con sus ventanas
  const N=win;for(let q=0;q<N;q++){const X=r()*w,top=f(X),Y=lp(top-6,h*.99,Math.pow(r(),1.15)),k=lp(.65,1.25,(Y-top)/(h-top+1)),bw=(34+r()*42)*k,bh=(26+r()*34)*k;const P=['#1b2550','#202b5a','#18214a','#2a2f5c','#26305f'];x.fillStyle=P[r()*P.length|0];x.fillRect(X,Y-bh,bw,bh);x.fillStyle='rgba(120,140,210,.16)';x.fillRect(X,Y-bh,bw,4*k);if(r()<.5){x.fillStyle='rgba(10,14,34,.6)';x.fillRect(X+bw*.1,Y-bh-8*k,bw*.35,8*k)}
   const nx=1+(r()*3|0),ny=1+(r()*2|0);for(let a=0;a<nx;a++)for(let b=0;b<ny;b++)if(r()<.62){const wx=X+bw*(.16+.72*(a+.1)/nx),wy=Y-bh*(.82-.42*b),ww=9*k,wh=11*k;const c=r()<.78?'#ffd48a':r()<.5?'#ffb56a':'#bfe0ff';x.globalAlpha=.35;puff(x,wx+ww/2,wy+wh/2,18*k,c,.55);x.globalAlpha=1;x.fillStyle=c;x.fillRect(wx,wy,ww,wh)}}};
 lo(.50,.20,1.2,'#1c2856',0);lo(.60,.17,3.1,'#151f48',620);lo(.80,.06,5,'#0f1838',240);
 // arboles y barda
 for(let i=0;i<150;i++){const X=r()*w,R=26+r()*44,Y=h*(.90+.03*r());x.fillStyle=['#0c1430','#0e1836','#0b1229'][r()*3|0];for(let q=0;q<5;q++){x.beginPath();x.arc(X+(r()-.5)*R*1.5,Y-R*.5-r()*R*.9,R*(.42+.3*r()),0,TAU);x.fill()}x.fillRect(X-4,Y-R*.4,8,R)}
 x.fillStyle='#0b1230';x.fillRect(0,h*.93,w,h*.07);});
barrio.wrapS=T.RepeatWrapping;
export const cerro=(()=>{const R=72,h=34,m=new T.Mesh(new T.CylinderGeometry(R,R,h,72,1,true),new T.MeshBasicMaterial({map:barrio,side:T.BackSide,transparent:true,depthWrite:false,fog:false}));m.position.y=h/2-2.2;m.renderOrder=-8;m.frustumCulled=false;GP.add(m);return m})();
// malla de alambre alrededor de la cancha
{const t=canvas(128,128,(x,w,h)=>{x.strokeStyle='#8fa0d8';x.lineWidth=7;x.beginPath();x.moveTo(0,0);x.lineTo(w,h);x.moveTo(w,0);x.lineTo(0,h);x.stroke()});t.wrapS=t.wrapT=T.RepeatWrapping;const mk=(w,p,ry)=>{const tt_=t.clone();tt_.repeat.set(w/.42,3.2/.42);tt_.needsUpdate=true;const m=new T.Mesh(new T.PlaneGeometry(w,3.2),new T.MeshBasicMaterial({map:tt_,transparent:true,opacity:.34,depthWrite:false,side:T.DoubleSide,fog:false}));m.position.set(...p);m.rotation.y=ry;m.renderOrder=-2;GP.add(m);const n=Math.round(w/4);for(let i=0;i<=n;i++){const q=new T.Mesh(new T.CylinderGeometry(.05,.05,3.4,8),mat(env,'#46537f'));const u=(i/n-.5)*w;q.position.set(p[0]+Math.cos(ry)*u,1.7,p[2]-Math.sin(ry)*u);GP.add(q)}};mk(60,[18,1.6,-13],0);mk(60,[18,1.6,14],Math.PI);mk(26,[-12.4,1.6,0],Math.PI/2)}
/* ---------- caja de la luz ---------- */
export const CAJA=V(7.6,0,-4.0);
export const caja=(()=>{const g=new T.Group();GP.add(g);g.position.copy(CAJA);const p=mesh(new T.CylinderGeometry(.055,.055,2.0,12),mat(env,'#5a678f'),inkMat(env,.013),g);p.position.set(0,1.0,-.12);const b=mesh(new T.BoxGeometry(.52,.70,.22),mat(env,'#c9a23a',{band:1}),inkMat(env,.014),g);b.position.set(0,1.30,0);const d=mesh(new T.BoxGeometry(.40,.56,.03),mat(env,'#2b335a',{band:1}),null,g);d.position.set(0,1.30,.115);const pa=g.pal=new T.Group();g.add(pa);pa.position.set(0,1.30,.14);const v=mesh(cone(.022,.022,.22,12),mat(env,'#dfe6ff'),inkMat(env,.008),pa);const k=mesh(new T.SphereGeometry(.05,16,12),mat(env,'#ff4b3a'),inkMat(env,.009),pa);k.position.y=.24;const r=g.led=new T.Mesh(new T.CircleGeometry(.028,14),new T.MeshBasicMaterial({color:C('#59ff8a')}));r.position.set(.13,1.52,.135);g.add(r);g.lg=glow(g,[.13,1.52,.15],.3,'#59ff8a',.8);
 const ray=canvas(128,128,x=>{x.fillStyle='#c9a23a';x.fillRect(0,0,128,128);x.fillStyle='#1c2340';x.beginPath();x.moveTo(72,14);x.lineTo(34,72);x.lineTo(60,72);x.lineTo(50,114);x.lineTo(94,52);x.lineTo(66,52);x.closePath();x.fill()});const q=new T.Mesh(new T.PlaneGeometry(.10,.10),new T.MeshBasicMaterial({map:ray}));q.position.set(-.13,1.50,.134);g.add(q);return g})();
// on: 1 = palanca arriba
export const palanca=on=>{caja.pal.rotation.x=lp(2.6,.25,on);caja.led.material.color.set(on>.5?'#59ff8a':'#ff5040');caja.lg.material.color.set(on>.5?'#59ff8a':'#ff5040')};
/* ---------- clima ---------- */
export const lluvia=new M.Streaks(S,{n:900,box:[9,9,9],vel:[1.2,-13,0],len:.42,w:.011,c:'#cfe0ff',op:.5}),nieve=new M.Streaks(S,{n:420,box:[9,8,9],vel:[.5,-1.1,.2],len:.03,w:.05,c:'#ffffff',op:.9,sway:.2,disc:true,add:false}),motas=new M.Streaks(S,{n:130,box:[9,6,8],vel:[.12,.05,.06],len:.02,w:.028,c:'#ffe9b0',op:.5,sway:.25,disc:true,seed:4});
