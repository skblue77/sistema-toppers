import {T,V,C,cl,lp,ss,io,TAU,mat,inkMat,mesh,glow,Ribbon,noise,blob} from './motor.js';
const Zp=V(0,0,1),geoC=new Map();
// capsula conica: r1 abajo (y=0), r2 arriba (y=L)
export function cone(r1,r2,L,seg=22){const k=[r1,r2,L,seg].join();if(geoC.has(k))return geoC.get(k);const p=[],f=Math.asin(cl((r1-r2)/Math.max(L,.001),-.95,.95));for(let i=0;i<=8;i++){const a=lp(-Math.PI/2,f,i/8);p.push(new T.Vector2(Math.max(0,r1*Math.cos(a)),r1*Math.sin(a)))}for(let i=0;i<=8;i++){const a=lp(f,Math.PI/2,i/8);p.push(new T.Vector2(Math.max(0,r2*Math.cos(a)),L+r2*Math.sin(a)))}const g=new T.LatheGeometry(p,seg);geoC.set(k,g);return g}
const _m=new T.Matrix4();
export function orient(o,a,b,side=Zp){const y=b.clone().sub(a).normalize();let x=y.clone().cross(side);if(x.lengthSq()<1e-4)x=V(1,0,0);x.normalize();const z=x.clone().cross(y).normalize();_m.makeBasis(x,y,z);o.quaternion.setFromRotationMatrix(_m);o.position.copy(a)}
export function ik(a,t,l1,l2,pole){const d=t.clone().sub(a);let L=d.length();const mx=(l1+l2)*.999;if(L>mx){d.multiplyScalar(mx/L);L=mx}L=Math.max(L,Math.abs(l1-l2)+.02);const u=d.clone().normalize(),end=a.clone().add(u.clone().multiplyScalar(L));const c=(l1*l1+L*L-l2*l2)/(2*l1*L),h=Math.sqrt(Math.max(0,1-c*c))*l1;const p=pole.clone().sub(u.clone().multiplyScalar(pole.dot(u))).normalize();return[a.clone().add(u.multiplyScalar(c*l1)).add(p.multiplyScalar(h)),end]}
const shoeShape=()=>{const s=new T.Shape();s.moveTo(-.09,0);s.lineTo(.17,0);s.quadraticCurveTo(.215,.005,.21,.045);s.quadraticCurveTo(.2,.075,.14,.085);s.quadraticCurveTo(.07,.1,.045,.135);s.lineTo(-.075,.135);s.quadraticCurveTo(-.1,.07,-.09,0);return s};
export const shoeGeo=(()=>{const g=new T.ExtrudeGeometry(shoeShape(),{depth:.055,bevelEnabled:true,bevelThickness:.028,bevelSize:.02,bevelSegments:4,curveSegments:10});g.translate(0,-.05,-.0275);return g})();
export const soleGeo=(()=>{const s=new T.Shape();s.moveTo(-.115,-.032);s.lineTo(.19,-.032);s.quadraticCurveTo(.245,-.02,.24,.012);s.lineTo(-.115,.012);s.quadraticCurveTo(-.135,-.01,-.115,-.032);const g=new T.ExtrudeGeometry(s,{depth:.075,bevelEnabled:true,bevelThickness:.022,bevelSize:.008,bevelSegments:3,curveSegments:8});g.translate(0,-.05,-.0375);return g})();
export const L={th:.43,sh:.42,ua:.275,fa:.265,s1:.25,s2:.25,nk:.085,hd:.215};
export const P0={hip:[0,.945,0],lean:.02,bend:.06,roll:0,tw:0,ptw:0,hp:.05,hy:0,hr:0,hl:[.06,.8,.24],hrr:[.06,.8,-.24],fl:[0,.09,.1],fr:[0,.09,-.1],pl:0,pr:0,kl:[1,.15,.12],kr:[1,.15,-.12],el:[-.6,-.6,.35],er:[-.6,-.6,-.35]};
export const pose=o=>({...P0,...o});
export function mixP(a,b,k){const r={};for(const q in P0){const x=a[q],y=b[q];r[q]=typeof x=='number'?lp(x,y,k):x.map((v,i)=>lp(v,y[i],k))}return r}
export function KP(t,ks,ez=io){if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<=ks[i][0])return mixP(ks[i-1][1],ks[i][1],(ks[i][2]||ez)((t-ks[i-1][0])/(ks[i][0]-ks[i-1][0])));return ks.at(-1)[1]}
export class Char{
 constructor(par,env,o={}){this.env=env;this.o=o;const g=this.g=new T.Group();par.add(g);const s=o.s||1;g.scale.setScalar(s);const dis=this.dis={value:0},disC=this.disC={value:C('#ffd27a')};const M=(c,q={})=>mat(env,c,{dis,disC,...q}),ink=this.ink=inkMat(env,o.inkT??.0165,{dis,c:o.inkC});this.M=M;
  const c=this.col={skin:'#f3eddc',top:'#5d6880',top2:'#4c566d',pant:'#262d3f',shoe:'#7a7f8c',sole:'#c9ccd2',...o.col},w=o.w||1;const P=this.p={};const add=(n,geo,cl,q)=>P[n]=mesh(geo,cl.isMaterial?cl:M(cl,q),ink,g);
  this.mTop=M(c.top);this.mTop2=M(c.top2);this.mSkin=M(c.skin);this.mPant=M(c.pant);this.mShoe=M(c.shoe);this.mSole=M(c.sole);
  const slv=o.sleeve??1;
  for(const k of['L','R']){add('th'+k,o.skirt?cone(.07,.066,L.th):cone(.09*w,.08*w,L.th),this.mPant);add('sh'+k,cone(o.skirt?.066:.08*w,.063*w,L.sh-.1),this.mPant);
   const f=P['ft'+k]=new T.Group();g.add(f);mesh(shoeGeo,this.mShoe,ink,f);mesh(soleGeo,this.mSole,ink,f);if(o.snk){const d=new T.Group();f.add(d);(this.snk||=[]).push(d);const wm=M('#fff6e6');for(const x of[.02,-.025]){const st=new T.Mesh(new T.BoxGeometry(.1,.018,.118),wm);st.position.set(x,.005,0);st.rotation.z=.75;d.add(st)}for(let i=0;i<3;i++){const l=new T.Mesh(cone(.009,.009,.062,8),wm);l.rotation.x=Math.PI/2;l.position.set(.062+i*.03,.064-i*.016,-.031);d.add(l)}}if(o.boots)mesh(cone(.068,.066,.1),this.mShoe,ink,f).position.set(-.02,.02,0);
   add('ua'+k,cone(.073*w,.062*w,L.ua),this.mTop);add('fa'+k,cone(.062*w,.052*w,L.fa-.03),slv?this.mTop:this.mSkin);
   const h=P['h'+k]=new T.Group();g.add(h);const pm=mesh(new T.SphereGeometry(.058,20,16),this.mSkin,ink,h);pm.scale.set(.92,1.15,.8);pm.position.y=.035;const th=mesh(cone(.02,.018,.045,12),this.mSkin,ink,h);th.position.set(.035,.02,k=='L'?-.02:.02);th.rotation.z=-.7;
   if(slv){const cu=mesh(new T.CylinderGeometry(.06*w,.06*w,.04,20),this.mTop2,ink,h);cu.position.y=-.03}}
  add('hip',cone(.145*w,.15*w,L.s1),this.mTop);P.hip.scale.z=1.12;add('ch',cone(.15*w,.165*w,L.s2-.02),this.mTop);P.ch.scale.z=1.15;
  if(!o.skirt){const hem=mesh(new T.CylinderGeometry(.166*w,.17*w,.06,28),this.mTop2,ink,P.hip);hem.position.y=-.03}
  add('pel',new T.SphereGeometry(.142*w,22,16),this.mPant);P.pel.scale.set(1,.85,1.06);
  add('nk',cone(.056,.056,.16,16),this.mSkin);
  const H=this.H=new T.Group();g.add(H);this.head=mesh(new T.SphereGeometry(.2,40,28),this.mSkin,ink,H);this.head.scale.set(1,1.04,.97);
  if(o.hoodie){const hd=this.hoodDown=mesh(new T.SphereGeometry(.13,20,14),this.mTop2,ink,g);hd.scale.set(.72,.8,1.12);
   const sh=new T.SphereGeometry(.236,36,24,0,TAU,.92,Math.PI-.92);sh.rotateZ(-Math.PI/2);this.hoodUp=mesh(sh,this.mTop2,ink,H);this.hoodUp.position.set(-.012,-.005,0);this.hoodUp.add(new T.Mesh(sh,mat(env,'#141926',{side:T.BackSide,dis})));
   for(const z of[-1,1]){const dr=mesh(cone(.0085,.0085,.13,8),M('#d5dae4'),null,P.ch);dr.position.set(.170,.075,z*.046);dr.visible=false}}
  // vista
  if(o.eyes){this.eyes=[];for(const z of[-1,1]){const e=new T.Mesh(new T.SphereGeometry(1,16,12),M('#10131c'));e.position.set(.183,.012,z*.074);e.scale.set(.018,.044,.026);H.add(e);const bg=cone(.0085,.0085,.05,8).clone();bg.translate(0,-.025,0);bg.rotateX(Math.PI/2);const b=new T.Mesh(bg,M('#10131c'));b.rotation.y=-Math.atan2(z*.074,.17);b.userData.z=z;H.add(b);const c=new T.Mesh(new T.SphereGeometry(1,10,8),mat(env,'#ffffff',{glow:1,dis}));c.position.set(.1985,.029,z*.074+.0075);c.scale.set(.004,.0115,.0085);H.add(c);this.eyes.push([e,b,c])}
   const mg=new T.TorusGeometry(.045,.0065,8,20,Math.PI*.8);mg.rotateZ(-Math.PI*.9);mg.rotateY(Math.PI/2);this.mouth=new T.Mesh(mg,M('#10131c'));this.mouth.position.set(.192,-.05,0);H.add(this.mouth)}
  if(o.band){const bm=this.bandM=mat(env,'#eaf6ff',{glow:1,side:T.DoubleSide,dis:this.bdis={value:0},disC:{value:C('#9fd4ff')}});const bg=new T.SphereGeometry(.209,40,10,0,TAU,1.2,.46);this.band=new T.Group();H.add(this.band);mesh(bg,bm,null,this.band).scale.set(1,1.04,.97);const kn=mesh(new T.SphereGeometry(.03,12,10),bm,null,this.band);kn.position.set(-.215,.03,0);
   const rm=mat(env,'#dcefff',{glow:1,side:T.DoubleSide,dis:this.bdis});this.tails=[new Ribbon(g,rm),new Ribbon(g,rm)];this.tailM=rm;this.bandGlow=glow(H,[.17,.02,0],.62,'#6db4ff',.42);this.haloG=glow(this.band,[0,.03,0],1.25,'#ffb347',0)}
  if(o.shadow)this.sh=glow(par,[0,.012,0],[1,.3],'#000000',.5,false),this.sh.visible=false;
  this.headW=V(0,1.5,0);this.wL=V();this.wR=V();this.extra&&this.extra();
  if(o.bun){const hc=new T.SphereGeometry(.214,36,20,0,TAU,0,1.62);hc.rotateZ(.62);const hm=M(o.hair||'#3a2a2a');mesh(hc,hm,ink,H).position.set(-.006,.012,0);const bn=mesh(new T.SphereGeometry(.088,20,14),hm,ink,H);bn.position.set(-.2,.13,0)}
  if(o.helmet){const hc=new T.SphereGeometry(.222,36,16,0,TAU,0,1.42);const hm=M(o.helmet);mesh(hc,hm,ink,H).position.set(-.004,.035,0);const br=mesh(new T.CylinderGeometry(.262,.262,.02,36),hm,ink,H);br.position.set(.03,.075,0);br.scale.set(1.04,1,.92);const rd=mesh(new T.TorusGeometry(.222,.014,8,30,Math.PI*.8),hm,null,H);rd.rotation.set(0,0,.35);rd.position.set(-.004,.035,0)}
  if(o.vest){for(const[y,h]of[[.06,.03],[.17,.03]]){const r=.171*w;const b=mesh(new T.CylinderGeometry(r,r-.004,h,28),M('#f2f4e4'),null,P.ch);b.position.y=y;b.scale.z=1.0}}
  if(o.skirt){P.pel.visible=false;const pts=[[.0,.0],[.27,.0],[.255,.12],[.21,.36],[.183,.5]].map(a=>new T.Vector2(...a));this.skirt=mesh(new T.LatheGeometry(pts,30),M(o.skirt,{side:T.DoubleSide}),ink,g);if(o.apron){const ap=new T.LatheGeometry([[.277,.05],[.262,.13],[.217,.36],[.19,.49]].map(a=>new T.Vector2(...a)),16,Math.PI/2-.75,1.5);this.apron=mesh(ap,M(o.apron,{side:T.DoubleSide}),null,this.skirt);const bl=mesh(new T.CylinderGeometry(.186,.19,.045,30),M(o.apron),ink,this.skirt);bl.position.y=.49}}
 }
 setTop(a,b){this.mTop.uniforms.uColor.value.set(a);this.mTop2.uniforms.uColor.value.set(b)}
 at(x,y,z=0,yaw=0,rz=0,rx=0){this.g.position.set(x,y,z);this.g.rotation.set(rx,yaw,rz,'YZX');return this}
 // opciones: hood 0/1, band 0/1, sinCola (esconde las puntas de la venda), blink, brow, smile, t, wind
 set(p,o={}){const q=this.p,v=a=>V(...a),hip=v(p.hip),t=o.t||0;
  const s=(l,r)=>V(Math.sin(l)*Math.cos(r),Math.cos(l)*Math.cos(r),Math.sin(r));const d1=s(p.lean,p.roll),d2=s(p.lean+p.bend,p.roll),mid=hip.clone().addScaledVector(d1,L.s1),ch=mid.clone().addScaledVector(d2,L.s2);
  const sd=V(Math.sin(p.tw),0,Math.cos(p.tw)),ps=V(Math.sin(p.ptw),0,Math.cos(p.ptw));
  orient(q.hip,hip,mid,ps);orient(q.ch,mid,ch,sd);q.pel.position.copy(hip).addScaledVector(d1,-.045);q.pel.quaternion.copy(q.hip.quaternion);
  const nb=ch.clone().addScaledVector(d2,L.nk),hl=p.lean+p.bend+p.hp,hd=nb.clone().addScaledVector(s(hl*.8+p.hp*.4,p.roll+p.hr*.5),L.hd);orient(q.nk,ch.clone().addScaledVector(d2,.02),hd,sd);
  this.H.position.copy(hd);this.H.rotation.set(p.hr+p.roll,p.hy+p.tw,-(p.lean*.35+p.bend*.4+p.hp),'YZX');this.headW=hd;
  for(const[k,z,h,f,pi,kp,ep]of[['L',1,p.hl,p.fl,p.pl,p.kl,p.el],['R',-1,p.hrr,p.fr,p.pr,p.kr,p.er]]){
   const sh=ch.clone().addScaledVector(sd,z*.168).addScaledVector(d2,-.015),[el,wr]=ik(sh,v(h),L.ua,L.fa,v(ep));orient(q['ua'+k],sh,el);orient(q['fa'+k],el,wr);orient(q['h'+k],wr,wr.clone().add(wr.clone().sub(el)));
   const hh=hip.clone().addScaledVector(ps,z*.082).addScaledVector(d1,-.045),[kn,an]=ik(hh,v(f),L.th,L.sh,v(kp));if(o.recta)kn.copy(hh).sub(an).normalize().multiplyScalar(L.sh).add(an);/* con falda y de pie: piernas rectas, la rodilla no la atraviesa */orient(q['th'+k],hh,kn);orient(q['sh'+k],kn,an);const ft=q['ft'+k];ft.position.copy(an);ft.rotation.set(0,0,-pi);this['w'+k]=wr;this['a'+k]=an}
  if(this.hoodDown){const u=o.hood??0;this.hoodUp.visible=u>.5;this.hoodDown.visible=u<=.5;this.hoodDown.position.copy(nb).addScaledVector(d2,.015).add(V(-.105,0,0).applyAxisAngle(Zp,-(p.lean+p.bend)));this.hoodDown.quaternion.copy(q.ch.quaternion)}
  if(this.eyes){const b=o.blink||0,on=o.eyes??0;for(const[e,br,ct]of this.eyes){e.visible=br.visible=on>.02;ct.visible=on>.5&&b<.5&&!!o.cat;ct.scale.set(.004,.0115*(1-b),.0085);ct.position.y=.012+.017*Math.min(1,(1-b)/.95);e.scale.y=.044*Math.max(.09,1-b)*Math.min(1,on*1.2);const by=.094+(o.brow||0)*.016,bz=br.userData.z*.074;br.position.set(Math.sqrt(.0408-by*by*.92-bz*bz),by,bz);br.rotation.x=(o.brow||0)<0?-br.userData.z*(o.brow)*-.5:0}this.mouth.visible=(o.smile||0)>.02;this.mouth.scale.set(1,Math.max(.05,o.smile||0),.6+.4*(o.smile||0))}
  if(this.band){const b=o.band??1;this.band.visible=b>.01;this.bdis.value=b<.99?1-b:0;const bu=o.bandUp||0,bg=o.bandGold||0,bs=1+.13*Math.sin(Math.PI*cl(bu*1.15))+.05*bu;this.band.position.set(-.012*Math.sin(Math.PI*bu),.355*bu,0);this.band.scale.set(bs,1,bs);this.band.rotation.set((o.bandTilt||0),0,.2*Math.sin(Math.PI*cl(bu*1.1)));this.bandM.uniforms.uColor.value.set('#eaf6ff').lerp(C('#ffe6a6'),bg);this.tailM.uniforms.uColor.value.set('#dcefff').lerp(C('#ffdc92'),bg);this.haloG.material.opacity=.55*b*bg;this.bandGlow.material.opacity=.42*b*(o.bandK??1)*(1-bg);const wd=o.wind??.25,bk=V(-.215*bs,.03+.355*bu,0).applyEuler(this.H.rotation).add(hd);this.tails.forEach((r,i)=>{r.m.visible=b>.01&&!o.sinCola;const ll=.34+.1*i;r.set(k=>{const w=Math.sin(t*(5+wd*7)+i*1.9-k*5)*.05*k*(1+wd),dr=lp(-.85,-.12,cl(wd))*ll*k;return[bk.x-ll*k*lp(.35,1,cl(wd)),bk.y+dr+w+.02*i,bk.z+(i?-.03:.03)+w*.5]},k=>.045*(1-.35*k))})}
  if(this.skirt){const kn=V(...p.fl).add(V(...p.fr)).multiplyScalar(.5),a=hip.clone().addScaledVector(d1,.06);const dn=o.skirtTo?V(...o.skirtTo):V(lp(hip.x,kn.x,.35),kn.y+.16,hip.z);orient(this.skirt,dn,a);this.skirt.scale.set(1,a.distanceTo(dn)/.5,1)}
  return this}
 world(n){this.g.updateMatrixWorld();return this.g.localToWorld(n.clone())}
}
/* ---------- ciclo de paso con pies clavados al suelo ---------- */
// u en ciclos (2 pasos); el grupo avanza x=u*D. ground(x)=altura del suelo
export function gait(u,o){const{D,duty=.36,lift=.3,hipH=.84,bob=.05,lean=.3,arm=.3,kick=.18,ground=()=>0,line=x=>0,el=.0,headP=-.18,armY=1.12,sway=.06}=o;const x0=u*D,r={},y0=line(x0);
 [1,-1].forEach((z,i)=>{const ph=u+i*.5,k=Math.floor(ph),f=ph-k,base=(k-i*.5+duty/2)*D,nx=base+D;let x,y,pi;const ga=ground(base),gb=ground(nx);
  if(f<duty){const h=ss(duty*.5,duty,f);x=base+h*.03;y=ga+.09+h*.1;pi=lp(-.12,0,ss(0,.08,f))+h*.75}
  else{const g=(f-duty)/(1-duty),e=g*g*(3-2*g);x=lp(base+.03,nx,e);y=lp(ga,gb,ss(0,.55,g))+.09+lp(.1,0,g)+lift*Math.pow(Math.sin(Math.PI*Math.pow(g,.8)),1.2);x-=kick*Math.sin(Math.PI*cl(g*1.7));pi=K3(g,.75,1.15,-.12)}
  r[i?'fr':'fl']=[x-x0,y-y0,z*.085];r[i?'pr':'pl']=pi});
 const c=Math.cos(TAU*u-.35),b=Math.cos(TAU*2*(u-duty*.5));
 return pose({hip:[0,hipH-bob*b,0],lean:lean+.03*b,bend:.1,ptw:c*.16,tw:-c*.3,hp:headP,fl:r.fl,fr:r.fr,pl:r.pl,pr:r.pr,hl:[.17-arm*c,armY-.1*Math.abs(c)+(c<0?.12:-.02)*-c+el,.2-.07*(c<0?-c:0)],hrr:[.17+arm*c,armY-.1*Math.abs(c)+(c>0?.12:-.02)*c+el,-.2+.07*(c>0?c:0)],el:[-1,-.5,.3],er:[-1,-.5,-.3]})}
