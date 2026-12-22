// Los carros: el monoplaza (YOU y sus rivales) y el futurista (TOO LATE). Miran hacia +x; 1 unidad = 1 metro
import {T,V,C,cl,lp,ss,TAU,mat,inkMat,mesh,glow,canvas,rng,flat} from './motor.js';import {cone} from './personajes.js';import {Fusion,loft,tubo,ala,placa,curva,M4,secc} from './piezas.js';
const S3=2950,HL=2232;
// pintura proyectada: dos costados y vista de arriba. f(x, vista, k) dibuja en metros (x hacia +x, y hacia arriba)
export function librea(f){return canvas(S3,HL,(x,w,h)=>{const e=w/5.9;
 for(const[y0,esp]of[[.56*h,0],[.28*h,1]]){x.save();x.beginPath();x.rect(0,y0-.28*h,w,.28*h);x.clip();x.translate(2.95*e,y0);x.scale(e,-e*(.28*h/1.25)/e);f(x,'lado',(s,px,py,z,o={})=>{x.save();x.translate(px,py);x.scale(esp?-1:1,-1);x.transform(1,0,o.inc??-.18,1,0,0);x.font=`${o.w||900} ${z}px Inter`;x.textAlign='center';x.textBaseline='middle';if(o.ls)x.letterSpacing=o.ls+'px';if(o.st){x.lineJoin='round';x.lineWidth=z*(o.sw||.22);x.strokeStyle=o.st;x.strokeText(s,0,0)}x.fillStyle=o.c||'#fff';x.fillText(s,0,0);x.restore()});x.restore()}
 x.save();x.translate(2.95*e,.78*h);x.scale(e,.44*h/2.1);f(x,'arriba',(s,px,pz,z,o={})=>{x.save();x.translate(px,pz);x.rotate(o.rot??Math.PI/2);x.font=`${o.w||900} ${z}px Inter`;x.textAlign='center';x.textBaseline='middle';if(o.st){x.lineJoin='round';x.lineWidth=z*(o.sw||.22);x.strokeStyle=o.st;x.strokeText(s,0,0)}x.fillStyle=o.c||'#fff';x.fillText(s,0,0);x.restore()});x.restore()})}
