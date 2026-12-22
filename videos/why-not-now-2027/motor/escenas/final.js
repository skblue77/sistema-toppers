import {T,V,C,cl,lp,ss,io,ou,inn,K,B,BEAT,TAU,noise,cam,post,shot,mat,glow,light,flat,plane,rng} from '../motor.js';
import {gait,pose,mixP,KP} from '../personajes.js';import {kit as k,R,HH,N,XT,YT,place} from './escalera.js';
const {S,env,hero,TM,mom,dad,hand,hand2}=k,D=4*R,TS=33.63+26*BEAT/2,DAWN=37.14,uRun=t=>17.5-(TS-t)/BEAT,uS=uRun(33.63+1.5*BEAT);
const G={D,duty:.3,lift:.3,hipH:.86,bob:.05,lean:.42,arm:.32,kick:.2,headP:-.32,armY:1.14};
const ringM=flat(null,{add:true,c:'#ffd890'});const ring=new T.Mesh(new T.RingGeometry(.94,1,64),ringM);S.add(ring);ring.visible=false;
const sumG=glow(S,[XT+3,YT+3,-3],22,'#ffb452',0);sumG.renderOrder=-4;const sun2=glow(S,[0,0,-90],90,'#ffb45e',0);sun2.renderOrder=-8;
const birds=[];{const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array([0,0,0,-.9,.35,.1,-.75,.2,.35, 0,0,0,.75,.2,.35,.9,.35,.1]),3));const r=rng(4);for(let i=0;i<9;i++){const m=new T.Mesh(g,new T.MeshBasicMaterial({color:C('#3a2a4c'),side:T.DoubleSide}));S.add(m);m.scale.setScalar(.55);birds.push([m,r(),r(),r()])}}
function sky(t,kk){birds.forEach(([m,a,b,c],i)=>{m.visible=kk>.6;m.position.set(XT-16+a*16+t*1.1*(.8+.3*c)-44,YT-2+b*9+Math.sin(t+a*9)*.4,-22-c*10);m.scale.y=.55*(.2+Math.sin(t*(7+c*3)+a*20)*1.1)});sun2.position.set(cam.position.x-cam.position.z*.0+V(0,0,-1).x-7.5,cam.position.y-.5,cam.position.z-150);sun2.material.opacity=.0*kk}
function common(t){k.hideAll();sumG.material.opacity=0;k.rays.forEach(r=>r.scale.setScalar(1));CL.forEach(c=>c[0].visible=t>42.42);ring.visible=false;hero.g.visible=true;hero.orange();}
const loc=k.loc;
function shadowRun(t,x,o={}){TM.g.visible=true;TM.at(x,k.line(x)-.1,o.z??-.3);const u=(x/D)/1.6+.3;const g=gait(u,{D:D*1.6/2.3,duty:.36,lift:.2,hipH:.76,bob:.04,lean:.6,arm:.2,kick:.15,headP:-.05,ground:z=>k.ground(z*2.3)/2.3,line:z=>k.line(z*2.3)/2.3});g.hy=-.3;g.bend=.3;if(o.hl)g.hl=loc(TM,o.hl);if(o.hr)g.hrr=loc(TM,o.hr);TM.set(g,{t});light(env,0,TM.world(TM.headW.clone().add(V(.45,0,.1))),'#4f8fe8',3,o.lk??1)}
/* 32.2-33.06: otra vez la escalera */
export function regreso(t){common(t);const u=6-(33.06-t)/BEAT;const p=place(hero,u,G);hero.set({...p,hy:-.15},{hood:0,band:0,eyes:1,brow:-.6,t});const x=hero.g.position.x,y=hero.g.position.y;
 TM.dis.value=0;shadowRun(t,x-3.0,{hl:V(x-.9,y+1.7,.1),hr:V(x-1.2,y+2.5,-.5)});k.smokeAt(t);k.stairs(x,-1);
 shot(V(x-.45,y+1.6,0),K(t,[[32.2,6.2],[32.5,4.9,'ou'],[33.06,4.2]]),K(t,[[32.2,30],[33.06,24]]),K(t,[[32.2,-.75],[33.06,-.15]]),K(t,[[32.2,.2],[33.06,.0]]),0,1.6,t);k.base(t,x,y,0);sky(t,0);const f=k.lightning(t,x,y);env.uAmb.value.lerp(C('#e6eeff'),f*.75);
 k.rain.set(t,V(x,y+1.6,1.5),.55);sumG.position.set(x+11,y+8,-5);sumG.material.opacity=.0;
 Object.assign(post,{bloom:.7,bt:.62,vig:1,shutter:.9,dof:.5,focus:cam.position.distanceTo(V(x,y+1.2,0)),range:8,flash:.6*(1-ss(32.2,32.34,t))+f*.05});post.flashC.set('#fff0d0');
 return{scene:S,texts:[{s:'DAY 364',x:540,y:300,a:Math.min(ss(32.24,32.36,t),1-ss(32.85,33.02,t)),z:84,w:800,ls:4}]}}
