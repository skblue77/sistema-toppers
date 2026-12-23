// Lo que ya hizo: videos y fotos oficiales a pantalla completa, con el mismo formato (nombre, ano, linea chica).
// Los cuadros salen de clips.py (material de terceros: no se guarda en el repositorio).
import {T,W,H,V,C,cl,lp,ss,io,ou,inn,back,K,rng,noise,TAU,Z0,cam,orb,mat,sh,RUIDO,tex,lienzo,txt,op,esc,una,F,golpe,post} from '../motor.js';
import {E,CLIPS,B} from '../tiempos.mjs';
import {titulo,entra,polvo,escalaPuntos,NAR} from './historia.js';
const carga=u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>no(new Error('falta '+u));i.src=u});
const cache=new Map();
export async function foto(n,mip){if(cache.has(n))return cache.get(n);const im=await carga('clips/'+n);const t=new T.Texture(im);t.generateMipmaps=!!mip;t.minFilter=mip?T.LinearMipmapLinearFilter:T.LinearFilter;t.anisotropy=8;t.needsUpdate=true;if(!mip){const v=[...cache.keys()].filter(k=>/^\d/.test(k));if(v.length>3){cache.get(v[0]).dispose();cache.delete(v[0])}}cache.set(n,t);return t}
const cuadro=t=>String(Math.min(1279,Math.max(680,Math.round(t*30)))).padStart(4,'0')+'.jpg';
let ahora=null;
export const pideClip=async t=>{ahora=await foto(cuadro(t))};
// lente: el video va en un plano al fondo y el nombre flota delante
const pantalla=(z=-420)=>{const u={t:{value:null},ab:{value:.8},ar:{value:0},lu:{value:1},sat:{value:1}};const m=new T.Mesh(new T.PlaneGeometry(1080,1920),sh('uniform sampler2D t;uniform float ab,ar,lu,sat;void main(){vec3 c=texture2D(t,u).rgb;float g=dot(c,vec3(.3,.59,.11));c=mix(vec3(g),c,sat)*lu;gl_FragColor=vec4(c,1.);}',u));m.position.z=z;m.scale.setScalar((Z0-z)/Z0*1.09);m.u=u;return m};
// sombra suave detras del texto: el texto se lee sobre cualquier imagen
const velo=()=>{const m=new T.Mesh(new T.PlaneGeometry(1500,2300),sh('uniform float a,b;void main(){float y=(u.y-.5)*2300.;float k=smoothstep(20.,-360.,y)*(1.-.30*smoothstep(-620.,-1000.,y));float s=smoothstep(560.,1010.,y)*b;k=1.-(1.-k*a)*(1.-s*.5);gl_FragColor=vec4(0.,0.,0.,k);}',{a:{value:.78},b:{value:.6}}));m.position.z=-60;m.renderOrder=3;return m};
function bloque(nom,ano,sub,o={}){const s=esc().fondo('#000'),p=pantalla(),v=velo(),t=titulo(nom,ano,{s:o.s||200,y:o.y??-318,z:40,sub,ss:50,sw:600,cs:'#ffffff',ca:'#ff7a50',som:26,somC:'rgba(0,0,0,.55)',da:74,ds:84});s.add(p,v,t);return{s,p,v,t}}
// golpe de camara en cada corte: entra de cerca y se asienta
const cortes=[...CLIPS,E.marte,E.robots,E.lento,E.bosque,E.puente,E.codigo].sort((a,b)=>a-b);
const desde=t=>{let c=E.marte;for(const x of cortes)if(x<=t+1e-6)c=x;return c};
function vuelo(t,ini,semilla,o={}){const c=desde(t),e=t-c,g=t-ini,k=Math.exp(-e*8),r=rng(Math.round(c*30)+semilla),sx=r()<.5?-1:1,sy=r()<.5?-1:1;const f=o.f??1;
 orb({x:noise(t*.9,1)*7,y:noise(t*.8,2)*7,yaw:(sx*.055*k+Math.sin(g*.55+semilla)*.022)*f,pit:(sy*.035*k+Math.cos(g*.47+semilla)*.014)*f,rol:(sx*.035*k+Math.sin(g*.4)*.006)*f,d:1-.085*k*f-Math.min(.05,e*.018)-golpe(t)*.008});
 post.zoom=.075*Math.exp(-e*15)*f;post.flash=(o.fl??.22)*Math.exp(-e*20);post.ca=.7+1.6*k;post.bloom=.22;post.bt=.86;post.vig=.38;post.grain=.024;return{e,c}}

