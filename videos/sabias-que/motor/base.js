// Motor de dibujo plano 2D (canvas) para la serie "¿Sabías que…?"
const W=1080,H=1920,TAU=Math.PI*2;
let c;                                   // contexto donde se dibuja
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lp=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{const k=clamp((x-a)/(b-a));return k*k*(3-2*k)},li=(a,b,x)=>clamp((x-a)/(b-a));
const sal=k=>1-Math.pow(1-clamp(k),3),ent=k=>Math.pow(clamp(k),3);
const pop=(t0,t,d=.32)=>{const k=clamp((t-t0)/d);if(k<=0)return 0;return 1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)};
const rebote=k=>{k=clamp(k);const n=7.5625,d=2.75;if(k<1/d)return n*k*k;if(k<2/d)return n*(k-=1.5/d)*k+.75;if(k<2.5/d)return n*(k-=2.25/d)*k+.9375;return n*(k-=2.625/d)*k+.984375};
const osc=(t,f,p=0)=>Math.sin(TAU*(f*t+p));
const az=(i,s=0)=>{const x=Math.sin(i*127.1+s*311.7)*43758.5453;return x-Math.floor(x)};
const kf=(t,p)=>{if(t<=p[0][0])return p[0][1];for(let i=1;i<p.length;i++)if(t<=p[i][0]){let k=(t-p[i-1][0])/(p[i][0]-p[i-1][0]);const e=p[i][2]||'s';k=e=='l'?k:e=='o'?sal(k):e=='i'?ent(k):e=='b'?rebote(k):k*k*(3-2*k);return lp(p[i-1][1],p[i][1],k)}return p[p.length-1][1]};
const _P=new Map(),P=d=>{let p=_P.get(d);if(!p)_P.set(d,p=new Path2D(d));return p};
const G=(x,y,r,s,f,o={})=>{c.save();c.translate(x,y);if(r)c.rotate(r);if(s!==1)Array.isArray(s)?c.scale(s[0],s[1]):c.scale(s,s);if(o.a!==undefined)c.globalAlpha*=clamp(o.a);if(o.m)c.globalCompositeOperation=o.m;f();c.restore()};
const F=(p,col)=>{c.fillStyle=col;c.fill(typeof p=='string'?P(p):p)};
const T=(p,col,w,cap='round')=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap=cap;c.lineJoin='round';c.stroke(typeof p=='string'?P(p):p)};
const O=(x,y,rx,ry=rx,col,rot=0)=>{c.beginPath();c.ellipse(x,y,Math.max(.01,rx),Math.max(.01,ry),rot,0,TAU);c.fillStyle=col;c.fill()};
const RR=(x,y,w,h,r,col,st,sw)=>{c.beginPath();c.roundRect(x,y,w,h,r);if(col){c.fillStyle=col;c.fill()}if(st){c.strokeStyle=st;c.lineWidth=sw;c.stroke()}};
const grad=(x0,y0,x1,y1,s)=>{const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach(([k,q])=>g.addColorStop(k,q));return g};
const rad=(x,y,r,s,r0=0)=>{const g=c.createRadialGradient(x,y,r0,x,y,r);s.forEach(([k,q])=>g.addColorStop(k,q));return g};
const luz=(x,y,r,col,a=1,m='screen')=>{c.save();c.globalCompositeOperation=m;c.globalAlpha*=clamp(a);const h=q=>`rgba(${col},${q})`;c.fillStyle=rad(x,y,r,[[0,h(1)],[.12,h(.72)],[.3,h(.36)],[.55,h(.12)],[.8,h(.025)],[1,h(0)]]);c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
const todo=col=>{c.fillStyle=col;c.fillRect(-W,-H,W*3,H*3)};
// camara: (x,y) del mundo queda en el centro de la pantalla
// VC: camara viva (solo en los videos de VIVA, ver comun.js): la primera CAM de cada cuadro recibe ademas un movimiento que nunca para
let VC=null;
const CAM=(x,y,z,r,f)=>{const v=VC&&!VC.puesta?VC:null;if(v){v.puesta=1;x+=v.x;y+=v.y;z*=v.z;r=(r||0)+v.r}c.save();c.translate(W/2,H/2);c.rotate(r||0);c.scale(z,z);c.translate(-x,-y);f();c.restore();if(v)v.puesta=0};
// lo que esta lejos se mueve menos que la camara (k 0 pegado al mundo .. 1 pegado a la pantalla); con k negativo, algo que pasa por delante
const lejos=(k,f)=>{if(!VC)return f();c.save();c.translate(VC.x*k,VC.y*k);f();c.restore()};
// capa aparte para poder iluminar solo lo dibujado
const _L=[];let _n=0;
const capa=(f,luces)=>{const cv=_L[_n]||(_L[_n]=new OffscreenCanvas(W,H));_n++;const a=c,m=c.getTransform();c=cv.getContext('2d');c.resetTransform();c.globalAlpha=1;c.globalCompositeOperation='source-over';c.clearRect(0,0,W,H);c.setTransform(m);f();if(luces){c.globalCompositeOperation='source-atop';luces()}c.resetTransform();c.globalAlpha=1;c=a;c.save();c.resetTransform();c.drawImage(cv,0,0);c.restore();_n--};
// ---------- textos ----------
const MON=(px,w=800)=>`${w} ${px}px Montserrat`;
function subtitulo(fr,t){   // fr: {a,b,txt} con *rojo* entre asteriscos
  const k=pop(fr.a,t,.16),px=56;c.save();c.font=MON(px);c.textBaseline='alphabetic';
  const pal=[];let r=false;fr.txt.split(' ').forEach(w=>{if(w[0]=='*'){r=true;w=w.slice(1)}let f=false;const m=w.match(/^(.*)\*([.,…?!:]*)$/);if(m){w=m[1]+m[2];f=true}pal.push([w,r]);if(f)r=false});
  const e=c.measureText(' ').width,an=pal.map(p=>c.measureText(p[0]).width),w=an.reduce((a,b)=>a+b,0)+e*(pal.length-1),pad=25;
  c.translate(W/2,1420);c.scale(lp(.86,1,k),lp(.86,1,k));c.shadowColor='rgba(10,6,30,.28)';c.shadowBlur=14;c.shadowOffsetY=5;RR(-w/2-pad,-45,w+2*pad,90,17,'#fffaf0');c.shadowColor='transparent';
  let x=-w/2;pal.forEach((p,i)=>{c.fillStyle=p[1]?'#d01c37':'#17122b';c.fillText(p[0],x,20);x+=an[i]+e});c.restore()}
function pastilla(txt,y,k,col='#0a0e24',ct='#fffaf0'){if(k<=0)return;c.save();c.font=MON(43);const w=c.measureText(txt).width;c.translate(W/2,y);c.scale(k,k);RR(-w/2-56,-50,w+112,100,50,col);c.fillStyle=ct;c.textAlign='center';c.fillText(txt,0,16);c.restore()}
function numero(n,lab,col,y=440,k=1,ks=1){if(k<=0)return;c.save();c.translate(W/2,y);c.scale(k,k);c.textAlign='center';c.shadowColor='rgba(10,6,30,.35)';c.shadowBlur=18;c.shadowOffsetY=6;c.save();c.scale(ks,ks);c.font=MON(176,900);c.fillStyle='#fff';c.fillText(n,0,62);c.restore();c.font=MON(50,900);c.fillStyle=col;if(lab)c.fillText(lab,0,140);c.restore()}
function letrero(txt,x,y,rot,k,flecha=1,col='#1fa35b'){if(k<=0)return;G(x,y,rot,k,()=>{c.font=MON(46,900);const w=c.measureText(txt).width+(flecha?58:0);c.shadowColor='rgba(10,6,30,.3)';c.shadowBlur=12;c.shadowOffsetY=5;RR(-w/2-28,-42,w+56,84,16,col,'#fff',6);c.shadowColor='transparent';c.fillStyle='#fff';c.textAlign='left';c.fillText(txt,-w/2+(flecha?58:0),17);if(flecha){c.translate(-w/2+18,0);T('M0,22 L0,-18 M-17,-3 L0,-21 L17,-3','#fff',9)}})}
// ---------- fondo ----------
function estrellas(n,s,t,y1=H,a=1,par=0){for(let i=0;i<n;i++){const x=((az(i,s)*1.3*W+par*(.3+az(i,s+5)))%(1.3*W)+1.3*W)%(1.3*W)-.15*W,y=az(i,s+1)*y1,r=1.3+3.1*Math.pow(az(i,s+2),5);c.globalAlpha=a*(.35+.65*az(i,s+3))*(.72+.28*osc(t,.35+.7*az(i,s+4),az(i,s+6)));O(x,y,r,r,az(i,s+7)>.8?'#ffe2ad':'#fff')}c.globalAlpha=1}
function loma(y,amp,s,col,par=0,abajo=H*1.6){c.beginPath();c.moveTo(-W,abajo);for(let x=-W;x<=2*W;x+=30){const q=x+par;c.lineTo(x,y+amp*(Math.sin(q*.0041+s)+.5*Math.sin(q*.0093+s*2.3)+.25*Math.sin(q*.021+s*4.1)))}c.lineTo(2*W,abajo);c.closePath();c.fillStyle=col;c.fill()}
function mata(x,y,s,t,cols=['#2f9f69','#237d56'],sd=0){for(let i=0;i<4;i++){const h=(230-38*i)*s,dx=(i-1.5)*34*s,w=osc(t,.28,sd+i*.2)*16*s,l=(i%2?1:-1)*26*s;c.beginPath();c.moveTo(x+dx,y);c.bezierCurveTo(x+dx-l*.4,y-h*.35,x+dx+l+w*.4,y-h*.65,x+dx+l*.2+w,y-h);T2(cols[i%2],24*s)}}
const T2=(col,w)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.stroke()};
function rayas(y0,y1,n,s,col){for(let i=0;i<n;i++){const y=lp(y0,y1,Math.pow(az(i,s),.8)),k=.6+1.1*(y-y0)/(y1-y0);O(az(i,s+1)*1.4*W-.2*W,y,12*k,3.6*k,col)}}
// haces planos de luz, como los del agua de la referencia
function haces(x,y,n,r,a,t,s=0,col='255,238,190',ini=0,fin=TAU){c.save();c.globalCompositeOperation='screen';for(let i=0;i<n;i++){const b=lp(ini,fin,(i+.5)/n)+.05*osc(t,.11,az(i,s)),w=(fin-ini)/n*(.22+.16*az(i,s+1)),l=r*(.7+.3*az(i,s+2));const g=c.createRadialGradient(x,y,20,x,y,l);g.addColorStop(0,`rgba(${col},${a*(.7+.3*osc(t,.2,az(i,s+3)))})`);g.addColorStop(1,`rgba(${col},0)`);c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(b-w)*l,y+Math.sin(b-w)*l);c.lineTo(x+Math.cos(b+w)*l,y+Math.sin(b+w)*l);c.closePath();c.fillStyle=g;c.fill()}c.restore()}
// ---------- corazon ----------
const COR='M0,42 C-70,-8 -58,-62 -24,-62 C-8,-62 0,-48 0,-40 C0,-48 8,-62 24,-62 C58,-62 70,-8 0,42Z';
function corazon(x,y,s,{rot=0,roto=0,gris=0,a=1}={}){if(s<=0||a<=0)return;const co=gris?`rgb(${lp(232,112,gris)|0},${lp(38,116,gris)|0},${lp(62,132,gris)|0})`:'#e8263e';
  const m=(sg)=>G(sg*roto*16,roto*Math.abs(roto)*8,sg*roto*.22,1,()=>{c.save();c.beginPath();if(roto>0){const z=[[0,-80],[10,-34],[-11,-14],[9,8],[-5,26],[0,60]];c.moveTo(sg*120,-90);z.forEach(q=>c.lineTo(q[0],q[1]));c.lineTo(sg*120,70);c.closePath();c.clip()}T(COR,'#fff',15);F(COR,co);G(-25,-38,-.7,1,()=>O(0,0,13,7,'rgba(255,255,255,.38)'));c.restore()});
  G(x,y,rot,s,()=>{if(roto>0){m(-1);m(1)}else m(0)},{a})}