/* 33.06-33.63: resbala y lo sostienen */
const X0=uS*D,Y0=k.line(X0);
const fallP=pose({hip:[-.1,.82,0],lean:-.25,bend:-.15,hp:-.25,hl:[.55,1.72,.12],hrr:[-.35,1.35,-.4],fl:[.62,.34,.1],fr:[.1,.12,-.12],pl:-.5,pr:.1,el:[.3,-1,.5],er:[-.2,-1,-.6]});
export function atrapa(t){common(t);const q=t-33.06,run=gait(6+q*.5,{...G,ground:y=>k.ground(y),line:k.line}),kk=ss(0,.2,q);const sl=1-Math.exp(-q*6);const caught=ss(33.24,33.32,t);
 hero.at(X0-.42*sl,Y0-.1*sl,0,0,.52*sl-.06*caught*Math.exp(-(t-33.3)*8)*Math.sin((t-33.3)*40));hero.set(mixP(run,fallP,kk),{hood:0,band:0,eyes:1,brow:1.4,t});
 const w=hero.world(hero.wL);const from=V(1.5,1.7,.15).multiplyScalar(1-ou((t-33.08)/.2));hand.aim(w.clone().add(from).add(V(.05,.05,0)),V(-.72,-.66,-.12),1.2,lp(.1,1.05,caught),ss(33.06,33.14,t));
 TM.dis.value=0;const x=X0;{const r=ou((t-33.12)/.35);shadowRun(33.06,x-lp(2.95,3.75,r),{hl:V(x-lp(.9,2.35,r),Y0+lp(1.7,1.9,r),.2),hr:V(x-lp(1.2,2.5,r),Y0+lp(2.5,2.3,r),-.5)})}k.smokeAt(t);k.stairs(x,-1);
 k.burst2.m.position.copy(w);k.burst2.set(t-33.26);
 shot(V(X0+lp(-.35,-.87,ss(33.06,33.32,t)),Y0+lp(1.35,1.32,caught),0),K(t,[[33.06,4.2],[33.28,3.3,'ou'],[33.63,2.95]]),26,K(t,[[33.06,-.15],[33.63,-.36]]),0,K(t,[[33.06,0],[33.3,.16,'ou'],[33.63,.12]]),1.2+3*Math.exp(-Math.max(0,t-33.26)*9)*(t>33.26?1:0),t);
 k.base(t,X0,Y0,0);sky(t,0);light(env,1,w.clone().add(V(.3,.3,.4)),'#ffb452',3.2,.9*ss(33.1,33.3,t));k.rain.set(33.06+(t-33.06)*.25,V(X0,Y0+1.6,1.5),.5);
 Object.assign(post,{bloom:.75,bt:.68,vig:1,shutter:.6,dof:.6,focus:cam.position.distanceTo(V(X0,Y0+1.4,0)),range:5,flash:.55*Math.exp(-Math.abs(t-33.27)*22)});post.flashC.set('#ffe6b0');return{scene:S,texts:[]}}
