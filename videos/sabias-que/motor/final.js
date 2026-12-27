// final.js: el final propio de la serie. El personaje de cada video, de rodillas en su mundo, se quita el visor y lanza un rayo rojo
// al cielo, a los tiempos de la cancion (33.3 a 45.67 s). Se usa cuando HER tiene al personaje del video.
// Cada entrada de HER: f(o) dibuja al personaje en (0,0) a escala 1; ojo = [x,y,separacion,radio] solo si no usa mirada() ni busto();
// uno = 1 si tiene un solo ojo visto de frente; z = tamaño en los planos cercanos, zl = en los lejanos, dx = corrimiento, ce = signo de la ceja enojada, mano = 1 si se quita el visor con la mano,
// pata = parte del alto que queda escondida al arrodillarse, inc = cuanto se echa hacia atras al tirar al cielo; el mundo de cada uno esta en MUN
let HE=null,finalP=null;
(()=>{   // todo lo demas queda dentro, para no chocar con los nombres de cada video
const hinca=(ex,{rod,...o})=>{if(!rod){chibi(0,0,1,{...ex,...o});return}const pa=ex.pant||(ex.ella?'#3b2a5e':'#27305f'),y=ex.ella?-70:-116;T('M-22,-66 L-30,-20 L-104,-18',pa,38);RR(-138,-36,38,36,14,'#f4f4fb');G(0,54,0,1,()=>{c.save();c.beginPath();c.rect(-500,-1200,1000,1200+y);c.clip();chibi(0,0,1,{...ex,...o});c.restore()});T('M20,-64 L78,-70 L80,-24',pa,38);RR(58,-28,62,28,14,'#f4f4fb')};
const GENTE=(ex={})=>({f:o=>hinca(ex,o),mano:1,z:.92,pata:.01});
const HER={
  botella:{f:o=>esca(0,0,1,o),z:.9},
  perla:{f:o=>ostra(0,0,1,.8,{...o,dentro:()=>perl(0,-90,84,o.t,1)}),z:.8,pata:-.04},
  medusa:{f:o=>medu(0,0,1,o)},
  camiseta:GENTE({ella:1,ro:'#c9425e'}),
  ballena:{f:o=>ball(0,0,1,o),z:.85,inc:-.46,pata:.16},
  monito:{f:o=>moni(0,0,1,o)},
  perro:{f:o=>perr(0,0,1,{...o,cola:6})},
  caracol:{f:o=>cara(0,0,1,{...o,zur:1}),ojo:[176,-266,27,31]},
  ave:{f:o=>pajo(0,0,1,o)},
  vibra:GENTE(),
  girasol:{f:o=>gira(0,0,1,{...o,g:.35})},
  caballito:{f:o=>cab(0,0,1,o),ojo:[42,-214,0,41],ce:-1},
  rata:{f:o=>rat(0,0,1,o)},
  delfin:{f:o=>delf(0,0,1,o),inc:-.46,pata:.16},
  loro:{f:o=>lor(0,0,1,o),pata:.22},
  aguja:{f:o=>agu(0,0,1,{...o,para:1}),pata:.24},
  mano:GENTE({ro:'#4a9a8a',ro2:'#357468',pant:'#2f3f5a'}),
  robot:{f:o=>rob(0,0,1,{...o,cab:0}),ojo:[44,-406,36,25]},
  lobo:{f:o=>lob(0,0,1,o)},
  nutria:{f:o=>nut(0,0,1,o)},
  ciguena:{f:o=>cig(0,0,1,o),pata:.24},
  metro:GENTE(typeof SR=='undefined'?{}:SR),
  vampiro:{f:o=>vam(0,0,1,o)},
  patito:{f:o=>pati(0,0,1,o)},
  laika:{f:o=>can(0,0,1,{...o,cola:6})},
  bostezo:GENTE(),
  abeja:{f:o=>abe(0,0,1,{...o,bz:0})},
  candados:GENTE(),
  dorado:{f:o=>dor(0,0,1,{...o,burb:0}),ojo:[96,-22,0,34]},
  cosquillas:{f:o=>cereb7(0,0,1,o.t,o)},
  ajolote:{f:o=>ajo(0,0,1,o)},
  kintsugi:{f:o=>tazo(0,0,1,o),z:1.2},
  cigarra:{f:o=>ciga(0,0,1,o),z:1.25},
  ciego:{f:o=>ojon(0,0,1,o),ojo:[0,-190,0,92],uno:1,z:1.8},
  latidos:{f:o=>corj(0,0,1,o),z:1.12},
  avestruz:{f:o=>aves(0,0,1,o)},
  camaleon:{f:o=>cama(0,0,1,o),ojo:[92,-196,0,34]},
  mantis:{f:o=>mant(0,0,1,o),z:1.3},
  pendiente:GENTE({ro:'#7a5ad0',ro2:'#5a40a0'}),
  proyeccion:GENTE(),
  flamenco:{f:o=>flam(0,0,1,o),pata:.24},
  caiman:{f:o=>caim(0,0,1,o)},
  toro:{f:o=>tor(0,0,1,o)},
  tortuga:{f:o=>tortu(0,0,1,{...o,suelo:1})},
  golpe:{f:o=>cerebA(0,0,1,o.t,o)},
  monarca:{f:o=>monar(0,0,1,{...o,v:.5+.5*Math.sin(o.t*3)})},
  gato:{f:o=>gat(0,0,1,o)},
  globo:{f:o=>pglo(0,0,1,o)},
  camello:{f:o=>cam9(0,0,1,o),pata:.24},
  colibri:{f:o=>coli(0,0,1,{...o,posado:1})},
  flor:{f:o=>flr(0,0,1,{...o,abre:1,ta:300,cara:1}),pata:.02,z:.92},
  foco:{f:o=>foqu(0,0,1,o),pata:.0,z:.9},
  serpiente:{f:o=>sier(0,0,1,{...o,len:0})},
  telefono:GENTE({ro:'#6a7a5a',ro2:'#50604a',pant:'#4a4438',pelo:'#c8c8d0'}),
  doradilla:{f:o=>dora(0,0,1,{...o,abre:1,ve:1})},
  cabra:{f:o=>cabr(0,0,1,o)},
  piedra:{f:o=>pied(0,0,1,o),z:1.1},
  nariz:{f:o=>nari(0,0,1,o),z:1.1},
  vaca:{f:o=>vac(0,0,1,{...LOLA,...o})},
  caja:{f:o=>caj(0,0,1,{...o,tor:0}),z:1.1},
  carta:GENTE(typeof BEET=='undefined'?{}:BEET),
  casa:GENTE(typeof FRED=='undefined'?{}:FRED),
  concierto:GENTE(typeof CASH=='undefined'?{}:CASH),
  estrella:{f:o=>estr(0,0,1,o),z:1.05},
  orca:{f:o=>orc(0,0,1,o),z:.85,inc:-.46,pata:.16},
  puno:{f:o=>pulq(0,0,1,o)},
  hambur:{f:o=>hamb(0,0,1,o),z:1.05},
  saguaro:{f:o=>sagu(0,0,1,{...o,br:1})},
  hiena:{f:o=>hien(0,0,1,o)},
  aguila:{f:o=>agui(0,0,1,{...o,al:.42,ale:1})},
  huella:GENTE(typeof ASTRO=='undefined'?{}:ASTRO),
  servilleta:{f:o=>servi(0,0,1,{...o,cara:1})},
  titanic:GENTE(typeof MUSI=='undefined'?{}:MUSI),
  ventana:GENTE(typeof VANG=='undefined'?{}:VANG),
  bumeran:{f:o=>bume(0,-170,1,o),z:1.1},
  koala:{f:o=>koal(0,0,1,o)},
  perezoso:{f:o=>pere(0,0,1,o)},
  erizo:{f:o=>eriz(0,0,1,{...o,pu:1})},
  bici:GENTE(typeof ALI=='undefined'?{}:ALI),
  cebra:{f:o=>cebr(0,0,1,o)},
  monalisa:{f:o=>mona(0,0,1,o)},
  coro:GENTE(typeof SHAKI=='undefined'?{}:SHAKI),
  bolsas:GENTE(typeof BENITO=='undefined'?{}:BENITO),
  semilla:{f:o=>semi(0,0,1,{...o,br:1}),z:1.05},
  copas:{f:o=>arbo(0,0,1,o)},
  pisa:{f:o=>torr(0,0,1,o)},
  langosta:{f:o=>lang(0,0,1,o)},
  jirafa:{f:o=>jira(0,0,1,{...o,nk:.55})},
  canario:{f:o=>cana(0,0,1,o),z:1.05},
  papelito:{f:o=>pape(0,0,1,o),z:1.05},
  bosque:{f:o=>elef(0,0,1,o),z:.98},
  king:{f:o=>bolp(0,0,1,o),z:1.05},
  penal:{f:o=>balo(0,0,1,o),z:1.05},
  rayo:{f:o=>rayi(0,0,1,o),z:1.0},
  tardi:{f:o=>tard(0,0,1,o),z:1.05},
  muelle:{f:o=>barq(0,0,1,o),z:1.0},
  cartero:GENTE(typeof CARTERO=='undefined'?{}:CARTERO),
  burro:{f:o=>burr(0,0,1,o)},
  culpa:{f:o=>can(0,0,1.12,{...o,cola:6,cu:'#d8a060',ca:'#a8683a'})},
  casita:{f:o=>casit(0,0,1,o),z:1.0},
  osopo:{f:o=>osop(0,0,1,o),z:1.0},
  urraca:{f:o=>urra(0,0,1,o),z:1.0},
  tubo:{f:o=>tubi(0,0,1,o),z:1.05},
  cebolla:{f:o=>cebo(0,0,1,{...o,cur:1}),z:1.05},
  eiffel:{f:o=>eiff(0,0,1,{...o,ant:1}),z:.95},
  pluton:{f:o=>plut(0,0,1,o),z:1.05},
  bonsai:{f:o=>bons(0,0,1,o),z:1.0},
  chopin:GENTE(typeof CHOP=='undefined'?{}:CHOP),
  sheeran:GENTE(typeof SHEE=='undefined'?{}:SHEE),
  modric:GENTE(typeof MODR=='undefined'?{}:MODR),
  cuarenta:{f:o=>lata(0,0,1,o),z:1.0},
  gaga:GENTE(typeof GAGA=='undefined'?{}:GAGA),
  nivel:{f:o=>carti(0,0,1,o),z:1.0},
  maripo:{f:o=>mari(0,0,1,o),z:1.0},
  descal:GENTE(typeof BIKI=='undefined'?{}:BIKI),
  consuelo:{f:o=>elef(0,0,1,o),z:.98},
  otono:{f:o=>hojit(0,0,1,o),z:1.0},
  beeth:GENTE(typeof BEET=='undefined'?{}:BEET),
  redmon:GENTE(typeof JIM=='undefined'?{}:JIM),
  magico:GENTE(typeof MAGI=='undefined'?{}:MAGI),
  feo:{f:o=>blobi(0,0,1,o),z:1.05},
  moai:{f:o=>moa(0,0,1,o),z:.98},
  venus:{f:o=>vens(0,0,1,o),z:1.05},
  dueno:{f:o=>roblo(0,0,1,o),z:.95},
  guerra:{f:o=>bandi(0,0,1,o),z:.98},
  monta:GENTE(typeof MANJ=='undefined'?{}:MANJ()),
  cobre:{f:o=>libe(0,0,1,o),z:.95},
  collins:GENTE(typeof COLL=='undefined'?{}:COLL),
  pando:{f:o=>alam(0,0,1,o),z:.92},
  cheque:{f:o=>cheq(0,0,1,o),z:1.05},
  miel:{f:o=>mielu(0,0,1,o),z:1.02},
  everest:{f:o=>evere(0,0,1,o),z:.95},
  paleta:{f:o=>palin(0,0,1,o),z:1.0},
  arroz:{f:o=>murit(0,0,1,o),z:1.0},
  jordan:{f:o=>balon17(0,0,1,o),z:1.05},
  hedy:GENTE(typeof HEDY=='undefined'?{}:HEDY),
  zapas:{f:o=>zapi(0,0,1,o),z:1.0},
  pele:GENTE(typeof PELN=='undefined'?{}:PELN),
  tres:{f:o=>pulpi(0,0,1,o),z:.98},
  groen:{f:o=>tibug(0,0,1,o),z:1.05},
  tibur:{f:o=>tibaz(0,0,1,o),z:1.0},
  lagri:{f:o=>lagi(0,0,1,{bola:1,pies:0,...o}),z:1.05},
  pato:{f:o=>pati18(0,0,1,o),z:1.0},
  satur:{f:o=>satu(0,0,1,o),z:1.0},
  bruno:GENTE(typeof BRUM=='undefined'?{}:BRUM),
  dimari:GENTE(typeof DIMA=='undefined'?{}:DIMA),
  princip:GENTE(typeof ANTO=='undefined'?{}:ANTO),
  caida:{f:o=>balli(0,0,1,o),z:.95},
  wisdom:{f:o=>albi(0,0,1,{anillo:1,...o}),z:1.0},
  ginkgo:{f:o=>ginki(0,0,1,o),z:.95},
  einst:GENTE(typeof EINS=='undefined'?{}:EINS),
  empera:{f:o=>empe(0,0,1,o),z:1.0},
  neptu:{f:o=>neptu20(0,0,1,o),z:1.0},
  curie:GENTE(typeof CURI=='undefined'?{}:CURI),
  yanki:GENTE(typeof YANK=='undefined'?{}:YANK),
  fredi:GENTE(typeof FRES=='undefined'?{}:FRES),
  frida:GENTE(typeof FRIK=='undefined'?{}:FRIK),
  hawki:{f:o=>hawf20(0,0,1,o),mano:1,z:.95},
  koko:{f:o=>gori(0,0,1,o),z:.95},
  kante:GENTE(typeof KANT=='undefined'?{}:KANT),
  arco:{f:o=>arci(0,0,1,o),z:1.0},
  marte:{f:o=>mart(0,0,1,o),z:1.0},
  azul:{f:o=>balli(0,0,1,{...o,co:'#3a72c8'}),z:1.0},
  masa:{f:o=>plasi(0,0,1,o),z:1.0},
  vela:{f:o=>pati18(0,0,1,o),z:1.0},
  selena:GENTE(typeof SELE=='undefined'?{}:SELE),
  togo:{f:o=>husk(0,0,1,{...o,co:'#7e86a0'}),z:1.0},
  sangre:GENTE(typeof HARR=='undefined'?{}:HARR),
  confus:GENTE(typeof CESAR=='undefined'?{}:CESAR),
  islas:{f:o=>isli(0,0,1,{...o,mI:[-250,-250],mD:[250,-250]}),z:.9},
  campa:{f:o=>G(0,-536,0,1,()=>campB(0,0,1,{...o,cara:1,mI:[-250,190],mD:[250,190]})),z:.9},
  winton:GENTE(typeof WINV=='undefined'?{}:WINV),
  mane:GENTE(typeof MANU=='undefined'?{}:MANU)
};
HE=typeof HEROE!='undefined'?(HEROE.gente?{...GENTE(HEROE.gente),...HEROE}:HEROE):typeof v=='string'&&HER[v]||null;   // HEROE: lo define pz_<video>.jsif(!HE)return;
// ---------- donde estan los ojos: se anota al dibujar ----------
let REG=[];
// ---------- color del rayo: rojo si el video no pide otro ----------
const RY={h:'255,16,40',o:'#b80018',c:'#ff1b2d',l:'#ff5a50',p:'#ffc4b0',g:'255,50,60',w:'255,235,225',s0:'#3a0010',s1:'#7a0014',s2:'#ff1226',s3:'#ff4a4a',v1:'255,30,50',v2:'255,120,110',b1:'#ffb8a0',b2:'#ff3a40',b3:'#e80a22',b4:'255,60,60',am:'#f5000f',n1:'#090006'};
const pinta=K=>{const q=[1,3,5].map(i=>parseInt(K.slice(i,i+2),16)),m=(z,k)=>q.map((x,i)=>Math.round(x+(z[i]-x)*k)),N=[0,0,0],B=[255,255,255],h=z=>'#'+z.map(x=>x.toString(16).padStart(2,'0')).join('');Object.assign(RY,{h:m(N,.02).join(','),o:h(m(N,.36)),c:K,l:h(m(B,.32)),p:h(m(B,.74)),g:m(B,.12).join(','),w:m(B,.88).join(','),s0:h(m(N,.8)),s1:h(m(N,.55)),s2:K,s3:h(m(B,.3)),v1:q.join(','),v2:m(B,.4).join(','),b1:h(m(B,.66)),b2:h(m(B,.12)),b3:h(m(N,.1)),b4:m(B,.15).join(','),am:h(m(N,.04))})};
const _mir=mirada;mirada=function(x,y,sep,r,o={}){REG.push([c.getTransform(),x,y,sep,r]);_mir(x,y,sep,r,o)};
const _bus=busto;busto=function(x,y,s,o={}){_bus(x,y,s,o);if(o.parte!='pelo')REG.push([c.getTransform().translate(x,y).scale(s).rotate((o.rot||0)*180/Math.PI),0,8,45,29])};
const MED={};   // ojos y caja del personaje a escala 1
function medir(rod=0){rod=rod?1:0;if(MED[rod])return MED[rod];const g=c,cv=new OffscreenCanvas(1100,1100);c=cv.getContext('2d',{willReadFrequently:true});c.setTransform(.5,0,0,.5,550,650);REG=[];HE.f({t:0,mx:.4,rod});let e=REG[0];if(HE.ojo)e=[new DOMMatrix([.5,0,0,.5,550,650]),...HE.ojo];
  const m=e[0],p=new DOMPoint(e[1],e[2]).matrixTransform(m),k=Math.hypot(m.a,m.b)/.5,d=c.getImageData(0,0,1100,1100).data;let x0=1100,x1=0,y0=1100,y1=0;for(let y=0;y<1100;y+=2)for(let x=0;x<1100;x+=2)if(d[(y*1100+x)*4+3]>90){x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
  c=g;const q=z=>z*2;return MED[rod]={x:(p.x-550)*2,y:(p.y-650)*2,sep:e[3]*k,r:e[4]*k,u:(e[3]?e[3]*k:e[4]*k*.9)+e[4]*k,x0:q(x0-550),x1:q(x1-550),y0:q(y0-650),y1:q(y1-650)}}
// ---------- visor ----------
// una sola pieza oscura con una rendija roja; e=[matriz,x,y,sep,r]; rojo 0..1 = luz de la rendija; br -1..1 = por donde pasa el brillo; ox,oy,gira = corrimiento y giro al quitarselo
const VIS={};function piezas(k){return VIS[k]||(VIS[k]={fuera:P('M-100,-26 C-60,-50 60,-50 100,-26 C106,-14 106,12 100,24 C78,46 34,50 14,38 C6,32 -6,32 -14,38 C-34,50 -78,46 -100,24 C-106,12 -106,-14 -100,-26Z'),rend:P('M-88,-12 C-50,-25 50,-25 88,-12 C93,-6 93,6 88,12 C60,22 -60,22 -88,12 C-93,6 -93,-6 -88,-12Z'),lado:P('M-150,-20 C-80,-34 30,-44 74,-34 C92,-26 94,16 78,30 C50,46 4,40 -26,22 C-70,8 -120,8 -150,6Z'),rendL:P('M-66,-12 C-20,-20 40,-24 72,-18 C82,-10 82,8 72,14 C40,20 -20,12 -66,2Z')})}
function visor(e,{rojo=.6,br=-2,ox=0,oy=0,gira=0,s=1,a=1}={}){if(a<=0)return;const [m,x,y,sep,r]=e,dos=sep||HE.uno,k=(sep?Math.max(sep+r*1.45,r*2.3)/100:HE.uno?r*1.72/100:r*1.32/60)*s,L=dos?'fuera':'lado',R=dos?'rend':'rendL',q=piezas(1);c.save();c.setTransform(m);c.globalAlpha*=a;c.translate(x+ox*r,y+oy*r);c.rotate(gira);c.scale(k,sep?Math.max(k,r*1.16/42):HE.uno?r*.92/42:r*1.3/33);
  T(q[L],'#07060d',9);c.fillStyle=grad(0,-48,0,48,[[0,'#8b8fa6'],[.16,'#4a4c62'],[.5,'#1d1c2b'],[1,'#0c0b14']]);c.fill(q[L]);T(dos?'M-92,-27 C-56,-44 56,-44 92,-27':'M-140,-15 C-80,-28 30,-37 70,-28','rgba(255,255,255,.55)',4);T(q[R],'#07060d',8);
  c.save();c.clip(q[R]);c.fillStyle=RY.s0;c.fillRect(-160,-60,320,120);c.globalAlpha=a*clamp(.35+.65*rojo);c.fillStyle=grad(0,-24,0,24,[[0,RY.s1],[.3,RY.s2],[.5,mz(RY.s3,'#fff4ee',rojo)],[.7,RY.s2],[1,RY.s1]]);c.fillRect(-160,-60,320,120);c.globalAlpha=a*.8;const bx=br*110;F(`M${bx-16},40 L${bx+12},-40 L${bx+34},-40 L${bx+6},40Z`,'rgba(255,255,255,.75)');c.restore();
  for(const l of dos?[-1,1]:[])O(l*97,0,5,9,'#c9ccdb');if(rojo>.05){luz(dos?0:20,0,190,RY.v1,.55*rojo*a);G(dos?0:10,0,0,[1,.16],()=>luz(0,0,230,RY.v2,.8*rojo*a))}c.restore()}
// ojos encendidos
function brasas(e,k,s=1){if(k<=0)return;const [m,x,y,sep,r]=e;c.save();c.setTransform(m);for(const l of sep?[-1,1]:[1]){const X=x+l*sep;c.globalAlpha=clamp(k*1.4);O(X,y,r*1.03,r*1.07,rad(X,y,r*1.07,[[0,'#fff'],[.34*k,'#fff'],[.34*k+.2,RY.b1],[.8,RY.b2],[1,RY.b3]]))}c.globalAlpha=1;for(const l of sep?[-1,1]:[1])luz(x+l*sep,y,r*3.6*s,RY.b4,.75*k);c.restore()}
const punto=(e,l=0)=>new DOMPoint(e[1]+l*e[3],e[2]).matrixTransform(e[0]).matrixTransform(c.getTransform().inverse());   // el ojo, en las coordenadas del plano que se dibuja
// dibuja al personaje: pon() lo coloca; vis = opciones del visor; bra = ojos encendidos; sac 0..1 = se lo quita con la mano (gente) o de un cabezazo
function dibuja(t,pon,m,o,{tinte,vis,bra=0,sac=0,rod=0}={}){const p={t,mx:.4,my:0,boca:.7,cejas:0,...o};p.cejas*=HE.ce||1;if(rod)p.rod=1;let V=vis?{...vis}:null;
  if(HE.mano){const d=sal(sac),hx=150*d,hy=64*d-130*Math.sin(Math.PI*d);if(vis)p.manoD=[lp(60,0,0)+hx*.72*.9+lp(0,14,d),-366+hy*.72+lp(6,20,d)];if(V)Object.assign(V,{ox:hx/29,oy:hy/29,gira:.8*d,s:lp(1,.92,d)})}
  else if(V&&sac>0){const d=sac;Object.assign(V,{ox:-1.2*d-13*d*d,oy:-9.5*d*(1.35-.35*d)-1.5*d,gira:-3.4*d})}
  let e;capa(()=>{REG=[];pon(()=>{if(HE.ojo)REG.push([c.getTransform(),...HE.ojo]);HE.f(p)});e=REG[0]},()=>{c.save();c.resetTransform();if(tinte)tinte();c.restore()});
  if(bra)brasas(e,bra);if(V)visor(e,V);return e}
// con el centro de los ojos en (X,Y) y medio ancho de ojos U
function heroe(t,X,Y,U,o={},q={}){const m=medir(q.rod),s=U/m.u;return dibuja(t,f=>G(X,Y,q.rot||0,[s*(q.dir||1),s],()=>G(-m.x,-m.y,0,1,f)),m,o,q)}
// de rodillas en el suelo (gx,gy), con alto h; las patas quedan detras del borde del suelo, que se dibuja despues
const alto=(h,w)=>{const m=medir(1);return Math.min(h/(m.y1-m.y0),w/(m.x1-m.x0))};
function arrod(t,gx,gy,s,o={},q={}){const m=medir(1),b=m.y1-(HE.pata??.09)*(m.y1-m.y0),cx=q.ojoX?m.x:HE.mano?0:(m.x0+m.x1)/2;return dibuja(t,f=>G(gx,gy-(HE.mano?30:0),(q.rot||0),[s*(q.dir||1),s],()=>G(-cx,-b,0,1,f)),m,o,{...q,rod:1})}
// ---------- humo, rayo y letra ----------
let _SA=null;const _S={};
function soplo(co){if(_S[co])return _S[co];const N=320;if(!_SA){_SA=new Float32Array(N*N);for(let i=0;i<70;i++){const a=az(i,3)*TAU,d=Math.pow(az(i,4),.8)*96,r=22+58*az(i,5)*(1-d/150),x=N/2+Math.cos(a)*d,y=N/2+Math.sin(a)*d;for(let Y=Math.max(0,y-r|0);Y<Math.min(N,y+r);Y++)for(let X=Math.max(0,x-r|0);X<Math.min(N,x+r);X++){const q=1-Math.hypot(X-x,Y-y)/r;if(q>0)_SA[Y*N+X]+=(1-_SA[Y*N+X])*.2*q*q*(3-2*q)}}}
  const cv=new OffscreenCanvas(N,N),g=cv.getContext('2d'),d=g.createImageData(N,N),[r0,g0,b0]=co.split(',').map(Number);for(let i=0;i<N*N;i++){d.data[i*4]=r0;d.data[i*4+1]=g0;d.data[i*4+2]=b0;d.data[i*4+3]=255*_SA[i]+az(i,1)}g.putImageData(d,0,0);return _S[co]=cv}
function humo(t,co,n,{s=1,v=60,y0=0,y1=H,r=5,a=.6,m='screen'}={}){const q=soplo(co);c.save();c.imageSmoothingQuality='high';c.globalCompositeOperation=m;for(let i=0;i<n;i++){const z=r*(.6+.8*az(i,s)),w=128*z,x=((az(i,s+1)*(W+2*w)+v*t*(.5+az(i,s+2)))%(W+2*w)+W+2*w)%(W+2*w)-w,y=lp(y0,y1,az(i,s+3));c.globalAlpha=a*(.5+.5*az(i,s+4));G(x,y,az(i,s+5)*TAU+t*.12*(az(i,s+6)-.5),z,()=>c.drawImage(q,-128,-128,256,256))}c.restore()}
// rayo que nace en p con angulo an, largo L, medio ancho w0 al nacer y w1 al final, fuerza k
function rayo(p,an,L,w0,w1,t,k=1,sd=0){if(k<=0)return;w0*=k;w1*=k;G(p.x,p.y,an,1,()=>{const banda=(q,col,o=.05)=>{c.beginPath();const N=26;for(let j=0;j<=2*N+1;j++){const i=j<=N?j:2*N+1-j,l=j<=N?-1:1,x=L*i/N,w=lp(w0,w1,i/N)*q*(1+o*Math.sin(x*.021-t*95+sd+l)+o*.8*Math.sin(x*.053-t*140+sd*2+l*2));j?c.lineTo(x,l*w):c.moveTo(x,l*w)}c.closePath();c.fillStyle=col;c.fill();O(0,0,w0*q,w0*q,col)};
    c.globalCompositeOperation='screen';for(const [q,a] of[[4.2,.10],[3.1,.13],[2.3,.18],[1.7,.26]])banda(q,`rgba(${RY.h},${a})`,.03);c.globalCompositeOperation='source-over';banda(1.12,RY.o,.07);banda(.98,RY.c);banda(.72,RY.l,.06);banda(.5,RY.p,.07);banda(.32,'#fff',.09);
    for(let i=0;i<16;i++){const u=(az(i,sd+1)+t*(2.6+2*az(i,sd+2)))%1,x=u*L,y=(az(i,sd+3)*2-1)*lp(w0,w1,u)*.86;O(x,y,L*.03+30*az(i,sd+4),2.2+3.4*az(i,sd+5),i%3?'rgba(255,255,255,.75)':RY.p)}});
  luz(p.x,p.y,w0*9,RY.g,.8*k);luz(p.x,p.y,w0*3.6,RY.w,.95*k)}
const chispas=(x,y,t,n,R,sd=0,co='#ffd0b0')=>{for(let i=0;i<n;i++){const u=(t*(1.6+az(i,sd))+az(i,sd+1))%1,a=az(i,sd+2)*TAU,d=R*(.15+.85*sal(u))*(.5+.5*az(i,sd+3)),X=x+Math.cos(a)*d,Y=y+Math.sin(a)*d+120*u*u;T(`M${X.toFixed(1)},${Y.toFixed(1)} l${(Math.cos(a)*26*(1-u)).toFixed(1)},${(Math.sin(a)*26*(1-u)).toFixed(1)}`,co,5*(1-u)+1)}};
const manto=(col,a)=>{if(a>0){c.save();c.resetTransform();c.globalAlpha=clamp(a);c.fillStyle=col;c.fillRect(0,0,W,H);c.restore()}};
const vineta=(a=.6)=>{c.fillStyle=rad(540,900,1250,[[0,'rgba(0,0,0,0)'],[.55,'rgba(0,0,0,0)'],[1,`rgba(4,0,12,${a})`]]);c.fillRect(0,0,W,H)};
function verso(t,a,b,lin,y,px=104){if(t<a||t>=b)return;const k=1+.05*Math.exp(-(t-a)*14),f=clamp((b-t)/.12);G(540,y,0,k,()=>{c.globalAlpha=f;c.font=px+'px LB';c.textAlign='center';c.textBaseline='middle';lin.forEach((s,i)=>{const Y=(i-(lin.length-1)/2)*px*1.24;c.fillStyle='rgba(0,0,0,.8)';c.fillText(s,5,Y+6);c.save();c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=20;c.fillStyle='#fff';c.fillText(s,0,Y);c.restore()})})}
function amorLetra(t,x,y,s){if(t<34.93||t>=36.96)return;const k=s*(1+.35*Math.exp(-(t-34.93)*15)),q=t-34.93;G(x+9*Math.exp(-q*6)*Math.sin(t*95),y+8*Math.exp(-q*6)*Math.cos(t*113),0,k,()=>{c.translate(-652,-274);c.fillStyle='#090006';for(let i=0;i<=7;i++){c.save();c.translate(26*i/7,17*i/7);c.fill(_AM,'evenodd');c.fill(_ROM);c.restore()}T2AM('#090006',20);c.fillStyle=RY.am;c.fill(_AM,'evenodd');c.fill(_ROM)})}
const T2AM=(co,w)=>{c.lineJoin='round';c.lineWidth=w;c.strokeStyle=co;c.stroke(_AM);c.stroke(_ROM)};
// ---------- planos ----------
const tq=(x0,y0,x1,y1,s,m='source-atop')=>()=>{c.globalCompositeOperation=m;c.fillStyle=grad(x0,y0,x1,y1,s);c.fillRect(0,0,W,H)};
const MUN={botella:'desierto',perla:'mar',medusa:'mar',camiseta:'ciudad',ballena:'mar',monito:'selva',perro:'ciudad',caracol:'campo',ave:'selva',vibra:'ciudad',girasol:'campo',caballito:'mar',rata:'ciudad',delfin:'mar',loro:'selva',aguja:'costa',mano:'ciudad',robot:'marte',lobo:'bosque',nutria:'mar',ciguena:'tejados',metro:'ciudad',vampiro:'cueva',patito:'campo',laika:'espacio',bostezo:'ciudad',abeja:'campo',candados:'paris',dorado:'mar',cosquillas:'ciudad',ajolote:'mar',kintsugi:'tejados',cigarra:'bosque',ciego:'ciudad',latidos:'ciudad',avestruz:'desierto',camaleon:'selva',mantis:'campo',pendiente:'ciudad',proyeccion:'ciudad',flamenco:'costa',caiman:'selva',toro:'campo',tortuga:'costa',golpe:'ciudad',monarca:'bosque',gato:'tejados',globo:'mar',camello:'desierto',colibri:'selva'};
const MU=MUN[v]||'campo',AGUA=MU=='mar';
// siluetas del mundo de cada historia, con la base en y; k = escala
function silueta(y,k,col,t,sd=0){c.fillStyle=col;const R=(x,Y,w,h)=>c.fillRect(x,Y,w,h);
  if(MU=='mar'){for(const [x,w,h]of[[80,300,90],[760,420,150],[1080,260,80]])F(`M${x-w/2},${y+4} C${x-w*.3},${y-h*k} ${x-w*.05},${y-h*1.25*k} ${x+w*.1},${y-h*.7*k} C${x+w*.25},${y-h*.9*k} ${x+w*.4},${y-h*.3*k} ${x+w/2},${y+4}Z`,col)}
  else if(MU=='ciudad')for(let i=0;i<15;i++){const w=70+60*az(i,sd+1),x=-60+i*82,h=(120+330*az(i,sd+2))*k*(.55+.45*Math.abs(i-7)/7);R(x,y-h,w,h+10);if(az(i,sd+3)>.6)R(x+w*.4,y-h-46*k,6,50*k)}
  else if(MU=='paris'){for(let i=0;i<14;i++){const x=-60+i*90,h=(70+70*az(i,sd+2))*k;R(x,y-h,86,h+10)}G(800,y+6,0,k*1.05,()=>{F('M-118,0 C-60,-110 -34,-220 -14,-480 L14,-480 C34,-220 60,-110 118,0 L66,0 C50,-60 -50,-60 -66,0Z',col);RR(-60,-150,120,16,2,col);RR(-40,-272,80,13,2,col);RR(-3,-560,6,90,2,col)})}
  else if(MU=='tejados')for(let i=0;i<7;i++){const x=-40+i*190,h=(90+110*az(i,sd+2))*k;R(x,y-h,170,h+10);F(`M${x-18},${y-h+2} L${x+85},${y-h-92*k} L${x+188},${y-h+2}Z`,col);R(x+116,y-h-104*k,28,80*k)}
  else if(MU=='bosque')for(let i=0;i<17;i++){const x=-60+i*74+30*az(i,sd),h=(190+230*az(i,sd+1))*k,w=h*.24;for(let j=0;j<3;j++)F(`M${x-w*(1-j*.22)},${y-h*j*.27} L${x},${y-h*(.52+j*.24)} L${x+w*(1-j*.22)},${y-h*j*.27}Z`,col);R(x-5,y-10,10,16)}
  else if(MU=='selva'||MU=='costa')for(let i=0;i<(MU=='costa'?4:8);i++){const x=(MU=='costa'?640:-20)+i*150+50*az(i,sd),h=(210+190*az(i,sd+1))*k,q=(az(i,sd+2)-.5)*90*k;T(`M${x},${y+8} Q${x+q*.2},${y-h*.6} ${x+q},${y-h}`,col,14*k);for(let j=0;j<7;j++){const a=-2.9+j*.45+.05*osc(t,.3,i*.2+j*.1),L=125*k;F(`M${x+q},${y-h} Q${x+q+Math.cos(a)*L*.6},${y-h+Math.sin(a)*L*.7-20*k} ${x+q+Math.cos(a)*L},${y-h+Math.sin(a)*L*.5+34*k} Q${x+q+Math.cos(a)*L*.5},${y-h+Math.sin(a)*L*.45+6*k} ${x+q},${y-h}Z`,col)}}
  else if(MU=='desierto')for(const [x,h]of[[150,170],[850,260],[1010,150]])G(x,y+8,0,h*k/200,()=>{RR(-20,-200,40,204,20,col);T('M0,-70 L-62,-70 L-62,-130 M0,-100 L58,-100 L58,-160',col,28)});
  else if(MU=='marte')for(const [x,w,h]of[[60,260,120],[700,190,70],[930,360,210]])F(`M${x-w/2},${y+6} L${x-w*.36},${y-h*.6*k} L${x-w*.1},${y-h*k} L${x+w*.16},${y-h*.82*k} L${x+w*.34},${y-h*.4*k} L${x+w/2},${y+6}Z`,col);
  else if(MU=='espacio'){G(850,y+10,0,k,()=>{F('M-52,0 L-52,-250 C-52,-330 -20,-390 0,-420 C20,-390 52,-330 52,-250 L52,0Z',col);F('M-52,-90 L-104,10 L-52,10Z',col);F('M52,-90 L104,10 L52,10Z',col);T('M120,10 L120,-330 M120,-250 L60,-250 M120,-120 L60,-120',col,12)});for(const [x,r]of[[110,60],[620,34]])O(x,y+8,r*1.6*k,r*.5*k,col)}
  else if(MU=='cueva')for(let i=0;i<9;i++){const x=i*140-20,h=(60+130*az(i,sd+4))*k;F(`M${x-44},${y+6} L${x+8},${y-h} L${x+52},${y+6}Z`,col)}
  else for(let i=0;i<46;i++){const x=i*25-20+12*az(i,sd),h=(34+70*az(i,sd+1))*k,q=16*osc(t,.35,i*.07);T(`M${x},${y+8} Q${x+q*.4},${y-h*.6} ${x+q},${y-h}`,col,6);if(i%6==2){G(x+q,y-h,0,k*(.7+.5*az(i,sd+2)),()=>{for(let j=0;j<6;j++)O(Math.cos(j*1.047)*17,Math.sin(j*1.047)*17,12,12,col);O(0,0,10,10,col)})}}}
const techo=(col)=>{if(MU=='cueva')for(let i=0;i<12;i++){const x=i*110-40,h=90+260*az(i,41);F(`M${x-70},-300 L${x+80},-300 L${x+14},${h}Z`,col)}};
// suelo: loma, u olas si el personaje vive en el agua
const suelo=(y,amp,col,t,s=0,bor)=>{c.beginPath();c.moveTo(-W,3200);const f=x=>AGUA?y+14*Math.sin(x*.016+t*3.1+s)+9*Math.sin(x*.031-t*2.3+s*2):y+amp*(1-Math.cos((x-420)*.0036))+6*Math.sin(x*.03+s);for(let x=-W;x<=2*W;x+=14)c.lineTo(x,f(x));c.lineTo(2*W,3200);c.closePath();c.fillStyle=col;c.fill();if(bor){c.beginPath();for(let x=-W;x<=2*W;x+=14)x>-W?c.lineTo(x,f(x)):c.moveTo(x,f(x));T2(bor,7)}};
// gotas o polvo que levanta la luz
const brasitas=(t,n,sd,col='#fff0ea',v=260)=>{for(let i=0;i<n;i++){const u=(t*(.35+.4*az(i,sd))+az(i,sd+1))%1,x=az(i,sd+2)*W+40*Math.sin(u*6+i),y=H*1.02-u*(H*.9)*(.6+.4*az(i,sd+3));O(x,y,3+5*az(i,sd+4),3+5*az(i,sd+4),col)}};
const temblor=(t,a)=>[a*Math.sin(t*88),a*Math.cos(t*103)];
const INC=HE?(HE.inc??-.30):0;
// 0. casi a oscuras: de rodillas, solo brilla la rendija del visor
function f0(t){const k=ss(33.32,33.62,t),m=medir(1),s=alto(640,820)*(HE.zm||1),p=.75+.25*Math.sin(t*19);CAM(540,960,lp(1,1.08,li(33.3,33.9,t)),0,()=>{fondo([[0,'#06020c'],[.55,'#2a0a26'],[.72,'#5a1636'],[1,'#12040f']]);humo(t,'190,50,90',9,{s:31,v:40,a:.4*k,y0:500,y1:1500});techo('#0a0310');silueta(1290,1,'#1c0719',t,3);
    arrod(t,540,1300,s,{mx:.3,my:.6,boca:.1,ab:.05,cejas:-.6},{rot:.07,rod:1,tinte:tq(0,1300-(m.y1-m.y0)*s,0,1320,[[0,'rgba(24,4,24,.74)'],[1,'rgba(10,2,14,.95)']]),vis:{rojo:k*p,br:-2}});suelo(1288,60,'#0b0310',t,1,'rgba(255,70,90,.35)')});manto('#000',1-ss(33.3,33.55,t));vineta(.7)}
// A. de perfil: se quita el visor y se le encienden los ojos
function fA(t){const d=li(34.14,34.46,t),b=ss(34.44,34.62,t),h=ss(34.50,34.88,t),[sx,sy]=temblor(t,5*h),n=.10*ss(33.95,34.14,t)-.24*ss(34.14,34.36,t)+.06*ss(34.4,34.6,t);CAM(540+sx,940+sy,lp(1.0,1.13,ss(33.87,34.9,t)),0,()=>{fondo([[0,'#1a1036'],[.45,'#6b2450'],[.75,'#d8506c'],[1,'#8a2448']]);humo(t,'255,130,150',12,{s:2,v:120,a:.6});humo(t,'70,30,110',7,{s:7,v:-60,a:.55,m:'source-over'});luz(930,820,760,'255,150,165',.55);brasitas(t,18,5);
    if(h>0){luz(430,860,lp(240,2100,h),'255,120,130',h);luz(430,860,lp(180,1700,h),'255,255,255',h);if(h>.4){c.globalAlpha=ss(.4,1,h)*.92;c.fillStyle='#fff';c.fillRect(-W,-H,W*3,H*3);c.globalAlpha=1}}
    heroe(t,420+(HE.dx||0),880,172*(HE.z||1),{mx:.8,my:lp(.15,-.1,d),boca:lp(.3,1.2,ss(34.5,34.7,t)),cejas:-.9,ab:d<.25?lp(.8,.05,d*4):lp(.05,1,b)},{rot:n,sac:d,tinte:()=>{tq(150,0,900,0,[[0,'rgba(24,10,60,.52)'],[.6,'rgba(120,20,70,.16)'],[1,'rgba(255,150,170,.40)']])();if(h>0)tq(100,0,900,0,[[0,`rgba(214,8,44,${.93*h})`],[.6,`rgba(240,40,70,${.8*h})`],[1,`rgba(255,190,195,${.75*h})`]])()},vis:d<1?{rojo:.55+.45*ss(33.9,34.14,t),br:lp(-1.4,1.4,ss(33.9,34.2,t))}:null,bra:b})});
  manto('#000',.6*(1-ss(33.9,34.0,t)));vineta(.35*(1-h))}
// luz que sale de los ojos y lo llena todo
const chorro=(p,an,ab,t,k=1)=>{if(k<=0)return;G(p.x,p.y,an,1,()=>{const L=1900;for(const [q,col]of[[1.9,'rgba(255,90,110,.28)'],[1.45,'rgba(255,150,155,.42)'],[1.05,'rgba(255,214,208,.8)'],[.74,'#fff6f2']]){c.beginPath();c.moveTo(-10,0);for(let i=0;i<=16;i++){const x=L*i/16;c.lineTo(x,-(16+Math.tan(ab*k)*x)*q*(1+.05*Math.sin(x*.012-t*40)))}for(let i=16;i>=0;i--){const x=L*i/16;c.lineTo(x,(16+Math.tan(ab*k)*x)*q*(1+.05*Math.sin(x*.014-t*46+2)))}c.closePath();c.fillStyle=col;c.fill()}});luz(p.x,p.y,150,'255,255,255',.9*k);luz(p.x+150,p.y,330,'255,190,185',.35*k)};
const roja=(a,b=.35)=>tq(0,0,760,0,[[0,`rgba(168,0,34,${a})`],[.62,`rgba(226,14,48,${a*.86})`],[1,`rgba(255,120,130,${b})`]]);
// B. silueta roja contra la luz; AMOR
function fB(t){const u=t-34.9,c2=t>=35.73,w=c2?t-35.73:0,q=Math.exp(-(c2?w:u)*5),[sx,sy]=temblor(t,22*q+5);
  CAM((c2?500:540)+sx,(c2?930:960)+sy,c2?1.34+.05*w:1.02+.06*u,c2?-.045:0,()=>{fondo([[0,'#ff8a94'],[.4,'#ffd2cc'],[.62,'#ff9aa2'],[.8,'#e2294e'],[1,'#a80a34']]);humo(t,'255,60,90',12,{s:3,v:700,a:.62,y0:-100,y1:760,m:'source-over'});humo(t,'214,10,48',11,{s:9,v:500,y0:1250,y1:2000,a:.8,m:'source-over'});
    const e=heroe(t,300+(HE.dx||0),840,132*(HE.z||1),{mx:1,my:-.1,boca:1.0,cejas:-1,ab:1},{rot:-.06,tinte:roja(lp(.80,.94,q)),bra:1}),an=c2?.03:-.03,kk=sal(u/.12)*(.95+.05*Math.sin(t*61));if(e[3])chorro(punto(e,-1),an,.05,t+1,kk*.9);chorro(punto(e,e[3]?1:0),an,.23,t,kk);
    humo(t,'255,120,140',5,{s:14,v:1300,y0:500,y1:1300,a:.22});for(let i=0;i<18;i++){const x=((az(i,1)*2200+t*3800*(.6+az(i,2)))%2200)-500;O(x,az(i,3)*H,130+180*az(i,4),1.5+2.2*az(i,5),'rgba(255,255,255,.5)')}});
  manto('#fff',1-ss(34.9,35.02,t));if(c2)manto('#fff',.55*Math.exp(-w*13));amorLetra(t,668,1190,.63)}
// C. a lo lejos: de rodillas, tira al cielo
function fC(t){const u=li(37.07,39.07,t),an=kf(t,[[37.07,-.12],[37.35,-.30],[38.35,-1.02,'s'],[39.07,-1.08]]),[sx,sy]=temblor(t,5),inc=INC*ss(37.1,38.2,t),s=alto(430,620)*(HE.zl||1);
  CAM(lp(500,560,u)+sx,lp(1060,905,ss(37.1,38.6,t))+sy,lp(1.16,1.0,u),0,()=>{fondo([[0,'#ff7a88'],[.3,'#ffb9b8'],[.6,'#fff0ea'],[.68,'#ff9aa4'],[.8,'#c81240'],[1,'#7a0428']]);humo(t,'255,90,115',13,{s:5,v:160,y0:-200,y1:900,a:.62,m:'source-over'});luz(420,1150,900,'255,255,255',.7);techo('#8e0a2e');silueta(1250,.8,'rgba(226,40,72,.55)',t,8);suelo(1238,40,'#d01f48',t,2);silueta(1300,.62,'#b00d38',t,21);
    const e=arrod(t,400,1305,s,{mx:.9,my:-.8*ss(37.1,37.8,t),boca:1.2,cejas:-1},{rot:inc,tinte:tq(400-(300*s),0,400+(420*s),0,[[0,'rgba(130,0,30,.86)'],[1,'rgba(236,30,62,.52)']]),bra:1}),p=punto(e,e[3]?.7:0);suelo(1296,46,'#8e0a2e',t,1,'rgba(255,190,190,.75)');
    rayo(p,an,1750,12,96,t,.94+.06*Math.sin(t*57));const X=p.x+Math.cos(an)*1250,Y=p.y+Math.sin(an)*1250;luz(X,Y,620,'255,255,255',.75*ss(37.6,38.4,t));brasitas(t,20,51,'rgba(255,255,255,.9)')});
  manto('#fff',.85*(1-ss(37.07,37.22,t)))}
// D. a oscuras: el visor tirado en el suelo refleja el rayo
function fD(t){const f=39.87,w=t>=f?t-f:0,par=.5+.3*Math.sin(t*23)+.2*Math.sin(t*57),z=t<f?0:1,[sx,sy]=temblor(t,3+20*z*Math.exp(-w*7)),s=alto(400,600)*(HE.zl||1);
  CAM(540+sx,(z?960:930)+sy,z?1.17+.05*w:lp(1.0,1.08,li(39.07,f,t)),z?.03:-.02,()=>{fondo([[0,'#16030c'],[.4,mz('#5a0a20','#b01236',par)],[.52,'#7a0c28'],[.54,'#24040f'],[1,'#080106']]);humo(t,'255,60,80',9,{s:12,v:90,a:.35+.3*par,y0:0,y1:1000});techo('#12020a');silueta(990,.8,'#2a0410',t,8);
    const e=arrod(t,540,1000,s,{mx:.8,my:-.9,boca:1,cejas:-1},{rot:INC*.8,tinte:tq(0,500,0,1000,[[0,`rgba(${90+90*par|0},4,28,.66)`],[1,'rgba(20,0,10,.92)']]),bra:1}),p=punto(e,e[3]?.7:0);rayo(p,-1.18,1600,12,110,t,.75+.3*par);
    suelo(988,30,'#17030c',t,1,`rgba(255,80,96,${.35+.4*par})`);G(540,1240,0,[1,.28],()=>luz(0,0,620,'255,40,60',.35+.35*par));
    G(556,1170,.10,.94,()=>{c.globalAlpha=.55;O(0,96,330,26,'#000');c.globalAlpha=1;visor([c.getTransform(),0,0,150,110],{rojo:.35+.6*par,br:kf(t,[[39.07,-1.2],[39.8,1.2,'l'],[39.88,-1.3,'l'],[40.9,1.3,'l']])})});
    chispas(556,1150,t,z?22:7,560,9,'#ffb0a0')});manto('#fff',z?Math.exp(-w*9):0);vineta(.6)}
// E. el rayo cae sobre un corazon de piedra y lo enciende
function fE(t){const u=li(41.07,42.67,t),k=ss(41.25,42.3,t),HX=730,HY=1040,[sx,sy]=temblor(t,6),s=alto(360,430)*(HE.zl||1);CAM(lp(500,560,u)+sx,lp(900,950,u)+sy,lp(1.08,1.0,u)+.05*Math.exp(-(t-41.13)*8)*(t>41.13?1:0),0,()=>{fondo([[0,'#ffb3b0'],[.22,'#f0506c'],[.5,'#b80f3c'],[1,mz('#3a0a4a','#c8143e',k)]]);humo(t,'255,170,170',9,{s:15,v:260,y0:-200,y1:700,a:.6});humo(t,mz2(k),10,{s:18,v:70,y0:900,y1:1900,a:.6});
    luz(HX,HY,lp(420,980,k),k<.5?'150,170,255':'255,110,120',.75);if(k>.4)haces(HX,HY,14,1500,.5*(k-.4),t,5,'255,220,215');
    const e=arrod(t,235,HE.mano?628:600,s,{mx:.9,my:.7,boca:.8,cejas:-1},{rot:.16,tinte:tq(60,0,480,0,[[0,'rgba(120,0,30,.82)'],[1,'rgba(255,60,86,.45)']]),bra:1});F('M-1100,1500 L-1100,590 L150,590 C290,586 370,598 410,634 C350,700 250,740 180,860 C120,980 40,1060 -40,1290 L-300,1500Z','#6a0426');T('M-1100,592 L150,592 C290,588 370,600 410,636','rgba(255,190,190,.8)',7);
    const lat=1+.05*k*Math.max(0,osc(t,2.2));corazon(HX+4*Math.sin(t*80)*(1-k),HY,3.5*lat,{gris:1-k,rot:.06});
    if(k<1){c.globalAlpha=1-k;for(const d of['M-60,-120 l40,60 l-30,50 l50,70','M90,-60 l-30,50 l34,40','M-150,20 l50,20 l10,50'])G(HX,HY,.06,1,()=>T(d,'rgba(255,190,170,.95)',7));c.globalAlpha=1}
    const p=punto(e,e[3]?1:0),X=HX-80,Y=HY-86,L=Math.hypot(X-p.x,Y-p.y),A=Math.atan2(Y-p.y,X-p.x);rayo(p,A,L,13,66,t,.94+.06*Math.sin(t*57));luz(X,Y,360,'255,225,215',.95);luz(X,Y,150,'255,255,255',1);chispas(X,Y,t,30,460,6,'#fff')});
  manto('#fff',.8*(1-ss(41.07,41.19,t)));vineta(.35)}
const mz2=k=>k<.5?'120,90,220':'255,80,110';
// F. de frente: la luz sube en V y dibuja un corazon en el cielo
function fF(t){const u=li(42.67,44.47,t),q=1-ss(44.33,44.47,t),[sx,sy]=temblor(t,7*q),s=alto(620,820)*(HE.zm||1),lat=1+.06*Math.max(0,osc(t,2.2)),hz=ss(42.8,43.5,t);CAM(540+sx,960+sy,lp(1.0,1.09,u),0,()=>{fondo([[0,'#f23a5c'],[.4,'#d8123c'],[.7,'#a60630'],[1,'#5a021c']]);humo(t,'255,110,130',12,{s:21,v:120,a:.55,y0:-100,y1:1300});techo('#7a0628');silueta(1270,.8,'#8e0a30',t,8);
    const e=arrod(t,540,1310,s,{mx:0,my:-.9,boca:1.1,cejas:-1},{ojoX:1,tinte:tq(0,700,0,1330,[[0,'rgba(236,30,60,.30)'],[1,'rgba(110,0,28,.78)']]),bra:1}),pi=punto(e,e[3]?-1:0),pd=punto(e,e[3]?1:0),ab=lp(.16,.40,ss(42.67,43.6,t));
    for(const [p,l]of[[pi,-1],[pd,1]])rayo(p,-Math.PI/2+l*ab,1700,14,150,t,q*(.94+.06*Math.sin(t*61+l)),l*4);if(hz>0){luz(540,480,600,'255,240,235',.8*hz*q);G(540,480,0,3.0*lat*lp(.6,1,sal(hz)),()=>{c.globalAlpha=hz*q;T(COR,'#fff',16);F(COR,'#ff2a48');T(COR,'rgba(255,220,214,.9)',5)})}
    suelo(1300,40,'#6a0424',t,1,'rgba(255,170,176,.8)');brasitas(t,22,61,'rgba(255,235,230,.9)')});
  manto('#fff',.8*(1-ss(42.67,42.8,t)));vineta(.45)}
// G. se apaga el rayo y el visor le cae otra vez en los ojos
function fG(t){const s=1-rebote(li(44.52,44.86,t)),k=ss(44.47,44.62,t);CAM(540,900,lp(1.0,1.1,ss(44.47,45.6,t)),0,()=>{fondo([[0,'#1a0516'],[.5,'#6a0c2c'],[1,'#c0204a']]);luz(540,840,900,'255,90,110',.5);humo(t,'255,130,145',12,{s:23,v:50,a:.5});
    const e=heroe(t,540,880,158*(HE.z||1),{mx:0,my:0,boca:lp(.6,1.6,ss(44.75,45.0,t)),cejas:-1+ss(44.7,45,t),ab:t<44.86?.6:1},{tinte:tq(0,400,0,1500,[[0,'rgba(150,6,44,.26)'],[1,'rgba(60,0,24,.62)']]),vis:{oy:-13*s,gira:.25*s,rojo:.35+.65*ss(44.84,45.0,t),br:lp(-1.4,1.4,li(44.92,45.3,t))},bra:.8*(1-k)});
    for(let i=0;i<5;i++){const v=(t*.7+i/5)%1;G(540+(i-2)*90+30*Math.sin(v*6+i),740-520*v,0,2.2+1.6*v,()=>c.drawImage(soplo('255,210,215'),-128,-128,256,256),{a:.30*Math.sin(Math.PI*v)*(1-ss(45.1,45.4,t))})}
    const d=t-44.98;if(d>0&&d<.4){const p=punto(e,e[3]?1:0),z=Math.sin(Math.PI*d/.4);luz(p.x+50,p.y-34,200*z+1,'255,255,255',.8*z);G(p.x+54,p.y-38,d*2,1,()=>destello(0,0,3.6*z+.01,1,'#fff'))}});
  vineta(.6);manto('#fff',.8*(1-ss(44.47,44.6,t)));manto('#000',ss(45.12,45.5,t))}
finalP=t=>{c.fillStyle='#000';c.fillRect(0,0,W,H);if(t<33.866)f0(t);else if(t<34.9)fA(t);else if(t<37.07)fB(t);else if(t<39.07)fC(t);else if(t<41.07)fD(t);else if(t<42.67)fE(t);else if(t<44.47)fF(t);else fG(t);verso(t,37.23,41.0,['ES TAN CORTO','EL CARIÑO'],1480);verso(t,41.13,44.5,['PERO MI AMOR'],1480,112)};
// lo que usa final2.js (finales en el mundo de cada historia)
globalThis.FK={HE,RY,pinta,medir,dibuja,heroe,arrod,alto,punto,rayo,chorro,visor,brasas,nube:humo,soplo,chispas,manto,vineta,verso,amorLetra,brasitas,temblor,tq};
})();