// ---------- foco ----------
// tinte de la luz '255,214,120'; on 0..1; dentro(): dibuja algo en el vidrio
function foco(x,y,s,on,t,{cable=-1200,bal=0,tinte='255,214,120',dentro,haz=1,r=900}={}){
  c.save();c.translate(x,y+cable);c.rotate(bal);c.translate(0,-cable);
  if(on>0&&haz)haces(0,0,14,r,.20*on*haz,t,3,tinte);
  if(on>0)luz(0,0,r*.95,tinte,.62*on);
  c.scale(s,s);T(`M0,${cable/s} L0,-150`,'#120d2e',9,'butt');T(`M-2,${cable/s} L-2,-150`,'#3b3170',2.5,'butt');
  RR(-15,-172,30,30,8,'#1a1440');RR(-36,-150,72,66,12,'#2a2258');RR(-36,-150,24,66,12,'rgba(255,255,255,.10)');RR(-32,-90,64,16,5,'#b9a05e');RR(-32,-76,64,10,4,'#8c7440');
  const B='M-31,-68 C-34,-40 -86,-26 -86,28 C-86,76 -47,108 0,108 C47,108 86,76 86,28 C86,-26 34,-40 31,-68Z';
  F(B,on>0?`rgba(${tinte},${.25+.75*on})`:'rgba(120,120,170,.30)');
  if(on>0){c.save();c.clip(P(B));c.fillStyle=rad(0,24,104,[[0,`rgba(255,255,255,${.96*on})`],[.45,`rgba(255,248,214,${.85*on})`],[1,`rgba(${tinte},0)`]]);c.fillRect(-90,-70,180,180);c.restore()}
  if(dentro){c.save();c.clip(P(B));dentro();c.restore()}
  else{T('M-15,-66 L-20,6 L-10,-12 L0,10 L10,-12 L20,6 L15,-66',on>.05?`rgba(255,${190+40*on|0},${90+110*on|0},1)`:'#6b5f8f',5)}
  T(B,on>0?`rgba(255,250,226,${.5+.4*on})`:'rgba(190,190,235,.55)',5);G(-46,2,.35,1,()=>O(0,0,9,26,'rgba(255,255,255,.75)'));c.restore()}
