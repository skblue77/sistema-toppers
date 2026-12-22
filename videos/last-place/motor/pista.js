// El circuito: una linea central con rectas y curvas; todo se coloca por (s = metros recorridos, o = metros a la derecha del centro)
import * as M from './motor.js';import {T,V,C,cl,lp,ss,TAU,mat,inkMat,glow,plane,flat,canvas,rng,cam,softDisc,beamTex,blob} from './motor.js';import {Fusion,placa,curva,M4} from './piezas.js';import {dome,puff} from './mundo.js';
export const S0=0;                       // linea de salida y meta
const INI=-420,TR=[[1120,0],[120,95],[230,0],[110,-85],[420,0],[104,60],[560,0]];
const K_=[];for(const[l,r]of TR)for(let i=0;i<l;i++)K_.push(r?1/r:0);const suave=(a,w)=>a.map((_,i)=>{let s=0,n=0;for(let j=-w;j<=w;j++){const v=a[cl(i+j,0,a.length-1)];const k=1+Math.cos(Math.PI*j/(w+1));s+=v*k;n+=k}return s/n});
export const KU=suave(K_,24);const N=KU.length,TB=[];{let x=INI,z=0,h=0;for(let i=0;i<N;i++){TB.push([x,z,h]);const m=h+KU[i]/2;x+=Math.cos(m);z+=Math.sin(m);h+=KU[i]}}
export const LARGO=N+INI-2;
const en=s=>{const u=cl(s-INI,0,N-2),i=Math.floor(u),t=u-i,a=TB[i],b=TB[i+1];return[lp(a[0],b[0],t),lp(a[1],b[1],t),lp(a[2],b[2],t)]};
export const rumbo=s=>-en(s)[2];         // giro en y para mirar hacia adelante
export const pos=(s,o=0,y=0)=>{const[x,z,h]=en(s);return V(x-Math.sin(h)*o,y,z+Math.cos(h)*o)};
export const matr=(s,o,y=0,g=0,e=1)=>{const p=pos(s,o,y);return M4([p.x,p.y,p.z],[0,rumbo(s)+g,0],e)};
export const curvaEn=s=>KU[cl(Math.round(s-INI),0,N-1)];
export const CURVAS={c1:700,c2:1050,ultima:1580};   // donde empieza cada curva
/* ---------- escena, luz y clima ---------- */
export const S=new T.Scene(),G=new T.Group();S.add(G);
const CH=[],reg=(o,s,ld,l=45,det=0)=>{const c=pos(s,0);CH.push({o,c,ld,l,det});return o};
export const lado={izq:true,der:true,lejos:300};S.background=C('#0c1226');
export const env=M.Env({amb:'#c6d0f4',shade:'#5a669e',L:[.25,.85,.45],rim:'#8fb6ff',rimD:[-.6,.6,-.5],fog:'#222d57',fn:60,ff:260,ink:'#05070f'});env.uGlo={value:C('#bcd4ff')};
export const envP=env;
const D1=dome(G,{seed:31,stops:[[0,'#070b1c'],[.25,'#0f1735'],[.40,'#1d2a56'],[.47,'#31406f'],[.495,'#5a5f8c'],[.505,'#2a3560'],[1,'#141b36']],clouds:[{n:120,y0:.06,y1:.40,r0:26,r1:90,sx:5,c:['#0b1026','#121a38','#1a2448'],a:.7},{n:60,y0:.26,y1:.46,r0:12,r1:36,sx:9,c:['#33416f','#27335d'],a:.5}]});
const D2=dome(G,{seed:32,stops:[[0,'#3a4f9a'],[.20,'#6a6fb4'],[.34,'#c0809f'],[.42,'#ff9d6c'],[.475,'#ffc777'],[.50,'#ffe7ae'],[.52,'#c98a78'],[1,'#5a4a6a']],sun:[.5,.462,'#ffc05c',46,'#fff7dc'],clouds:[{n:70,y0:.10,y1:.40,r0:16,r1:50,sx:7,c:['#ff9f86','#ffc08a','#e07f94'],a:.42},{n:50,y0:.05,y1:.30,r0:20,r1:60,sx:6,c:['#7a6fb0','#a47aa8'],a:.4}]});
D2.renderOrder=-9;D2.material.opacity=0;D1.scale.setScalar(2);D2.scale.setScalar(2);cam.far=460;
// cerros y ciudad, lejos
const horT=(seed,f)=>canvas(4096,512,(x,w,h)=>{const r=rng(seed);x.fillStyle='#fff';if(f){let q=0;while(q<w){const b=40+r()*90,a=(.18+.6*r()*r())*h;x.fillRect(q,h-a,b,a);if(r()>.7)x.fillRect(q+b*.45,h-a-40,4,40);for(let i=q+7;i<q+b-10;i+=13)for(let j=h-a+10;j<h-40;j+=18)if(r()>.66){x.fillStyle=r()>.5?'#ffdf9c':'#bfe0ff';x.fillRect(i,j,6,8);x.fillStyle='#fff'}q+=b+r()*30}}else{x.beginPath();x.moveTo(0,h);for(let i=0;i<=w;i+=8){const u=i/w*TAU;x.lineTo(i,h*(.62-.16*Math.sin(u*3+seed)-.09*Math.sin(u*7+seed*2)-.05*Math.sin(u*17)-.02*Math.sin(u*41)))}x.lineTo(w,h);x.fill()}});
const lejos=[[330,70,'#1a2244','#a86a78',0,3],[300,54,'#141b38','#6d4a68',1,4]].map(([R,h,c1,c2,f,sd],i)=>{const g=new T.CylinderGeometry(R,R,h,64,1,true),t=horT(sd,f);t.wrapS=T.RepeatWrapping;const m=new T.Mesh(g,new T.MeshBasicMaterial({map:t,color:C(c1),side:T.BackSide,transparent:true,depthWrite:false,fog:false}));m.renderOrder=-8+i;m.frustumCulled=false;m.userData={c1:C(c1),c2:C(c2),h};G.add(m);return m});
/* ---------- piso: asfalto mojado, lineas, pianos, reflejo ---------- */
const PV=`attribute vec4 dat;varying vec4 vD;varying vec3 vW;void main(){vD=dat;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
const PF=`uniform sampler2D uRef,uNoi;uniform vec2 uRes;uniform float uWet,uT,uFogN,uFogF,uPR0,uPR1,uPR2,uFar,uLuz,uSol;uniform vec3 uAsf,uFue,uPas,uFogC,uAmb,uP0,uP1,uP2,uPC0,uPC1,uPC2,uSolC;varying vec4 vD;varying vec3 vW;
float br(float e0,float e1,float x,float w){return smoothstep(e0-w,e0+w,x)*(1.-smoothstep(e1-w,e1+w,x));}
vec3 pl(vec3 P,vec3 c,float r){vec3 d=P-vW;float a=clamp(1.-length(d)/r,0.,1.);return c*a*a;}
void main(){float s=vD.x,o=vD.y,a=abs(o);float wo=max(fwidth(o),.004),wsx=max(fwidth(s),.004);
 float n1=texture2D(uNoi,vec2(s,o)*.031).r,n2=texture2D(uNoi,vec2(s*.19,o*.41)).g,n3=texture2D(uNoi,vec2(s*.012,o*.05)).b;
 float lod=clamp(1.-wsx*1.4,0.,1.);
 vec3 c=uAsf*(.86+.22*n1+.16*(n2-.5)*lod);c*=1.-.20*exp(-pow((o-vD.w)/1.5,2.));                 // huella de caucho
 float fuera=smoothstep(7.95-wo,7.95+wo,a);vec3 f=uFue*(.9+.16*n1);float fr=fract((s+o*1.0)/9.);f=mix(f,f*vec3(.78,.86,1.18),smoothstep(.5-wsx/9.,.5+wsx/9.,fr)*.55);
 f=mix(f,uPas*(.75+.5*n1+.25*(n2-.5)*lod),smoothstep(13.5-wo,13.5+wo,a));c=mix(c,f,fuera);
 float pint=0.;
 float k=vD.z;float ped=br(6.95,7.95,a,wo)*smoothstep(.15,.3,k);float st=fract(s/2.4);float rj=smoothstep(.5-wsx/2.4,.5+wsx/2.4,st)*(1.-smoothstep(1.-wsx/2.4,1.,st));vec3 pc=mix(vec3(.93,.93,.96),vec3(.83,.10,.13),mix(rj,.5,clamp(wsx*.55,0.,1.)));c=mix(c,pc,ped);
 float bl=br(6.72,6.92,a,wo);c=mix(c,vec3(.90,.92,.98),bl*.94);pint=max(ped,bl);
 // salida/meta a cuadros y cajones de la grilla
 float qx=(s)/.55,qo=o/.55;float ch=step(.5,fract((floor(qx)+floor(qo))*.5));c=mix(c,mix(vec3(.05),vec3(.95),ch),br(0.,1.65,s,wsx)*step(a,6.72));
 for(int i=0;i<2;i++){float sd=i==0?-1.:1.,g=s+6.+(i==0?0.:8.),m=mod(g+8.,16.)-8.;if(s<-2.&&s>-170.){float x=o-sd*3.0;float fr2=br(-.10,.10,m,wsx)*step(abs(x),1.45);float la=br(1.30,1.45,abs(x),wo)*br(-2.2,.1,m,wsx);c=mix(c,vec3(.92),max(fr2,la)*.9);}}
 // focos cada 45 m
 float fo=mod(s+22.5,45.)-22.5;float ch2=exp(-fo*fo/190.)*(.55+.45*exp(-pow((a-9.)/9.,2.)));vec3 L=uAmb*(1.+uLuz*(ch2*1.15-.25));
 vec3 lz=pl(uP0,uPC0,uPR0)+pl(uP1,uPC1,uPR1)+pl(uP2,uPC2,uPR2);
 vec3 col=c*(L*(1.-.42*uWet)+lz);
 // reflejo
 vec3 Vv=normalize(cameraPosition-vW);float fres=pow(1.-clamp(Vv.y,0.,1.),2.2);float ch3=smoothstep(.50,.66,n3)*.8+.2;
 vec2 uv=gl_FragCoord.xy/uRes;float dist=length(cameraPosition-vW);vec2 nn=vec2(n2-.5,n1-.5);float rug=mix(1.,.28,ch3);vec2 of=vec2(nn.x*.010,nn.y*.030)*rug*lod;vec3 R=vec3(0.);float bw=.013*rug+.004;R+=texture2D(uRef,uv+of).rgb*.32;R+=texture2D(uRef,uv+of+vec2(.001,bw)).rgb*.22;R+=texture2D(uRef,uv+of-vec2(.001,bw)).rgb*.22;R+=texture2D(uRef,uv+of+vec2(-.002,bw*2.3)).rgb*.12;R+=texture2D(uRef,uv+of-vec2(-.002,bw*2.3)).rgb*.12;
 float rk=uWet*mix(.20,.92,fres)*mix(.62,1.,ch3)*(1.-.35*pint)*mix(1.,.55,smoothstep(13.,14.,a));col=mix(col,R,clamp(rk,0.,.90));
 // sol rasante
 col+=uSolC*uSol*pow(max(0.,1.-Vv.y),6.)*.35;
 col=mix(col,uFogC,smoothstep(uFogN,uFogF,dist));gl_FragColor=vec4(col,1.);}`;
const noiT=(()=>{const n=256,d=new Uint8Array(n*n*4),r=rng(77);const G_=[8,32,16].map((q,k)=>{const a=[];for(let i=0;i<q*q;i++)a.push(r());return[q,a]});const v=(q,a,x,y)=>{const X=x*q/n,Y=y*q/n,i=Math.floor(X),j=Math.floor(Y),f=X-i,g=Y-j,u=f*f*(3-2*f),w=g*g*(3-2*g),A=(p,o)=>a[((p%q+q)%q)+((o%q+q)%q)*q];return lp(lp(A(i,j),A(i+1,j),u),lp(A(i,j+1),A(i+1,j+1),u),w)};for(let y=0;y<n;y++)for(let x=0;x<n;x++){const k=(y*n+x)*4;d[k]=255*(v(G_[0][0],G_[0][1],x,y)*.6+v(G_[2][0],G_[2][1],x,y)*.4);d[k+1]=255*(v(G_[1][0],G_[1][1],x,y)*.6+r()*.4);d[k+2]=255*(v(G_[0][0],G_[0][1],x,y)*.7+v(G_[2][0],G_[2][1],x,y)*.3);d[k+3]=255}const t=new T.DataTexture(d,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t})();
export const pU={...env,uRef:{value:null},uNoi:{value:noiT},uRes:{value:new T.Vector2(1,1)},uWet:{value:1},uT:{value:0},uAsf:{value:C('#4a5270')},uFue:{value:C('#5b678f')},uPas:{value:C('#24435a')},uLuz:{value:1},uSol:{value:0},uSolC:{value:C('#ffb866')},uFar:{value:1}};
export const piso=(()=>{const O=[-90,-14,-8,-6.9,-5,0,5,6.9,8,14,90],p=[],d=[],ix=[];let r=0;for(let s=INI;s<=LARGO;s+=3){const k=curvaEn(s),ap=cl(-k*420,-4.6,4.6);const kk=Math.max(...[-30,-15,0,15,30].map(q=>Math.abs(curvaEn(s+q))));for(const o of O){const q=pos(s,o,0);p.push(q.x,0,q.z);d.push(s,o,cl(kk*130),-ap)}if(r)for(let j=0;j<O.length-1;j++){const a=(r-1)*O.length+j,b=a+1,c=a+O.length,e=c+1;ix.push(a,b,c,b,e,c)}r++}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('dat',new T.Float32BufferAttribute(d,4));g.setIndex(ix);const m=new T.Mesh(g,new T.ShaderMaterial({uniforms:pU,vertexShader:PV,fragmentShader:PF,side:T.DoubleSide}));m.frustumCulled=false;S.add(m);return m})();
/* ---------- lo que hay a los lados ---------- */
const gente=(sd,arr=0,w=2048,h=1024)=>canvas(w,h,(x)=>{const r=rng(sd);x.fillStyle='#1b2036';x.fillRect(0,0,w,h);const f=10,al=h/f,P=['#d9583f','#e8b04a','#4d7fd0','#e9e4da','#5aa587','#a45cb8','#ff8a3a','#c9ced8','#3f4c7a','#f0d7a0'];for(let i=0;i<f;i++){x.fillStyle=i%2?'#262d49':'#212741';x.fillRect(0,i*al,w,al);for(let q=-10;q<w;){const b=al*(.40+.08*r());if(r()>.10){const X=q+b*.5,Y=i*al+al*(.44+.10*r())-(arr?al*.10*(r()>.45):0*r()),R=al*.17;x.lineWidth=5;x.strokeStyle='#0a0d18';x.fillStyle=P[r()*P.length|0];x.beginPath();x.ellipse(X,Y+R*2.5,R*1.55,R*1.7,0,Math.PI,0);x.lineTo(X+R*1.55,i*al+al);x.lineTo(X-R*1.55,i*al+al);x.closePath();x.stroke();x.fill();if(r()>(arr?.28:.72)){x.beginPath();x.moveTo(X-R*1.2,Y+R*1.8);x.lineTo(X-R*1.9,Y-R*1.3);x.moveTo(X+R*1.2,Y+R*1.8);x.lineTo(X+R*1.9,Y-R*1.5);x.lineWidth=12;x.stroke();x.lineWidth=6;x.strokeStyle='#e8dcc6';x.stroke();x.lineWidth=5;x.strokeStyle='#0a0d18'}x.fillStyle='#efe6d3';x.beginPath();x.arc(X,Y,R,0,TAU);x.stroke();x.fill()}q+=b}}});
const gT=[gente(3),gente(3,1)];gT.forEach(t=>{t.wrapS=T.RepeatWrapping});
const alam=canvas(256,256,(x,w,h)=>{x.strokeStyle='rgba(190,205,240,.8)';x.lineWidth=3;for(let i=0;i<=8;i++){x.beginPath();x.moveTo(i*32,0);x.lineTo(i*32,h);x.stroke();x.beginPath();x.moveTo(0,i*32);x.lineTo(w,i*32);x.stroke()}});alam.wrapS=alam.wrapT=T.RepeatWrapping;
const letras=(s,b,c)=>canvas(1024,128,(x,w,h)=>{x.fillStyle=b;x.fillRect(0,0,w,h);x.fillStyle=c;x.font='italic 900 92px Inter';x.textAlign='center';x.textBaseline='middle';x.letterSpacing='6px';x.fillText(s,w/2,h/2+6)});
const AV=[['KEEP GOING','#1d2344','#fff3df'],['FAITH','#ff7a1c','#fff7ea'],['NEVER QUIT','#e9ecf6','#1d2344'],['ONE MORE LAP','#1c5b8a','#eaf6ff'],['DREAM BIG','#c23340','#fff0e6']].map(a=>mat(env,'#ffffff',{map:letras(...a),band:1,side:T.DoubleSide}));
const tira=(s0,s1,o,y0,y1,m,rep,o2=o,ds=6)=>{const p=[],u=[],n=[],ix=[];let i=0;for(let s=s0;s<=s1+.01;s+=ds){const a=pos(s,o,y0),b=pos(s,o2,y1);p.push(a.x,a.y,a.z,b.x,b.y,b.z);u.push((s-s0)/rep,0,(s-s0)/rep,1);const h=rumbo(s),sg=o>0?-1:1;for(let k=0;k<2;k++)n.push(Math.sin(h)*sg,.2,Math.cos(h)*sg);if(i)ix.push(i*2-2,i*2-1,i*2,i*2-1,i*2+1,i*2);i++}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setIndex(ix);const q=new T.Mesh(g,m);G.add(q);return q};
export const luces=[];const TROZO=60;
// una tribuna llena de gente, para tomas sueltas
export const llena=(s0,s1,o,y0,y1,o2,rep=34)=>tira(s0,s1,o,y0,y1,mGente[0],rep,o2,15);
export const malla=k=>{mAla.opacity=.30*k};
const mGente=[mat(env,'#ffffff',{map:gT[0],soft:1,side:T.DoubleSide,glow:.30})],mAla=new T.MeshBasicMaterial({map:alam,transparent:true,opacity:.30,depthWrite:false,side:T.DoubleSide});
// muro con caucho/colores, postes, vallas
export const muroEn=(s,ld)=>{const k=curvaEn(s),kk=Math.abs(k)>.002;return ld*(Math.sign(k)==-ld&&kk?19:(s>-300&&s<430)?10.4:12.2)};   // por fuera de la curva hay escapatoria
{const oS=[-1,1].map(ld=>{const a=[];for(let s=INI;s<=LARGO;s++)a.push(muroEn(s,ld));return suave(a,26)});const mu=(s,ld)=>oS[ld>0?1:0][cl(Math.round(s-INI),0,oS[0].length-1)];
 const pm=(s,ld,y=0,g=0,e=1)=>matr(s,mu(s,ld),y,g,e);
 for(let c=INI+20;c<LARGO-TROZO;c+=TROZO)for(const ld of[-1,1]){const F=new Fusion();{for(let s=c;s<c+TROZO;s+=4){const k=Math.abs(curvaEn(s))>.003;if(k&&Math.sign(curvaEn(s))==-ld){for(let i=0;i<4;i++)for(let j=0;j<2;j++)F.add(new T.CylinderGeometry(.36,.36,.52,14),(Math.floor((s-INI)/4)+j)%2?'#d8dbe6':'#c02c38',{m:pm(s+i*1.0,ld).multiply(M4([0,.28+j*.53,ld*-.2])),ink:1})}
   F.add(new T.BoxGeometry(4.02,1.0,.34),(Math.round((s-INI)/4)%2)?'#8d96b8':'#a3abc8',{m:pm(s+2,ld).multiply(M4([0,.5,ld*.35]))});F.add(new T.BoxGeometry(.12,3.6,.12),'#59627f',{m:pm(s,ld).multiply(M4([0,2.6,ld*.40]))});F.add(new T.BoxGeometry(.10,1.0,.10),'#59627f',{m:pm(s,ld).multiply(M4([0,4.72,ld*.05],[ld*-.72,0,0]))})}
   for(const y of[1.9,3.0,4.3])F.add(new T.BoxGeometry(4.02*15,.045,.045),'#8f9ac0',{m:pm(c+30,ld).multiply(M4([0,y,ld*.40])),ink:0})}
  const recta=Math.max(...[0,15,30,45,60].map(q=>Math.abs(curvaEn(c+q))))<.0004;if(!recta)F.P=F.P.filter(q=>q.ink||q.g.parameters?.width<10);reg(F.mesh(env,{ink:.018},G),c+30,ld)}
 for(const ld of[-1,1])for(let s=INI+20;s<LARGO-80;s+=60){const p=[],u=[],n=[],ix=[];for(let i=0;i<=15;i++){const q=s+i*4,a=pos(q,mu(q,ld)+ld*.40,1),b=pos(q,mu(q,ld)+ld*.40,4.4);p.push(a.x,a.y,a.z,b.x,b.y,b.z);u.push(i*4/1.4,0,i*4/1.4,3.4/1.4);n.push(0,0,1,0,0,1);if(i)ix.push(i*2-2,i*2-1,i*2,i*2-1,i*2+1,i*2)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setIndex(ix);const m=new T.Mesh(g,mAla);m.renderOrder=2;G.add(m);reg(m,s+30,ld,45,1);
  // letreros sobre el muro
  for(let i=0;i<5;i++){const q=s+6+i*12;if(Math.abs(curvaEn(q))>.002)continue;const b=new T.Mesh(new T.PlaneGeometry(8.6,.78),AV[(Math.floor((q-INI)/12)+(ld>0?2:0))%5]);b.applyMatrix4(pm(q,ld).multiply(M4([0,.52,ld*.16],[0,ld>0?Math.PI:0,0])));G.add(b);reg(b,q,ld,6)}}
 // focos altos
 const Fo=new Fusion();Fo.add(new T.CylinderGeometry(.14,.24,15,10),'#4a5270',{p:[0,7.5,0]});Fo.caja(3.4,1.3,.35,'#39405c',[0,15.2,-.3]);for(let i=0;i<4;i++)for(let j=0;j<2;j++)Fo.add(new T.CylinderGeometry(.27,.27,.12,14),'#f3f8ff',{p:[-1.2+i*.8,14.92+j*.6,-.53],r:[Math.PI/2,0,0],glow:1,ink:0});
 for(const ld of[-1,1])for(let s=-405;s<LARGO-40;s+=45){{const L=[];const o=mu(s,ld)+ld*(ld<0&&s>-170&&s<260?25:3.4);L.push(matr(s,o,0,ld>0?0:Math.PI));const p=pos(s,o-ld*.6,15.2);const g=glow(G,[p.x,p.y,p.z],13,'#cfe2ff',.55);const h=glow(G,[p.x,p.y,p.z],34,'#7fa8ff',.16);luces.push(g,h);reg(g,s,ld,20);reg(h,s,ld,20);reg(Fo.varias(env,L,{ink:.016},G),s,ld,20)}}
 // arboles
 const A=new Fusion(),r=rng(12);A.add(new T.CylinderGeometry(.16,.24,2.6,6),'#3b3146',{p:[0,1.3,0]});for(let k=0;k<4;k++)A.add(new T.IcosahedronGeometry(1.35+r()*.7,2),['#35607a','#3f6e84','#2d5470'][k%3],{p:[(r()-.5)*2.2,3.3+r()*1.9,(r()-.5)*1.8]});const TA=new Map(),pt=(s,ld,m)=>{const k=Math.floor(s/90)*ld*2+(ld>0?1:0);(TA.get(k)||TA.set(k,{s:Math.floor(s/90)*90+45,ld,L:[]}).get(k)).L.push(m)};for(let s=300;s<LARGO-20;s+=7){for(const ld of[-1,1]){if(ld<0&&s<430)continue;if(ld>0&&s<470)continue;const o=mu(s,ld)+ld*(6+r()*16);pt(s,ld,matr(s,o,-.1,r()*6,.8+r()*.75))}}for(let s=-415;s<-280;s+=6)for(const ld of[-1,1])pt(s,ld,matr(s,ld*(18+r()*14),-.1,r()*6,.9+r()*.7));for(const q of TA.values())reg(A.varias(env,q.L,{ink:.022},G),q.s,q.ld,75,1)}
// tribuna principal (izquierda) y otra en la ultima curva
const trozoT=(s0,s1,o,ld)=>{const F=new Fusion();for(let s=s0;s<s1;s+=15){F.add(new T.CylinderGeometry(.16,.16,12.6,8),'#58618a',{m:matr(s,o+ld*17,6.3)});F.add(new T.BoxGeometry(.3,.5,20),'#4b547a',{m:matr(s,o+ld*9,13.0,0).multiply(M4([0,0,0],[ld*.10,0,0]))})}
 for(let s=s0;s<s1;s+=15){F.add(new T.BoxGeometry(15.05,.35,21),'#39426a',{m:matr(s+7.5,o+ld*9,13.5).multiply(M4([0,0,0],[ld*.10,0,0]))});F.add(new T.BoxGeometry(15.05,.5,.4),'#dfe6ff',{m:matr(s+7.5,o-ld*1.5,12.2),glow:.75});F.add(new T.BoxGeometry(15.05,1.5,.4),'#2b3358',{m:matr(s+7.5,o,.75)})}
 reg(F.mesh(env,{ink:.02},G),(s0+s1)/2,ld,45)};
const tribuna=(s0,s1,o,ld)=>{for(let z=s0;z<s1;z+=60)trozoT(z,Math.min(z+60,s1),o,ld);for(let s=s0;s<s1;s+=45)reg(tira(s,Math.min(s+45,s1),o+ld*.3,1.4,9.4,mGente[0],34,o+ld*16.5,15),s+22,ld)};
tribuna(-160,245,-14.5,-1);tribuna(1470,1575,-17,-1);
// el publico salta: k alterna entre los dos cuadros
export const publico=k=>{mGente[0].uniforms.uMap.value=gT[k&1]};
// pits (derecha)
for(let z=-150;z<240;z+=60){const F=new Fusion();for(let s=z;s<z+60&&s<240;s+=10){F.add(new T.BoxGeometry(10.05,4.2,8),'#6d77a0',{m:matr(s+5,32,6.3)});F.add(new T.BoxGeometry(10.05,.5,9.4),'#dfe5f8',{m:matr(s+5,31.4,4.4)});F.add(new T.BoxGeometry(10.05,.4,10),'#39426a',{m:matr(s+5,31.6,8.6)});F.add(new T.BoxGeometry(.7,4.2,8),'#8d97bd',{m:matr(s,32,2.1)});F.add(new T.BoxGeometry(9.3,4.2,.2),'#ffe2ab',{m:matr(s+5,33.5,2.1),glow:.85,ink:0});F.add(new T.BoxGeometry(9.0,1.9,.1),'#a8d4ff',{m:matr(s+5,27.95,6.5),glow:.55,ink:0});for(let i=0;i<4;i++)F.add(new T.BoxGeometry(.14,1.95,.2),'#39426a',{m:matr(s+1.5+i*2.4,27.9,6.5),ink:0})}reg(F.mesh(env,{ink:.02},G),z+30,1,50)}
// portico de la salida con las cinco luces
export const semaforo=[];{const F=new Fusion(),sg=26;for(const o of[-9.6,9.6]){F.add(new T.BoxGeometry(.5,8.6,.5),'#525c84',{m:matr(sg,o,4.3)})}F.add(new T.BoxGeometry(.7,1.0,19.8),'#3a4268',{m:matr(sg,0,8.4)});for(let i=-4;i<=4;i++)F.add(new T.BoxGeometry(.74,.08,1.4),'#6f7aa8',{m:matr(sg,i*2.1,8.4).multiply(M4([0,0,0],[(i%2?1:-1)*.6,0,0])),ink:0});
 for(let i=0;i<5;i++){const o=(i-2)*1.42;F.add(new T.BoxGeometry(.34,2.75,1.22),'#0c0e17',{m:matr(sg-.3,o,6.6)});F.add(new T.BoxGeometry(.2,.5,.12),'#3a4268',{m:matr(sg-.2,o,8.0)});for(let j=0;j<2;j++){const p=pos(sg-.52,o,6.02+j*1.12),m=new T.Mesh(new T.CircleGeometry(.44,30),new T.MeshBasicMaterial({color:C('#2a0a0e')}));m.position.copy(p);m.rotation.y=-Math.PI/2;G.add(m);const g=glow(G,[p.x-.3,p.y,p.z],3.4,'#ff2418',0);(semaforo[i]||=[]).push([m,g])}}
 F.mesh(env,{ink:.018},G)}
export function luz5(n){semaforo.forEach((L,i)=>L.forEach(([m,g])=>{const v=i<n;m.material.color.set(v?'#ff4a38':'#2a0a0e');g.material.opacity=v?.75:0}))}
// carteles de frenada antes de la ultima curva
{for(const[d,t]of[[150,'150'],[100,'100'],[50,'50']]){const m=new T.Mesh(new T.PlaneGeometry(1.9,1.3),mat(env,'#ffffff',{map:canvas(256,176,(x,w,h)=>{x.fillStyle='#f4f6ff';x.fillRect(0,0,w,h);x.fillStyle='#10131f';x.font='900 120px Inter';x.textAlign='center';x.textBaseline='middle';x.fillText(t,w/2,h/2+8)}),band:1,glow:.35}));m.applyMatrix4(matr(CURVAS.ultima-d,-9.6,1.9,-Math.PI/2));G.add(m)}}
/* ---------- clima: k 0 = tormenta de noche, 1 = sale el sol ---------- */
const mz=(u,a,b,k)=>u.value.set(a).lerp(C(b),k);
export function clima(k,o={}){const w=o.moj??lp(1,.35,ss(.35,1,k));D1.position.copy(cam.position);D2.position.copy(cam.position);D1.position.y=D2.position.y=0;D2.material.opacity=ss(0,.75,k);D2.rotation.y=(o.sol??0);D1.rotation.y=o.sol??0;
 lejos.forEach(m=>{m.position.set(cam.position.x,m.userData.h/2-9,cam.position.z);m.material.color.copy(m.userData.c1).lerp(m.userData.c2,k)});
 mz(env.uAmb,'#c6d0f4','#fff0dc',k);mz(env.uShade,'#5a669e','#8a7298',k);mz(env.uRim,'#8fb6ff','#ffc27a',k);mz(env.uFogC,'#222d57','#e2a184',k);mz(env.uGlo,'#bcd4ff','#fff0cc',k);env.uFogN.value=lp(60,90,k);env.uFogF.value=lp(260,420,k);
 mz(pU.uAsf,'#5c668c','#7a7488',k);mz(pU.uFue,'#7280b0','#a08a90',k);mz(pU.uPas,'#2d5570','#6b7a4e',k);pU.uWet.value=w;pU.uLuz.value=lp(1.2,.15,k);pU.uSol.value=k;luces.forEach((l,i)=>l.material.opacity=(i%2?.16:.55)*(1-.8*k));lado.k=k;S.background.set(k>.5?'#e2a184':'#0c1226')}
// que se dibuja: lejos de la camara nada; en el reflejo, sin contornos ni detalles
const vis=(re)=>{const L=lado.lejos+(lado.k||0)*110,p=cam.position;for(const q of CH){const d=Math.hypot(q.c.x-p.x,q.c.z-p.z)-q.l;q.o.visible=(q.ld<0?lado.izq:lado.der)&&d<(re?Math.min(L,190):L)&&!(re&&q.det)}};
let TI=null;const tintas=v=>{if(!TI||TI.n!=G.children.length){TI=[];G.traverse(o=>{if(o.ink)TI.push(o.ink)});TI.n=G.children.length}for(const o of TI)o.visible=v};export const olvida=()=>{TI=null};
export const refl={g:G,piso:[piso],env:[env],u:pU.uRef,cada:2,f:on=>{vis(on);tintas(!on)}};
export const tam=(R,O)=>{pU.uRes.value.set(O.w,O.h);vis(false)};