const K3=(g,a,b,c)=>g<.35?lp(a,b,ss(0,.35,g)):lp(b,c,ss(.35,.95,g));
/* ---------- mano de luz ---------- */
const LV=`varying vec3 vN,vV;varying float vX;uniform mat4 inv;void main(){vec4 w=modelMatrix*vec4(position,1.);vX=(inv*w).x;vN=normalize(mat3(modelMatrix)*normal);vV=normalize(cameraPosition-w.xyz);gl_Position=projectionMatrix*viewMatrix*w;}`,LF=`varying vec3 vN,vV;varying float vX;uniform float op,x0,x1,gan;void main(){float r=1.-abs(dot(normalize(vN),vV));float s=smoothstep(-.05,.12,dot(normalize(vN),normalize(vec3(-.35,.75,.55))));vec3 c=mix(vec3(.98,.70,.34),vec3(1.,.90,.64),s);c=mix(c,vec3(1.,.985,.92),smoothstep(.45,.9,r)*.8);float A=op*smoothstep(x0,x1,vX);if(A<.02)discard;gl_FragColor=vec4(c*gan,A);}`;
export class LightHand{constructor(par,s=1.5,left=false){const g=this.g=new T.Group();par.add(g);g.scale.setScalar(s);this.inv=new T.Matrix4();this.u={op:{value:1},gan:{value:1},inv:{value:this.inv},x0:{value:-2.6},x1:{value:-.9}};const m=new T.ShaderMaterial({uniforms:this.u,vertexShader:LV,fragmentShader:LF,transparent:true}),im=new T.ShaderMaterial({uniforms:this.u,vertexShader:LV.replace('position,1.','position+normal*.006,1.'),fragmentShader:LF.replace('gl_FragColor=vec4(c*gan,','gl_FragColor=vec4(vec3(.74,.40,.10),'),transparent:true,side:T.BackSide});
  const put=(geo,par,p,rz)=>{const o=new T.Mesh(geo,m);o.add(new T.Mesh(geo,im));p&&o.position.set(...p);if(rz!=null)o.rotation.z=rz;par.add(o);return o};
  put(cone(.105,.048,2.7),g,[-2.77,0,0],-Math.PI/2);const pl=put(new T.SphereGeometry(.082,24,18),g,[.02,0,0]);pl.scale.set(1.15,.5,1.02);
  this.f=[];const fz=[.056,.02,-.016,-.05],ln=[.062,.072,.068,.052];fz.forEach((z,i)=>{const a=new T.Group();a.position.set(.085-(i==3?.012:0),.004,z);a.rotation.y=(i-1.5)*.07;g.add(a);put(cone(.0205,.019,ln[i]),a,null,-Math.PI/2);const b=new T.Group();b.position.x=ln[i];a.add(b);put(cone(.019,.0155,ln[i]*.85),b,null,-Math.PI/2);this.f.push([a,b])});
  const th=this.th=new T.Group();th.position.set(-.01,-.012,.07);g.add(th);put(cone(.024,.021,.07),th,null,-Math.PI/2);const t2=this.t2=new T.Group();t2.position.x=.07;th.add(t2);put(cone(.021,.017,.055),t2,null,-Math.PI/2);
  this.gl=[glow(g,[.05,0,0],.8,'#ffb84e',.2),glow(g,[-.45,0,0],1.1,'#ffa83a',.2),glow(g,[-1.9,0,0],2.6,'#ffd08a',.42)];if(left)g.scale.z*=-1}
 set(p,rot,curl=.3,op=1,th=.5){this.g.position.copy(p);this.g.rotation.set(rot[0],rot[1],rot[2],'YZX');this.f.forEach(([a,b],i)=>{a.rotation.z=-curl*(.75+.08*i);b.rotation.z=-curl*1.15});this.th.rotation.set(0,-.75+.3*curl,-th*.9);this.t2.rotation.z=-curl*.5;this.u.op.value=op;this.g.visible=op>.01;[.2,.2,.42].forEach((k,i)=>this.gl[i].material.opacity=k*op);this.g.updateMatrixWorld(true);this.inv.copy(this.g.matrixWorld).invert()}}
LightHand.prototype.aim=function(p,d,roll=0,curl=.3,op=1,th=.5){d=d.clone().normalize();this.set(p,[roll,Math.atan2(-d.z,d.x),Math.asin(d.y)],curl,op,th)};
// ropa: gris (antes) y naranja (despues)
Char.prototype.disableOrange=function(){this.snk?.forEach(d=>d.visible=false);this.setTop('#5f6b86','#4b5670');this.mShoe.uniforms.uColor.value.set('#6f7584');this.mSole.uniforms.uColor.value.set('#c3c8d2')};Char.prototype.orange=function(sh=1,top=1){top&&this.setTop('#ff7f2e','#e0621a');sh&&(this.snk?.forEach(d=>d.visible=true),this.mShoe.uniforms.uColor.value.set('#ff7a1f'),this.mSole.uniforms.uColor.value.set('#fff6e6'))};