// ---------- polilla (mira a la derecha, el lomo hacia arriba) ----------
const ALA1='M0,4 C-26,-34 -12,-122 34,-178 C52,-200 44,-214 14,-212 C-62,-206 -138,-146 -142,-92 C-140,-52 -62,-12 0,4Z',ALA2='M0,4 C-44,-30 -122,-66 -164,-42 C-188,-24 -160,30 -116,40 C-72,46 -26,26 0,4Z';
function ala(k,lejos){const a=lejos?'#a8662f':'#dd9446',b=lejos?'#c98a4b':'#f6c985',o=lejos?'#7d4a24':'#a55f2a';
  G(-14,-24,lp(.42,-.12,(k+1)/2),[1,lp(-.42,.92,(k+1)/2)],()=>{F(ALA2,o);G(0,0,0,.8,()=>F(ALA2,a))});
  G(6,-28,lp(.35,-.05,(k+1)/2),[1,lp(-.62,1,(k+1)/2)],()=>{F(ALA1,o);G(-3,-4,0,.9,()=>F(ALA1,a));c.save();c.clip(P(ALA1));T('M-150,-70 C-90,-110 -30,-150 60,-160',b,17,'butt');T('M-130,-40 C-80,-66 -30,-96 40,-104',o,6,'butt');c.restore();O(-42,-118,21,21,'#5b2c1c');O(-42,-118,13,13,'#ffe9b4');O(-40,-116,7,7,'#5b2c1c')})}