const poli=(x,P,c)=>{x.fillStyle=c;x.beginPath();P.forEach((p,i)=>p.length>2?x.quadraticCurveTo(p[2],p[3],p[0],p[1]):i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.fill()};
const raya=(x,P,c,w)=>{x.strokeStyle=c;x.lineWidth=w;x.lineJoin='round';x.lineCap='round';x.beginPath();P.forEach((p,i)=>p.length>2?x.quadraticCurveTo(p[2],p[3],p[0],p[1]):i?x.lineTo(...p):x.moveTo(...p));x.stroke()};
// colores de un equipo: a principal, b oscuro, c claro, n numero, s letrero
export const pinta=o=>librea((x,v,txt)=>{x.fillStyle=o.a;x.fillRect(-3,-1.3,6,2.6);
 if(v=='lado'){poli(x,[[3,-.1],[3,.215],[1.35,.41,2.2,.335],[.62,.44],[.40,.375],[-.45,.335,-.1,.35],[-1.6,.23],[-3,.3],[-3,-.1]],o.b);raya(x,[[3,.235],[1.35,.43,2.2,.355],[.62,.46],[.40,.395],[-.45,.355,-.1,.37],[-1.6,.25],[-3,.32]],o.c,.034);
  poli(x,[[-1.05,1.25],[-1.75,.35],[-2.95,.35],[-2.95,1.25]],o.b);raya(x,[[-1.0,1.25],[-1.72,.32]],o.c,.05);
  raya(x,[[.93,.8],[.93,.2]],'rgba(20,10,20,.35)',.008);raya(x,[[1.72,.8],[1.72,.2]],'rgba(20,10,20,.35)',.008);raya(x,[[-.15,.70],[-1.5,.45]],'rgba(20,10,20,.28)',.007);
  txt(o.n,-.98,o.n.length>1?.735:.70,o.n.length>1?.27:.34,{c:o.c,st:o.b});if(o.s)txt(o.s,-.30,.500,o.z||.15,{c:o.c,st:o.b,sw:.2,ls:.004})}
 else{x.fillStyle=o.b;for(const s of[-1,1])poli(x,[[3,s*.055],[1.6,s*.10],[.75,s*.17],[.75,s*.5],[3,s*.5]],o.b);for(const s of[-1,1])raya(x,[[3,s*.045],[1.6,s*.088],[.7,s*.158]],o.c,.022);txt(o.n,1.42,0,.20,{c:o.c,st:o.b});poli(x,[[-1.35,-.6],[-1.75,0],[-1.35,.6],[-3,.6],[-3,-.6]],o.b);for(const s of[-1,1]){raya(x,[[.3,s*.62],[-.9,s*.55],[-1.5,s*.36]],o.c,.03)}}});
/* ---------- monoplaza ---------- */
export const RU=.36,EJ=[1.80,-1.80];
const AC='#ffffff',CARB='#20232e',CARB2='#2c303e';
export const cuerpoF1=(()=>{const F=new Fusion(),L=new Fusion();
 F.add(loft([[2.80,.225,0,.05,.03],[2.66,.245,0,.082,.05],[2.3,.315,0,.108,.078],[1.8,.405,0,.142,.115],[1.3,.468,0,.185,.158],[.85,.495,0,.245,.192],[.45,.49,0,.315,.205],[.05,.48,0,.355,.212],[-.4,.485,0,.36,.225],[-.8,.5,0,.33,.24]],{n:36}),'#fff',{liv:1});
 F.add(loft([[-.40,.985,0,.098,.085,2.4],[-.50,.955,0,.135,.135,2.3],[-.75,.865,0,.185,.20,2.2],[-1.05,.745,0,.225,.245,2.2],[-1.45,.61,0,.205,.235,2.2],[-1.9,.49,0,.135,.175,2.2],[-2.32,.42,0,.062,.095,2.2]],{n:32}),'#fff',{liv:1});
 F.add(new T.CylinderGeometry(.078,.078,.02,24),'#0b0c12',{p:[-.392,.985,0],r:[0,0,Math.PI/2],s:[.86,1,1.1],ink:0});                                      // boca de aire
 F.add(placa([[-.86,1.02],[-1.15,1.03,-1.0,1.045],[-2.2,.86],[-2.24,.48],[-1.7,.52],[-1.0,.72]],.018),'#fff',{liv:1});                         // aleta
 F.add(new T.BoxGeometry(.11,.042,.14),'#e8f23a',{p:[-.42,1.105,0]});F.vara([-.42,1.05,0],[-.42,1.10,0],.02,CARB);                                // camara de tele
 F.add(placa([[-2.05,.40],[-2.42,.36],[-2.50,.50],[-2.38,.80],[-2.25,.80],[-2.30,.52]],.03),CARB);                                                    // soporte del aleron
 // piso y difusor
 {const P=[[1.18,-.16],[1.02,-.34],[.70,-.70],[-1.18,-.74],[-1.40,-.52],[-2.12,-.50],[-2.12,.50],[-1.40,.52],[-1.18,.74],[.70,.70],[1.02,.34],[1.18,.16]];F.add(placa(P,.035),CARB,{m:new T.Matrix4().makeBasis(V(1,0,0),V(0,0,1),V(0,-1,0)).setPosition(0,.075,0)});F.add(placa([[-1.45,.07],[-2.35,.30],[-2.35,.10],[-1.6,.05]],.92),'#15171f')}
 // cabina: hueco, reposacabezas
 F.add(new T.SphereGeometry(1,30,14),'#0c0d14',{p:[-.02,.655,0],s:[.47,.062,.245],ink:0});F.add(curva([[.10,.70,.245],[-.18,.735,.262],[-.38,.755,.18],[-.44,.76,0],[-.38,.755,-.18],[-.18,.735,-.262],[.10,.70,-.245]],.052,36,12),CARB2);
 // halo
 const HA=[[-.50,.78,.285],[-.40,.93,.305],[-.14,1.005,.292],[.12,1.02,.235],[.30,1.0,.12],[.355,.985,0],[.30,1.0,-.12],[.12,1.02,-.235],[-.14,1.005,-.292],[-.40,.93,-.305],[-.50,.78,-.285]];F.add(curva(HA,.031,54,12),'#3a4052');F.add(curva([[.355,.985,0],[.42,.86,0],[.56,.66,0]],.026,14,10),'#3a4052');
 // aleron delantero: 4 elementos que se curvan hacia afuera
 [[2.70,.082,.25,.10,.13,0],[2.545,.118,.17,.32,.14,.17],[2.44,.166,.145,.50,.13,.17],[2.352,.222,.125,.68,.12,.19]].forEach(([x,y,c,a,k,z0],i)=>{for(const s of z0?[1,-1]:[1])F.add(ala(u=>{const z=z0?s*lp(z0,.955,u):lp(-.955,.955,u),e=Math.abs(z)/.955;return{z,x:x-.24*Math.pow(e,1.8)*(1-.12*i)+(e<.18?.03:0),y:y+(.055+.012*i)*Math.pow(e,2.2)-.010*Math.sin(Math.PI*e),c:c*(1-.16*e),a:a*(1-.22*e),k,g:.009}},z0?14:26),i==1?'#fff3df':i==3?AC:CARB,i==3?{liv:2}:{})});
 for(const s of[1,-1]){F.add(placa([[2.72,.035],[2.60,.19,2.72,.12],[2.36,.33,2.5,.27],[2.17,.33],[2.15,.035]],.016),'#fff',{liv:1,p:[0,0,s*.962]});F.vara([2.62,.20,s*.055],[2.66,.10,s*.06],.016,CARB)}
 // aleron trasero
 for(const[x,y,c,a]of[[-2.26,.80,.30,.16],[-2.47,.885,.19,.78]])F.add(ala(u=>{const z=lp(-.515,.515,u),e=Math.pow(Math.abs(z)/.515,7);return{z,x:x-.02*e,y:y-.10*e*(c>.2?1:.4),c,a,k:.14,g:.012}},26),c>.2?CARB:'#fff',c>.2?{}:{liv:1});
 for(const s of[1,-1]){F.add(placa([[-2.06,.78],[-2.12,.93,-2.05,.92],[-2.62,.955],[-2.66,.86],[-2.55,.62,-2.60,.72],[-2.48,.36],[-2.24,.36],[-2.20,.56,-2.20,.46]],.016),'#fff',{liv:1,p:[0,0,s*.525]})}
 F.add(ala(u=>({z:lp(-.50,.50,u),x:-2.34,y:.43,c:.17,a:.35,k:.12,g:.010}),8),CARB);
 // pontones
 for(const s of[1,-1]){F.add(loft([[.46,.505,s*.485,.155,.125,3.2,2.8],[.34,.50,s*.51,.195,.165,3.2,2.6],[.05,.475,s*.535,.215,.19,3.2,2.4],[-.4,.43,s*.525,.21,.19,3,2.3],[-.9,.365,s*.46,.185,.165,2.8,2.2],[-1.35,.295,s*.37,.14,.13,2.6,2.2],[-1.75,.235,s*.29,.075,.08,2.4,2.2]],{n:30}),'#fff',{liv:1});F.add(placa([[0,0],[0,.19],[.27,.21],[.27,.02]],.02,{b:.012}),'#0b0c12',{m:M4([.462,.405,s*.485+(s>0?.135:.135)],[0,Math.PI/2,0]),ink:0});
  F.vara([.40,.62,s*.30],[.47,.735,s*.50],.012,CARB);F.add(loft([[.44,.755,s*.565,.10,.036],[.50,.755,s*.565,.105,.042],[.56,.755,s*.565,.085,.028]],{n:16,m:2}),'#fff',{liv:1});F.caja(.006,.052,.17,'#9fc0e8',[.436,.755,s*.565],{ink:0});
  // suspension
  for(const[a,b]of[[[1.98,.47,.13],[1.82,.47,.68]],[[1.52,.49,.16],[1.80,.47,.68]],[[2.02,.33,.10],[1.83,.24,.68]],[[1.50,.32,.15],[1.78,.24,.68]],[[1.88,.36,.12],[1.90,.36,.68]],[[-1.50,.55,.14],[-1.80,.50,.60]],[[-1.98,.50,.10],[-1.84,.50,.60]],[[-1.45,.28,.2],[-1.78,.24,.60]],[[-2.05,.30,.12],[-1.84,.24,.60]]])F.vara([a[0],a[1],s*a[2]],[b[0],b[1],s*b[2]],.0155,CARB2);
  for(let i=0;i<3;i++)F.add(placa([[1.12-i*.05,.09],[1.10-i*.05,.30],[.80,.34],[.78,.09]],.012),CARB,{p:[0,0,s*(.34+.09*i)],r:[0,s*-.16,0],ink:1})}
 return F})();
export function rueda(w,col){const F=new Fusion(),p=[[.10,-w/2+.03],[.235,-w/2+.012],[.245,-w/2+.004],[.325,-w/2+.006],[.352,-w/2+.03],[.36,-w/2+.07],[.36,w/2-.07],[.352,w/2-.03],[.325,w/2-.006],[.245,w/2-.004],[.235,w/2-.012],[.10,w/2-.03]].map(a=>new T.Vector2(...a));
 const X=[Math.PI/2,0,0];F.add(new T.LatheGeometry(p,40),'#1c1e27',{r:X});for(const s of[1,-1]){const z=s*(w/2-.004);F.add(new T.CylinderGeometry(.236,.236,.012,36),'#333849',{r:X,p:[0,0,s*(w/2-.026)],ink:0});
  for(let i=0;i<2;i++){const g=new T.RingGeometry(.286,.312,20,1,i*Math.PI+.25,Math.PI-.95);F.add(g,col,{p:[0,0,z+s*.004],r:[0,s>0?0:Math.PI,0],ink:0,glow:.12})}
  for(let i=0;i<5;i++){const a=i/5*TAU;F.add(placa([[.05,-.016],[.05,.016],[.215,.052],[.215,-.022]],.008),i?'#5b6278':col,{m:M4([0,0,s*(w/2-.016)],[0,0,a]),ink:0})}F.add(new T.CylinderGeometry(.045,.045,.03,18),col,{r:X,p:[0,0,s*(w/2-.014)],ink:0})}return F}
const RD=new Map();const rued=(w,c)=>{const k=w+c;if(!RD.has(k))RD.set(k,rueda(w,c));return RD.get(k)};
// casco: o.a color, o.b franja, o.ojos color de los ojos que brillan en la visera (rivales)
export function casco(env,o){const g=new T.Group(),F=new Fusion(),r=.176;F.add(new T.SphereGeometry(r,40,28),o.a,{s:[1.05,1.02,.98]});F.add(loft([[-.02,-.10,0,.145,.075,2.4],[.10,-.105,0,.14,.072,2.6],[.175,-.10,0,.10,.052,2.8],[.198,-.098,0,.07,.032,2.8]],{n:24}),o.a);
 const vz=new T.SphereGeometry(r*1.035,40,10,Math.PI/2+.42+Math.PI/2-1.62,2.4,1.18,.50);F.add(vz,'#10131f',{s:[1.055,1.02,.99],r:[0,-.0,0],ink:0});
 const st=new T.TorusGeometry(r*1.028,.012,6,40,Math.PI*1.02);F.add(st,o.b,{s:[1.05,1.02,1],r:[0,0,.42],ink:0});for(const s of[1,-1])F.add(new T.TorusGeometry(r*.985,.008,6,40,Math.PI*1.0),o.b,{s:[1.05,1.02,1],r:[s*.24,0,.44],ink:0});
 F.add(new T.BoxGeometry(.05,.02,.16),o.b,{p:[-.165,.09,0],r:[0,0,.5]});F.mesh(env,{glos:.9,ink:.013},g);
 const br=new T.Mesh(new T.SphereGeometry(r*1.045,24,4,Math.PI/2+.42+Math.PI/2-1.35,.9,1.26,.10),mat(env,'#bcd6ff',{glow:1,op:.5,tr:1,dw:false}));br.scale.set(1.055,1.02,.99);g.add(br);g.brillo=br;
 if(o.ojos){g.ojos=[];for(const s of[1,-1]){const e=new T.Mesh(o.reloj?new T.PlaneGeometry(.1,.05):placa([[-.03,-.014],[-.026,.020],[.036,.006+(o.furia??.006)],[.032,-.014]],.004),new T.MeshBasicMaterial({color:C(o.ojos)}));const a=s*.40;e.position.set(Math.cos(a)*r*1.115,.012,Math.sin(a)*r*1.06);e.rotation.set(0,Math.PI/2-a,0);e.scale.x=s>0?1:-1;g.add(e);g.ojos.push(e)}g.luz=glow(g,[.22,.01,0],.42,o.ojos,.35)}
 return g}
export class Auto{
 // o: a,b,c colores, n numero, s letrero, rueda color, casco{...}
 constructor(par,env,o){this.o=o;const g=this.g=new T.Group();par.add(g);const B=this.b=new T.Group();g.add(B);this.env=env;
  const cu=cuerpoF1.mesh(env,{liv:pinta(o),acc:o.a,glos:1,ink:.0155},B);this.m=cu;
  this.r=[[EJ[0],.82,.29],[EJ[0],-.82,.29],[EJ[1],.785,.375],[EJ[1],-.785,.375]].map(([x,z,w],i)=>{const d=new T.Group(),s=new T.Group();d.position.set(x,RU,z);g.add(d);d.add(s);rued(w,o.rueda||'#3d8bff').mesh(env,{ink:.0155,glos:.35,nr:.72},s);return{d,s,del:i<2}});
  this.k=casco(env,o.casco||{a:o.a,b:o.c});this.k.position.set(-.10,.845,0);B.add(this.k);
  // luz roja de lluvia
  const l=this.luzM=new T.MeshBasicMaterial({color:C('#ff2a1e')});const lb=new T.Mesh(new T.BoxGeometry(.03,.13,.085),l);lb.position.set(-2.44,.40,0);B.add(lb);this.lz=glow(B,[-2.50,.40,0],.9,'#ff2a1c',.8);this.lz2=glow(B,[-2.55,.40,0],3.2,'#ff2010',.18);
  if(o.at)this.at=o.at;const tr=canvas(512,96,(x,w,h)=>{x.fillStyle=o.b;x.fillRect(0,0,w,h);x.fillStyle=o.c;x.font='900 66px Inter';x.textAlign='center';x.textBaseline='middle';x.letterSpacing='4px';x.fillText(o.trasero||o.s||'',w/2,h/2+4)});const t=new T.Mesh(new T.PlaneGeometry(.92,.165),mat(env,'#ffffff',{map:tr,band:1}));t.position.set(-2.565,.872,0);t.rotation.set(0,-Math.PI/2,0);t.rotation.order='YXZ';t.rotation.x=-.80+.78;B.add(t);this.letrero=t}
 // x,y,z,yaw en el mundo; o: dir (giro de ruedas), giro (metros recorridos), cab (cabeceo), rol, y, mira (cabeza), luz 0..1
 set(p,yaw,o={}){this.g.position.set(p.x,p.y||0,p.z);this.g.rotation.set(0,yaw,0);this.b.rotation.set(o.rol||0,0,o.cab||0);this.b.position.y=(o.alto||0);const a=-(o.giro||0)/RU;this.r.forEach((r,i)=>{r.d.rotation.y=r.del?(o.dir||0):0;r.s.rotation.z=(r.del?(o.giroD??o.giro??0):(o.giro||0))/-RU});this.k.rotation.set((o.ladea||0),(o.mira||0),(o.agacha||0),'YZX');const L=o.luz??1;this.luzM.color.set('#ff2a1e').multiplyScalar(.25+.75*L);this.lz.material.opacity=.8*L;this.lz2.material.opacity=.2*L;this.g.updateMatrixWorld(true);return this}
 mundo(x,y,z){return this.b.localToWorld(V(x,y,z))}
 ver(v){this.g.visible=v}}

/* ---------- TOO LATE: el carro futurista. Ruedas tapadas, cupula cerrada y neon azul; su cara es un reloj que marca 0:00 ---------- */
const NEO='#58c4ff',NG='#0e111b',NG2='#171b29';
const cuerpoTL=(()=>{const F=new Fusion();
 F.add(loft([[3.08,.150,0,.34,.018,3,3],[2.75,.185,0,.37,.055,3,3],[2.2,.255,0,.33,.12,3,3],[1.5,.335,0,.33,.20,2.8,3],[.8,.40,0,.42,.27,2.6,3.2],[0,.43,0,.50,.31,2.5,3.4],[-.8,.44,0,.52,.33,2.4,3.4],[-1.6,.46,0,.46,.29,2.3,3.2],[-2.3,.50,0,.33,.18,2.3,3],[-2.95,.55,0,.20,.05,2.4,3]],{n:40}),'#fff',{liv:1});
 for(const s of[1,-1]){
  F.add(loft([[2.86,.20,s*.80,.035,.035],[2.62,.30,s*.81,.12,.17],[2.2,.40,s*.825,.185,.335],[1.75,.425,s*.83,.20,.39],[1.3,.40,s*.82,.185,.35],[.85,.31,s*.77,.12,.22],[.40,.23,s*.70,.04,.07]],{n:30}),'#fff',{liv:1});
  F.add(loft([[-.62,.26,s*.74,.04,.08],[-1.05,.40,s*.80,.17,.30],[-1.55,.47,s*.845,.23,.42],[-1.95,.485,s*.85,.235,.44],[-2.4,.485,s*.845,.19,.36],[-2.85,.50,s*.83,.09,.19],[-3.12,.52,s*.82,.02,.04]],{n:30}),'#fff',{liv:1});
  F.add(placa([[2.95,.10],[2.70,.16],[1.0,.16],[.7,.10]],.62),NG2,{p:[0,0,s*.58]});F.add(placa([[-.9,.30],[-1.2,.40],[-2.5,.46],[-2.8,.42],[-2.4,.32]],.55),NG2,{p:[0,0,s*.60]});
  F.add(placa([[-2.05,.80],[-2.75,1.10,-2.5,1.08],[-3.22,1.14],[-3.10,.60],[-2.5,.62]],.024),'#fff',{liv:1,p:[0,0,s*.86],r:[s*.06,0,0]});
  // neon
  F.add(curva([[2.80,.235,s*.80],[2.55,.50,s*.815],[2.15,.735,s*.825],[1.75,.822,s*.83],[1.3,.755,s*.82],[.85,.535,s*.77],[.5,.32,s*.72]],.013,40,8),NEO,{glow:1,ink:0});
  F.add(curva([[-.66,.33,s*.74],[-1.05,.70,s*.80],[-1.55,.895,s*.845],[-1.98,.930,s*.85],[-2.4,.85,s*.845],[-2.9,.67,s*.83],[-3.12,.555,s*.82]],.013,40,8),NEO,{glow:1,ink:0});
  F.add(curva([[-2.06,.815,s*.86],[-2.45,1.03,s*.863],[-2.78,1.10,s*.866],[-3.21,1.145,s*.87]],.012,20,8),NEO,{glow:1,ink:0});
  F.add(curva([[1.55,.505,s*.17],[.9,.60,s*.285],[.2,.665,s*.335],[-.5,.70,s*.325],[-1.2,.69,s*.24],[-1.9,.665,s*.11]],.0095,40,8),NEO,{glow:1,ink:0});
  F.add(new T.CylinderGeometry(.335,.335,.03,44),'#090b12',{r:[Math.PI/2,0,0],p:[1.75,.375,s*1.022]});F.add(new T.CylinderGeometry(.355,.355,.03,44),'#090b12',{r:[Math.PI/2,0,0],p:[-1.9,.385,s*1.076]});
  F.caja(.05,.028,.50,'#dff4ff',[2.93,.172,s*.52],{glow:1,ink:0,r:[0,s*.22,0]})}
 F.add(placa([[1.1,.05],[1.1,.13],[-1.4,.13],[-1.6,.05]],1.62),NG2);F.caja(.10,.03,1.70,NG,[-3.14,1.13,0]);F.caja(.03,.034,1.66,NEO,[-3.20,1.13,0],{glow:1,ink:0});F.caja(.03,.05,1.35,NEO,[-2.97,.56,0],{glow:1,ink:0});
 F.caja(.04,.02,.52,'#dff4ff',[3.076,.160,0],{glow:1,ink:0});
 return F})();
const anillo=r=>{const F=new Fusion();for(let i=0;i<3;i++)F.add(new T.RingGeometry(r-.045,r,24,1,i*TAU/3+.12,TAU/3-.34),NEO,{glow:1,ink:0,p:[0,0,.018]});F.add(new T.RingGeometry(.03,.06,20),NEO,{glow:1,ink:0,p:[0,0,.018]});for(let i=0;i<3;i++)F.add(placa([[.09,-.012],[.09,.012],[r-.08,.03],[r-.08,-.03]],.01),'#2a3350',{m:M4([0,0,.012],[0,0,i*TAU/3]),ink:0});return F};
const an1=anillo(.30),an2=anillo(.315);
export const relojTex=(s,oro=s!='0:00')=>canvas(512,232,(x,w,h)=>{x.scale(2,2);w/=2;h/=2;x.fillStyle='#04070f';x.beginPath();x.roundRect(2,2,w-4,h-4,40);x.fill();x.shadowColor=oro?'#ff9a2a':'#58c4ff';x.shadowBlur=22;x.fillStyle=oro?'#ffe2a0':'#c9efff';x.font='700 100px Etiqueta2';x.textAlign='center';x.textBaseline='middle';x.fillText(s,w/2,h/2+4);x.fillText(s,w/2,h/2+4)});
export class Futuro{
 constructor(par,env){const g=this.g=new T.Group();par.add(g);const B=this.b=new T.Group();g.add(B);
  const liv=librea((x,v,txt)=>{x.fillStyle='#10131e';x.fillRect(-3,-1.3,6,2.6);if(v=='lado'){x.fillStyle='#1b2134';poli(x,[[3,.05],[1.7,.30],[.6,.26],[-.6,.20],[-3,.35],[-3,-.1],[3,-.1]],'#1a2033');txt('0:00',-1.92,.72,.17,{c:'#9fdcff',inc:-.25});for(const X of[.35,.2,.05])raya(x,[[X,.62],[X-.18,.30]],'#24304e',.03)}else{for(const s of[-1,1]){poli(x,[[3,s*.12],[1.3,s*.20],[.2,s*.36],[-.4,s*.5],[-.4,s*.42],[.2,s*.28],[1.3,s*.13],[3,s*.05]],'#1d2540')}}});
  cuerpoTL.mesh(env,{liv,glos:1.25,ink:.0155},B);
  this.r=[[1.75,.375,1.036,an1,.335],[-1.9,.385,1.09,an2,.355]].flatMap(([x,y,z,F,r])=>[1,-1].map(s=>{const m=F.mesh(env,{side:T.DoubleSide},B);m.position.set(x,y,s*z);m.rotation.y=s>0?0:Math.PI;return[m,s,r]}));
  // piloto: casco negro con un reloj por cara
  const k=this.k=new T.Group();k.position.set(.02,.90,0);k.scale.setScalar(1.22);B.add(k);mesh(new T.SphereGeometry(.17,34,24),mat(env,'#0b0d16',{glos:1}),inkMat(env,.012),k);this.tx={};const pl=new T.Mesh(new T.SphereGeometry(.176,30,12,-Math.PI/2-.72+Math.PI/2+Math.PI/2+Math.PI/2,1.44,1.24,.62),new T.MeshBasicMaterial({map:this.tex('0:00'),transparent:true}));k.add(pl);this.cara=pl;this.kl=glow(k,[.24,.0,0],.75,'#58b8ff',.5);
  const gl=loft([[1.45,.545,0,.09,.02],[1.0,.66,0,.20,.165],[.45,.80,0,.27,.335],[-.1,.82,0,.285,.375],[-.7,.78,0,.25,.315],[-1.3,.675,0,.16,.19],[-1.95,.61,0,.05,.085]],{n:34});this.vid=new T.Mesh(gl,mat(env,'#27406a',{op:.30,tr:1,dw:false,glos:3.2}));this.vid.renderOrder=3;B.add(this.vid);const arc=new Fusion();for(const x of[.98,-.62])arc.add(curva([0,1,2,3,4,5,6].map(i=>{const a=i/6*Math.PI,q=x>0?[.205,.170,.660]:[.258,.330,.787];return[x,q[2]+q[1]*Math.sin(a),q[0]*Math.cos(a)]}),.011,20,8),NG);arc.mesh(env,{ink:.009,glos:1},B);
  this.gl=[glow(B,[2.95,.18,0],2.6,'#7fd0ff',.5),glow(B,[-3.25,.85,0],2.4,NEO,.5),glow(B,[0,.12,0],[7.5,2.2],'#1e78ff',.22)];this.gl.forEach(q=>q.renderOrder=2)}
 tex(s){return this.tx[s]||=relojTex(s)}
 hora(s){this.cara.material.map=this.tex(s)}
 set(p,yaw,o={}){this.g.position.set(p.x,p.y||0,p.z);this.g.rotation.set(0,yaw,0);this.b.rotation.set(o.rol||0,0,o.cab||0);this.b.position.y=o.alto||0;for(const[m,s,r]of this.r)m.rotation.z=-(o.giro||0)/r*s;this.k.rotation.set(o.ladea||0,o.mira||0,o.agacha||0,'YZX');const L=o.luz??1;this.gl[0].material.opacity=.5*L;this.gl[1].material.opacity=.5*L;this.gl[2].material.opacity=.22*L;this.kl.material.opacity=.5*(o.cara??1);this.g.updateMatrixWorld(true);return this}
 mundo(x,y,z){return this.b.localToWorld(V(x,y,z))}
 ver(v){this.g.visible=v}}
// el equipo de cada uno
export const YO={a:'#ff7a1c',b:'#1d2344',c:'#fff3df',n:'7',s:'MOM & DAD',casco:{a:'#ff7a1c',b:'#fff3df'}};
export const RIV={FEAR:{a:'#7d42bd',b:'#1b1030',c:'#d9b8ff',n:'13',s:'FEAR',z:.17,rueda:'#c79bff',casco:{a:'#2a1742',b:'#8a5cc0',ojos:'#efe2ff',furia:.012}},DOUBT:{a:'#6c959e',b:'#17242b',c:'#cfe9e6',n:'50',s:'DOUBT',z:.17,rueda:'#9fd6d0',casco:{a:'#1d2f36',b:'#6d959a',ojos:'#dffcf6',furia:-.006}},PRESSURE:{a:'#c92c3b',b:'#26090f',c:'#ffd3c4',n:'99',s:'PRESSURE',z:.14,rueda:'#ff6a5c',casco:{a:'#3a0d14',b:'#c23b46',ojos:'#ffe3da',furia:-.02}},
 OTRO1:{a:'#4f5f97',b:'#141828',c:'#b9c4e8',n:'22',s:'EXCUSES',z:.15,rueda:'#8fa4e0',casco:{a:'#1b2136',b:'#6d7cb0',ojos:'#dfe8ff'}},OTRO2:{a:'#3c7a66',b:'#0f1f1a',c:'#bfe6d2',n:'31',s:'SHAME',z:.17,rueda:'#7fd0a8',casco:{a:'#12241e',b:'#4f8f78',ojos:'#dcfff0'}},OTRO3:{a:'#927a44',b:'#221b0c',c:'#ffe7b0',n:'44',s:'REGRET',z:.16,rueda:'#ffd070',casco:{a:'#2a2110',b:'#a58a4c',ojos:'#fff2cf'}}};