/* 33.63-42.42: sube con ayuda, la sombra se deshace, amanece */
const HX=XT+2.42;const stand=pose({hip:[0,.93,0],lean:.1,bend:.1});
const reachP=pose({hip:[0,.93,0],lean:.16,bend:.08,hp:-.02,hl:[.5,1.38,.3],hrr:[.5,1.34,-.3],fl:[.14,.09,.1],fr:[-.16,.1,-.1],pr:.35}),hugP=pose({hip:[.05,.93,0],lean:.18,bend:.14,hp:-.06,hl:[.52,1.36,.2],hrr:[.5,1.2,-.22],fl:[.12,.09,.1],fr:[-.16,.1,-.1],pr:.35,el:[-.1,-.5,1],er:[-.1,-.5,-1]});
function parents(t,h){for(const c of[mom,dad]){c.g.visible=true}const w=(1-h),b=Math.sin(t*3)*.01;mom.at(XT+lp(3.05,2.95,h),YT,.16,Math.PI);mom.set({...mixP(reachP,hugP,h),hip:lp3([0,.95,0],[-.06,.84,0],h),lean:lp(.08,.3,h)+b,bend:lp(.08,.3,h),hp:lp(-.05,.2,h),hrr:lp3([.42,1.5,-.42],[.58,1.22,-.2],h),hl:lp3([.42,1.42,.42],[.56,1.02,.22],h)},{t,eyes:0});dad.at(XT+lp(3.45,3.12,h),YT,-.38,Math.PI);dad.set({...mixP(reachP,hugP,h),lean:lp(.06,.24,h)-b,hp:lp(-.05,.28,h),hl:lp3([.4,1.6,.5],[.74,1.42,.1],h),hrr:lp3([.4,1.6,-.5],[.66,1.2,-.3],h)},{t});for(const[c,z]of[[mom,.16],[dad,-.38]]){c.sh.visible=true;c.sh.position.set(c.g.position.x,YT+.012,z);c.sh.scale.set(1.2,.35,1)}}
const lp3=(a,b,k)=>a.map((v,i)=>lp(v,b[i],k));
function heroUp(t){const td=33.63+1.5*BEAT;let p,u;if(t<td){const q=(t-33.63)/(td-33.63);u=uS;const run=gait(uS,{...G,ground:y=>k.ground(y),line:k.line});const lift=io(q*1.15);p=mixP(fallP,run,ss(.35,1,q));hero.at(X0-.42*(1-lift),Y0-.1*(1-lift)+.42*Math.sin(Math.PI*cl(q*1.05)),0,0,.52*(1-ou(q*1.4)));}
 else if(t<TS){u=uRun(t);p=place(hero,u,G)}else{const q=t-TS;u=17.5+q/BEAT-.42*q*q;p=place(hero,u,{...G,lean:lp(.42,.12,ss(0,.8,q)),lift:lp(.3,.12,ss(0,.9,q)),arm:lp(.32,.15,ss(0,.7,q)),hipH:lp(.86,.91,ss(0,.8,q)),headP:-.1});const h=ss(41.75,42.42,t);p={...p,hl:lp3(p.hl,hugP.hl,h),hrr:lp3(p.hrr,hugP.hrr,h),lean:lp(p.lean,hugP.lean,h),bend:lp(p.bend,hugP.bend,h),hp:lp(p.hp,hugP.hp,h)}}return{p,u}}