/* ---------- Mars ---------- */
const GLOBO=`uniform sampler2D t;uniform float a,on;uniform vec3 L;void main(){vec2 p=(u-.5)*2.*1.12;float r=length(p);vec3 c=vec3(0.);float al=0.;if(r<1.){vec3 n=vec3(p,sqrt(1.-r*r));float s=sin(a),k=cos(a);vec3 m=vec3(n.x*k+n.z*s,n.y,-n.x*s+n.z*k);vec2 q=m.xy;float d=length(q);if(m.z<.02){q=normalize(q+1e-5)*(1.-max(0.,.02));}q*=min(1.,.988/max(d,1e-4)*1.);vec3 x=texture2D(t,q*.4952+.5).rgb;float li=dot(n,L);float lu=smoothstep(-.10,.75,li);float bo=pow(1.-n.z,3.);c=pow(x,vec3(1.12))*lu*1.75+vec3(1.,.58,.36)*bo*smoothstep(-.1,.7,li)*.85;al=smoothstep(1.,.994,r);c*=al;}
 float h=exp(-max(0.,r-1.)*26.)*step(1.,r)*smoothstep(-.35,.8,dot(normalize(vec3(p,.0)+1e-5),L));c+=vec3(1.,.48,.26)*h*.42;gl_FragColor=vec4(c*on,al);}`;
let globo;
const mMarte=una(()=>{const b=bloque('Mars','2025','the first AI-planned drive\non another planet',{s:230,y:-300});const g=new T.Mesh(new T.PlaneGeometry(1000,1000),sh(GLOBO,{t:{value:globo},a:{value:0},on:{value:1},L:{value:V(-.62,.34,.70).normalize()}}));g.renderOrder=2;b.s.add(g);const r=rng(77),n=2400;const e=polvo(n,(p,c)=>{for(let i=0;i<n;i++){p[i*3]=(r()-.5)*9000;p[i*3+1]=(r()-.5)*13000;p[i*3+2]=-1500-r()*5000;const l=.15+r()*r()*1.1;c[i*4]=l;c[i*4+1]=l*.93;c[i*4+2]=l*.88;c[i*4+3]=.8+r()*r()*2.4}},{ta:4.2});e.renderOrder=1;b.s.add(e);
 // foto con relieve: lo de abajo esta mas cerca, asi la camara la recorre de verdad
 const fm=new T.PlaneGeometry(1080,1920,40,70),rel=new T.ShaderMaterial({uniforms:{t:{value:null},h:{value:.8},z:{value:300},lu:{value:1}},vertexShader:'uniform float h,z;varying vec2 u;void main(){u=uv;float d=smoothstep(h,0.,uv.y);vec3 p=position;float zz=-520.+z*d;p.xy*=('+Z0.toFixed(1)+'-zz)/'+Z0.toFixed(1)+'*1.11;p.z=zz;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}',fragmentShader:'uniform sampler2D t;uniform float lu;varying vec2 u;void main(){gl_FragColor=vec4(texture2D(t,u).rgb*lu,1.);}',depthTest:false,depthWrite:false,transparent:true});const f=new T.Mesh(fm,rel);f.renderOrder=0;f.frustumCulled=false;b.s.add(f);return{...b,g,e,f}});