function ojos(x,y,r,{mx=0,my=0,tipo='',ab=1,triste=0,t=0,lid='#c98d4f',lid2='#d9a76a'}={}){for(const i of[0,1]){const px=x+(i?r*1.55:0),py=y+(i?r*.12:0);
  if(tipo=='x'){O(px,py,r,r,'#fff');T(`M${px-r*.42},${py-r*.42} L${px+r*.42},${py+r*.42} M${px+r*.42},${py-r*.42} L${px-r*.42},${py+r*.42}`,'#17122b',r*.24);continue}
  if(tipo=='amor'){O(px,py,r*1.06,r*1.06,'#fff');G(px,py+r*.12,0,r/66,()=>F(COR,'#e8263e'));continue}
  if(tipo=='mareo'){O(px,py,r,r,'#fff');G(px,py,t*7*(i?-1:1),1,()=>{c.beginPath();for(let q=0;q<=40;q++){const a=q/40*TAU*2.1,d=r*.84*q/40;q?c.lineTo(Math.cos(a)*d,Math.sin(a)*d):c.moveTo(0,0)}T2('#17122b',r*.17)});continue}
  c.save();c.beginPath();c.ellipse(px,py,r,r,0,0,TAU);c.clip();O(px,py,r,r,'#fff');const qx=px+mx*r*.42,qy=py+my*r*.42,pr=r*(tipo=='susto'?.34:.56);O(qx,qy,pr,pr,'#17122b');O(qx-pr*.34,qy-pr*.36,pr*.33,pr*.33,'#fff');
  if(triste>0){O(qx+pr*.3,qy+pr*.42,pr*.2,pr*.2,'rgba(255,255,255,.8)');c.translate(px,py);c.rotate((i?.42:-.42)*triste);c.fillStyle=lid;c.fillRect(-r*1.6,-r*2.2,r*3.2,r*(1.2+.55*triste))}
  if(ab<1){c.setTransform(c.getTransform());c.fillStyle=lid2;c.fillRect(px-r*2,py-r*2.02,r*4,r*2.04*(1-ab))}c.restore()}}