export function subida(t){common(t);const{p}=heroUp(t);const hugK=ss(41.95,42.42,t);const dk=ss(DAWN,DAWN+1.35,t);const cry=ss(41.6,42.2,t);hero.set({...p,hy:lp(t<TS?-.12:0,-.95,hugK),hr:.1*hugK},{hood:0,band:0,eyes:1,brow:t<DAWN?-.6:lp(-.6,.9,ss(DAWN,38.4,t)),smile:ss(38,39,t),blink:Math.max(cry,t%2.3<.09?1:0),t});
 const x=hero.g.position.x,y=k.line(x);const stepN=Math.floor(x/R)+1;
 // mano que tira y luego guia
 const w=hero.world(hero.wL);if(t<34.42){const rel=ss(34.02,34.42,t);hand.aim(w.clone().lerp(hero.world(V(.62,1.62,.12)),ss(33.95,34.1,t)).add(V(.05,.05,0)).add(V(1.6,1.5,0).multiplyScalar(rel)),V(-.72,-.66,-.12),1.2,lp(1.05,.2,ss(33.98,34.12,t)),1-rel)}
 // sombra
 const xb=uRun(DAWN)*D-2.35,sx=t<DAWN?Math.min(xb,x-K(t,[[33.63,3.33],[34.6,3.3],[36.4,2.5],[DAWN,2.35]])):xb;const dis=ss(DAWN+.03,DAWN+.95,t);TM.dis.value=dis*1.02;if(dis<1){const hx=hero.g.position.x,hy2=hero.g.position.y;const rec=ss(DAWN,DAWN+.5,t);shadowRun(t,sx,{hl:V(sx+lp(lp(1.4,1.9,ss(33.63,34.6,t)),.4,rec),k.line(sx)+lp(2.0,4.3,rec),.35),hr:V(sx+lp(1.5,-.6,rec),k.line(sx)+lp(2.9,4.2,rec),-.6),lk:1-dis});if(rec>0){TM.g.rotation.z=.32*rec}}k.smokeAt(t,1-ss(DAWN,DAWN+.3,t));k.face.visible=dis<.4;k.faceG.material.opacity=.5*(1-ss(DAWN,DAWN+.35,t));
 k.burst.m.position.set(sx,k.line(sx),-.3);k.burst.set(t-DAWN);k.burst2.m.position.copy(hero.world(V(-.2,1.2,0)));k.burst2.set(t-DAWN);
 if(t>33.63&&t<34.2||t>DAWN&&t<DAWN+.6){const q=t<35?(t-33.63)/.57:(t-DAWN)/.6;ring.visible=true;ring.position.copy(t<35?w:hero.world(V(0,1.1,0)));ring.scale.setScalar(.2+ou(q)*(t<35?2.2:5.5));ringM.opacity=.85*(1-q)}
 k.platform.visible=true;if(t>38)parents(t,ss(41.95,42.42,t));
 const lit=stepN;k.stairs(Math.min(x,XT-6),lit,dk);
 const yaw=K(t,[[33.63,-.36],[34.55,0],[34.9,.02],[36.05,1.12],[36.3,1.1],[36.98,-.88],[37.6,-.95],[39.0,0],[39.35,.02],[40.5,1.02],[40.8,1.0],[42.0,-.1],[42.42,-.16]]),h=K(t,[[33.63,2.95],[34.4,4.9],[36,4.9],[36.98,4.6],[37.2,4.9],[39,6.4],[40.5,5.4],[41.6,5.0],[42.42,2.95]]),fv=K(t,[[33.63,26],[34.7,18],[36,44],[37.5,44],[39.1,18],[40.4,42],[41.9,22]]),pit=K(t,[[33.63,0],[34.6,0],[36,-.1],[36.98,.12],[37.6,.1],[39,-.04],[40.5,.0],[42,.03]]);
 const hg=ss(40.9,41.75,t);shot(V(lp(x+K(t,[[33.63,-.45],[34.15,-.3],[34.9,-.7],[36,.5],[36.98,-.9],[37.8,-.4],[39,0]]),lp((x+XT+3.2)/2,XT+2.7,ss(41.7,42.42,t)),hg),lp(y+K(t,[[33.63,1.42],[34.6,1.65],[36,2.0],[36.98,1.7],[39,1.9],[40.5,1.7]]),YT+1.25,hg),0),h,fv,yaw,pit,0,1.4*(1-dk)+.5+4*Math.exp(-Math.max(0,t-DAWN)*5)*(t>DAWN?1:0),t);
 ring.quaternion.copy(cam.quaternion);k.base(t,x,y,dk);sky(t,dk);const f=k.lightning(t,x,y);env.uAmb.value.lerp(C('#e6eeff'),f*.6);
 light(env,1,hero.world(V(.3,1.5,.6)),'#ffb452',3.0,.8*(1-ss(33.7,34.8,t))+.9*Math.exp(-Math.abs(t-DAWN-.1)*5));k.rain.set(t,V(x,y+1.8,1.5),.55*(1-ss(DAWN,DAWN+.4,t)));k.drift.set(t,V(x,y+1.8,.6),.9*ss(DAWN,38,t));
 sumG.position.set(XT+3,YT+2.5,-3);sumG.material.opacity=.75*(1-dk)*ss(34.4,35.4,t);sumG.scale.setScalar(26);
 k.mist.forEach(([s,a,b,c],i)=>{const m=Math.sin(Math.PI*cl((t-37.55-a*.35)/1.0));s.visible=m>.01;s.position.set(x+(b-.5)*5,y+4.5-(t-37.5)*4.6*(.8+.4*c)+a*1.5,.9+c*1.6);s.scale.setScalar(3+3*a);s.material.opacity=.5*m});
 k.rays.forEach((r,i)=>{r.visible=dk>.02;r.position.set(x-3+i*2.1,y+5.2,-4-i*.8);r.rotation.z=.28+i*.05;r.material.opacity=.13*dk*(1-.4*Math.sin(t*.7+i))});
 Object.assign(post,{bloom:lp(.7,.5,dk),bt:lp(.62,.86,dk),vig:lp(1,.55,dk),shutter:.85,dof:.55,focus:cam.position.distanceTo(V(x,y+1.2,0)),range:lp(8,11,dk),flash:.75*Math.exp(-(t-33.63)*9)*(t<34.2?1:0)+(t>DAWN?.85*Math.exp(-(t-DAWN)*6):0)+f*.05});post.flashC.set('#fff0cc');
 return{scene:S,texts:[{s:'TOMORROW',at:TM.world(TM.headW.clone().add(V(0,.3,0))),dy:-22,a:Math.min(ss(34.8,35.1,t),1-ss(36.9,37.1,t)),z:44,ls:9,c:'#a9d2ff'},{s:"I DIDN'T DO IT ALONE.",at:V(XT+2.7,YT+2.3,0),dy:-40,a:ss(41.85,42.1,t),z:50,w:800,c:'#fff6e0'}]}}