const FOT=[[B(37),B(38),'m1.jpg',1.1,420,1.12],[B(38),B(39),'m2.jpg',.92,360,1.02],[B(39),B(40),'m6.jpg',.7,420,1.05]];
export const preMarte=async t=>{globo=globo||await foto('marte.png',1);const f=FOT.find(f=>t>=f[0]-1e-6&&t<f[1]-1e-6);if(f)ahora=await foto(f[2],1);else if(t>=B(34)-1e-6)await pideClip(t)};
export function marte(t){const m=mMarte(),e=t-E.marte,f=FOT.find(f=>t>=f[0]&&t<f[1]),pl=t<B(34);m.g.visible=m.e.visible=pl;m.f.visible=!!f;m.p.visible=!pl&&!f;m.v.material.uniforms.a.value=pl?.55:.80;m.v.material.uniforms.b.value=pl?0:.6;entra(m.t,e,{de:1.4,ts:.55});
 if(pl){escalaPuntos(m.e);const k=ou(e/.8),q=inn(cl((e-1.0)/.334));m.g.material.uniforms.a.value=-.30+e*.24;m.g.position.set(0,250,-80);m.g.scale.setScalar(lp(2.4,1.12,k)+e*.05+q*3.2);m.g.rotation.z=.12;orb({x:0,y:0,yaw:lp(.2,0,k),rol:lp(-.25,-.02,k)+e*.02,d:lp(1.2,1,k)-golpe(t)*.012});post.flash=.45*Math.exp(-e*13);post.flashC.set('#ffc9ae');post.zoom=q*.12;post.bloom=.5;post.bt=.68;post.vig=.4;post.grain=.032}
 else{const q=vuelo(t,E.marte,3,{fl:.2});if(f){m.f.material.uniforms.t.value=ahora;m.f.material.uniforms.h.value=f[3];m.f.material.uniforms.z.value=f[4];m.f.material.uniforms.lu.value=f[5];const a=q.e/(2/3),s=f[2]=='m2.jpg'?-1:1;cam.position.x+=s*lp(-46,60,a);cam.position.y+=lp(26,-34,a);cam.position.z-=lp(0,120,ou(a));cam.updateMatrixWorld()}else m.p.u.t.value=ahora;
  const s=(E.robots-t);if(s<.12)post.zoom=inn(1-s/.12)*.12}
 return{scene:m.s}}

/* ---------- los otros cuatro ---------- */
const plano=(f,ini,fin,sem,o={})=>t=>{const m=f(),e=t-ini;m.p.u.t.value=ahora;entra(m.t,e,{de:1.4,ts:.25});vuelo(t,ini,sem,o);if(m.extra)m.extra(t,e);const s=fin-t;if(s<.12&&!o.sinSalida)post.zoom=Math.max(post.zoom,inn(1-s/.12)*.12);return{scene:m.s}};
export const robots=plano(una(()=>bloque('Robots','2026','controlled by Claude',{s:214})),E.robots,E.lento,5);
export const lento=plano(una(()=>bloque('Not filmed','2026','Claude simulated this',{s:196,y:-318})),E.lento,E.bosque,8,{fl:.16});
const ESCALA=[[52,'100 meters'],[53,'1 meter'],[54,'1 centimeter'],[55,'0.1 nanometers'],[56,'1 centimeter'],[57,'100 meters']];
export const bosque=plano(una(()=>{const b=bloque('Not a forest','2026','it’s all code',{s:164,y:-346});const L=ESCALA.map(([n,s])=>{const m=lienzo(620,110,x=>{x.font=F.m(46,600);const w=x.measureText(s).width+64;x.fillStyle='rgba(8,8,8,.62)';x.beginPath();x.roundRect(310-w/2,8,w,92,46);x.fill();x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.fillText(s,310,57)},{y:-22,z:60,ro:6,k:2});b.s.add(m);return m});b.extra=t=>L.forEach((m,i)=>{const a=B(ESCALA[i][0]),z=i<5?B(ESCALA[i+1][0]):E.puente;m.visible=t>=a&&t<z;if(m.visible){op(m,cl((t-a)/.08+.3));m.scale.setScalar(lp(1.25,1,ou((t-a)/.25)))}});return b}),E.bosque,E.puente,11,{f:.55,fl:.10});
export const puente=plano(una(()=>bloque('Not a photo','2026','Claude built it with\na mouse and keyboard',{s:172,y:-300})),E.puente,E.codigo,14,{fl:.18});