function polilla(x,y,rot,s,{fase=0,esp=1,mx=.3,my=0,tipo='',ab=1,triste=0,t=0,boca=.25,cae=0,lomo=0,sombra=0,amp=1}={}){
  const k=osc(fase,1)*amp-cae;
  G(x,y,rot,[s*esp,s],()=>{
    G(16,4,0,1,()=>ala(clamp(k*.96+.05*amp,-1,1),1));
    // abdomen
    G(-18,8,-.16-.05*k,1,()=>{c.save();c.beginPath();c.ellipse(-66,8,84,35,0,0,TAU);c.clip();O(-66,8,84,35,'#e6bd85');[-122,-94,-66,-38].forEach(q=>{c.beginPath();c.ellipse(q,8,11,44,0,0,TAU);c.fillStyle='#b9793f';c.fill()});O(-66,34,96,20,'rgba(110,58,24,.28)');O(-66,-16,70,9,'rgba(255,240,205,.45)');c.restore()});
    // patas
    for(let i=0;i<3;i++){const a=osc(t,1.1,i*.22)*4;T(`M${8+i*20},34 q${-8+a},22 ${4+a},38 q4,8 14,8`,'#7a4a2b',6)}
    // torax peludo
    c.beginPath();for(let i=0;i<=72;i++){const a=i/72*TAU,r=52+4.5*Math.abs(Math.sin(a*8));c.lineTo(22+Math.cos(a)*r,-2+Math.sin(a)*r*.92)}c.closePath();c.fillStyle='#f7e0b4';c.fill();c.save();c.clip();O(26,36,70,36,'rgba(170,100,45,.32)');c.restore();
    T('M-6,-20 q8,10 2,20 M14,-30 q9,10 3,22 M34,-24 q8,10 2,20','#e2bd83',5);
    // cabeza
    O(84,-6,40,37,'#e9c08a');O(86,14,34,16,'rgba(150,84,36,.22)');
    const an=osc(t,.9)*5;for(const j of[0,1]){const w=j?1:0,co=j?'#8a5230':'#6d3f24';G(88+w*12,-36,w*.22,1,()=>{const d=`M0,0 C6,-34 28,-62 ${66+an},-74`;T(d,co,7);for(let q=1;q<7;q++){const z=q/7,X=lp(0,66+an,z*z*.6+z*.4),Y=-74*(1-Math.pow(1-z,1.7));T(`M${X},${Y} l${-15*(1-.5*z)},${-14*(1-.4*z)} M${X},${Y} l${16*(1-.4*z)},${3}`,co,4.5)}})}
    ojos(80,-22,23,{mx,my,tipo,ab,triste,t});
    const b=boca;T(`M${98},${16} q10,${14*b} 21,${2*b}`,'#7a3d1f',5);
    if(sombra)O(110,8,9,6,'rgba(232,80,80,.35)');
    G(4,0,0,1,()=>ala(clamp(k,-1,1),0));
    if(lomo>0){c.save();c.globalCompositeOperation='screen';c.globalAlpha=lomo;T('M-118,-20 C-70,-50 -30,-50 -18,-50 C6,-66 50,-60 66,-42 C80,-52 100,-48 116,-34','rgba(200,226,255,1)',13);c.restore()}
  })}