/* 42.42-47: abrazo y 2027 */
const CL=[];{const r=rng(8);for(let i=0;i<16;i++){const f=i/16,w=15+r()*9,z=4+r()*3;const p=plane(S,w,w*.45,k.dawnMat[i%3],[0,0,z]);p.renderOrder=4;p.visible=false;CL.push([p,((i*7)%16/15-.5)*36,-19.5-f*14,z])}}
export const DG=[34,34.5,35,35.5].map(B);
export function cima(t){common(t);const{p}=heroUp(42.419);const b=Math.sin((t-42.42)*2.2)*.012;hero.set({...p,lean:p.lean+b,hy:-.95,hr:.1},{hood:0,band:0,eyes:1,blink:1,smile:1,brow:.9,t});TM.g.visible=false;k.platform.visible=true;parents(t,1);k.dg.visible=true;
 const cx=XT-6.1,cy=YT-7.6;const q=t<43.04?0:1-Math.pow(1-cl((t-43.0)/2.0),3.4);const lh=Math.log(2.95),l2=Math.log(49),dr=(t-43.04)/4;const h=Math.exp(lp(lh-.04*cl((t-42.42)/.62),l2,q))*(1+.02*Math.max(0,dr));const qq=(h-2.8)/46.2;
 shot(V(lp(XT+2.7,cx,cl(qq)),lp(YT+1.25,cy,cl(qq)),0),h,lp(22,30,q),lp(-.16,-.10,q)+.05*Math.max(0,dr),lp(.03,.02,q),0,.4,t);k.base(t,XT,YT,1);env.uFogN.value=70;env.uFogF.value=420;CL.forEach(([p,a,b,z])=>{p.position.set(XT-7+a+t*.35,YT+b,z)});k.cl2.forEach(([p],i)=>{if(i>=26)p.visible=false});sky(t,1);k.stairs(XT-9.5,N+1,1,Math.round((XT-19.5)/R));
 k.digits.forEach(({m,gl},i)=>{const t0=DG[i],on=ou((t-t0)/.22),pk=t>t0?Math.exp(-(t-t0)*4):0;m.material.forEach((mm,j)=>{mm.uniforms.uColor.value.set(j?'#a8705a':'#4a3a6b').lerp(C(j?'#e88a2a':'#ffd267'),on);mm.uniforms.uGlow.value=on*(j?.55:.92)});m.scale.setScalar(1);gl.material.opacity=.5*on+.5*pk});
 k.drift.set(t,V(XT+2.7,YT+1.8,.6),.9);k.rays.forEach((r,i)=>{r.visible=true;r.position.set(XT-12+i*5,YT+4,-9-i*.8);r.scale.setScalar(2.6);r.rotation.z=.28+i*.05;r.material.opacity=.11});ring.visible=false;
 Object.assign(post,{bloom:.5,bt:.86,vig:.55,shutter:.7,dof:.4*(1-cl(q*3)),focus:cam.position.distanceTo(V(XT+2.7,YT+1.2,0)),range:6,fade:ss(46.62,46.97,t)});
 return{scene:S,texts:[{s:"I DIDN'T DO IT ALONE.",at:V(XT+2.7,YT+2.3,0),dy:-40,a:1-ss(43.05,43.25,t),z:50,w:800,c:'#fff6e0'},{s:"DON'T WAIT\nFOR TOMORROW.",x:540,y:520,a:Math.min(ss(45.05,45.3,t),1-ss(46.66,46.95,t)),z:82,w:800,ls:3,c:'#fffaf0'}]}}