// ---------- personas ----------
function busto(x,y,s,{ella=0,mx=0,my=0,cejas=0,boca=0,ab=1,sorpresa=0,sudor=0,rot=0,resp=0,manos,ro,ro2,parte='',tipo='',gris=0,pelo,piel:pl,som:sm}={}){
  const piel=pl||(ella?'#f6bf98':'#efb48c'),som=sm||(pl?mz(pl,'#5a1c10',.2):ella?'#e09c74':'#d99468'),R1=ro||(ella?'#c9425e':'#3f78c4'),R2=ro2||(ella?'#a42f4b':'#2d5c9f'),pe=pelo||(ella?'#3a1d33':'#2b1b2c');
  G(x,y,0,s,()=>{
    if(ella&&parte!='cabeza')F('M-112,-60 C-150,40 -140,190 -128,300 C-100,330 -70,300 -62,240 L62,240 C70,300 100,330 128,300 C140,190 150,40 112,-60Z',pe);
    if(parte=='pelo')return;
    if(!parte)G(0,resp*5,0,1,()=>{F('M-70,196 C-190,216 -272,318 -290,900 L290,900 C272,318 190,216 70,196Z',R1);F('M-70,196 C-150,210 -214,262 -250,390 C-200,300 -140,262 -60,262Z','rgba(255,255,255,.08)');
      if(ella){RR(-58,128,116,116,40,R2)}else{O(0,204,134,60,R2);O(0,190,96,38,'rgba(12,20,60,.35)');T('M-34,236 q-6,46 -2,84 M34,236 q6,40 2,72','#dfe9ff',7)}});
    if(!parte)RR(-40,96,80,120,34,som);
    G(0,0,rot,1,()=>{
      O(-103,8,21,30,som);O(103,8,21,30,piel);O(-103,10,10,17,'rgba(150,70,50,.35)');
      F('M-102,-40 C-104,72 -62,152 0,152 C62,152 104,72 102,-40 C100,-124 -100,-124 -102,-40Z',piel);
      if(ella)F('M-108,20 C-122,-150 -40,-162 4,-158 C78,-160 122,-110 108,20 C100,-20 92,-52 70,-72 C30,-40 -46,-46 -70,-76 C-92,-50 -100,-20 -108,20Z',pe);
      else F('M-112,6 C-126,-96 -96,-152 -30,-158 C-20,-176 14,-176 30,-160 C96,-158 128,-100 112,6 C104,-20 98,-46 84,-58 C60,-54 52,-74 40,-84 C20,-58 -40,-46 -78,-58 C-96,-44 -104,-20 -112,6Z',pe);
      if(sudor>0)G(118,-70+30*sudor,0,1,()=>F('M0,-26 C16,-2 18,18 0,20 C-18,18 -16,-2 0,-26Z','#9fdcff'),{a:Math.sin(Math.PI*clamp(sudor))});
      for(const i of[-1,1]){const ex=i*45,ey=8;if(tipo=='amor'){O(ex,ey,31,30,'#fff');G(ex,ey+5,0,.44,()=>F(COR,'#e8263e'));continue}if(tipo=='nada')continue;c.save();c.beginPath();c.ellipse(ex,ey,28,25*lp(1,1.18,sorpresa),0,0,TAU);c.clip();O(ex,ey,30,32,'#fff');const px=ex+mx*11,py=ey+my*9;O(px,py,16.5,16.5,'#2a1a33');O(px-5,py-6,5.5,5.5,'#fff');O(px+6,py+6,3,3,'rgba(255,255,255,.75)');if(ab<1){c.fillStyle=som;c.fillRect(ex-34,ey-34,68,68*(1-ab))}c.restore();
        T(`M${ex-29},${ey-6} C${ex-20},${ey-(28+4*sorpresa)*Math.max(.1,ab)} ${ex+20},${ey-(28+4*sorpresa)*Math.max(.1,ab)} ${ex+29},${ey-6}`,'#24152a',ella?8:6.5);
        if(ella)T(`M${ex+i*27},${ey-10} l${i*13},-9`,'#24152a',6);
        const q=cejas*13;T(`M${ex-25},${ey-42-10*sorpresa+(i<0?q*.6:-q)} L${ex+25},${ey-42-10*sorpresa+(i<0?-q:q*.6)}`,'#24152a',9)}
      T('M2,28 q10,24 -6,28',som,6);
      const b=boca;if(tipo!='nada')T(`M-24,${94-b*6} Q0,${94+b*20} 24,${94-b*6}`,'#8f3f3a',7);
      if(ella){O(-62,62,18,10,'rgba(232,80,90,.25)');O(62,62,18,10,'rgba(232,80,90,.25)')}
    });
    if(manos)manos()
  })}
