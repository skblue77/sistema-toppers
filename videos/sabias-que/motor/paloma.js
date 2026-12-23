// LA PALOMA. SUB y FR (tiempos de la voz) vienen de voz_paloma.js
// ---------- la paloma (mira a la derecha, las patas en y=0) ----------
const pica=(t,L,a=.1,b=.17)=>{let v=0;for(const z of L){if(t>z-a&&t<=z)v=Math.max(v,ent((t-z+a)/a));else if(t>z&&t<z+b)v=Math.max(v,1-sal((t-z)/b))}return v},hund=(t,L)=>L.reduce((m,z)=>t>=z?Math.max(m,Math.exp(-(t-z)*13)):m,0);
function paloma(x,y,s,{pico=0,dx=0,dy=0,paso=0,anda=0,gordo=1,ala=0,tipo='',mx=.6,my=0,ab=1,triste=0,boca=0,t=0,rot=0,echada=0,ojeras=0,sudor=0}={}){
  const hx=lp(88,176,pico)+dx,hy=lp(-278,-238,pico)+dy+echada*46,g=gordo;
  G(x,y,rot,s,()=>{
    if(echada<.9)for(const i of[0,1]){const w=Math.sin(paso+i*Math.PI),hp=-8+i*38,fx=hp+w*30*anda,l=Math.max(0,Math.cos(paso+i*Math.PI))*18*anda;T(`M${hp},${-70+echada*40} L${fx},${-6-l}`,i?'#f0836c':'#cf6553',13);T(`M${fx-16},${-3-l} L${fx+30},${-3-l} M${fx+4},${-5-l} L${fx+24},${-14-l}`,i?'#f0836c':'#cf6553',9)}
    G(0,echada*50+Math.sin(t*3)*1.5,0,1,()=>{
      F('M-70,-170 L-228,-122 L-214,-78 L-66,-92Z','#6d7fae');F('M-196,-132 L-228,-122 L-214,-78 L-180,-82Z','#39446c');
      G(0,-128+(g-1)*-26,-.2,1,()=>{c.save();c.beginPath();c.ellipse(0,0,130*lp(1,g,.7),88*g,0,0,TAU);c.clip();O(0,0,130*g,88*g,'#94a7d0');O(24,52*g,130*g,50*g,'#c3cfec');O(-20,-66,120,34,'rgba(255,255,255,.14)');c.restore()});
      T(`M52,-146 C96,-176 ${hx-34},${hy+96} ${hx-4},${hy+14}`,grad(60,-140,hx,hy,[[0,'#7f6cc9'],[.42,'#9a63c2'],[.72,'#35b08d'],[1,'#6f86bd']]),84);
      G(-16,-138-(g-1)*30,-.10-ala,1,()=>{F('M66,-30 C24,-66 -70,-58 -156,24 C-92,54 10,52 60,14 C78,-4 78,-20 66,-30Z','#7d91c1');c.save();c.clip(P('M66,-30 C24,-66 -70,-58 -156,24 C-92,54 10,52 60,14 C78,-4 78,-20 66,-30Z'));T('M-34,-70 C-10,-20 -26,20 -58,70','#38436b',15,'butt');T('M-80,-60 C-56,-10 -74,24 -104,66','#38436b',15,'butt');F('M-120,-10 L-170,30 L-90,60Z','#38436b');c.restore();T('M58,-22 C20,-50 -50,-46 -110,-6','rgba(255,255,255,.28)',7)})});
    O(hx,hy,50,47,'#7389bf');O(hx+6,hy+22,38,20,'rgba(40,40,100,.16)');
    G(hx+40,hy+8,0,1,()=>{G(0,6,.42*boca,1,()=>F('M-4,0 C16,2 36,4 48,12 C30,16 10,14 -4,10Z','#2e2a42'));G(0,2,-.22*boca,1,()=>F('M-6,-14 C22,-16 48,-2 60,14 C40,12 18,12 -6,10Z','#453f5e'));O(3,-9,14,9,'#f6f3fc',.15)});
    for(const i of[0,1])O(hx-4+i*36,hy-16+i*3,28,28,'#ff9f45');if(ojeras)for(const i of[0,1])T(`M${hx-20+i*36},${hy+10+i*3} q16,12 32,0`,`rgba(70,40,110,${.7*ojeras})`,6);
    ojos(hx-4,hy-16,23,{mx,my,tipo,ab,triste,t,lid:'#5f74a8',lid2:'#6b80b5'});
    if(sudor>0)for(let i=0;i<3;i++){const k=(t*1.5+i/3)%1;G(hx-30-46*k-i*10,hy-50-26*Math.sin(k*3)+44*k,-.5,.8,()=>F('M0,-16 C10,-1 11,11 0,12 C-11,11 -10,-1 0,-16Z','#a9e2ff'),{a:sudor*(1-k)})}
  })}
function grano(x,y,s,r=0,a=1){G(x,y,r,s,()=>{F('M0,-26 C20,-26 26,-6 20,10 C15,24 8,28 0,28 C-8,28 -15,24 -20,10 C-26,-6 -20,-26 0,-26Z','#f2b21d');F('M0,-22 C15,-22 20,-6 15,8 C8,14 -8,14 -15,8 C-20,-6 -15,-22 0,-22Z','#ffd84d');O(-7,-9,5,8,'rgba(255,255,255,.75)');O(0,21,8,5,'#fff3c9')},{a})}
// ---------- la caja ----------
const PX=446,PY=1290,BOTX=828,BOTY=996;          // donde se para, y el boton
function labo(t,{sinMesa=0}={}){c.fillStyle=grad(0,-200,0,1500,[[0,'#0c5a73'],[.55,'#1a8a94'],[1,'#3cb3a4']]);c.fillRect(-W,-H,W*3,H*3);
  for(let i=0;i<14;i++)T(`M${-500+i*170},-900 L${-500+i*170},1500`,'rgba(255,255,255,.045)',6);
  G(0,0,0,1,()=>{RR(-60,150,430,22,8,'#0a4257');const fr=['#ff7a59','#ffd34f','#b98cff'];for(let i=0;i<3;i++){const x=30+i*115;RR(x-12,40,24,60,6,'rgba(220,250,255,.55)');F(`M${x-12},92 L${x-48},150 L${x+48},150 L${x+12},92Z`,'rgba(220,250,255,.42)');F(`M${x-26},114 L${x-46},148 L${x+46},148 L${x+26},114Z`,fr[i]);O(x-8+6*osc(t,.6,i*.3),128,5,5,'rgba(255,255,255,.7)')}
    RR(690,60,330,190,18,'#e8f3f6');T('M724,206 L780,168 L834,184 L894,110 L980,96','#e5383b',9);T('M716,220 L996,220 M716,220 L716,86','#0a4257',6)});
  if(!sinMesa)mesa(t)}
function mesa(t){c.fillStyle=grad(0,1345,0,1800,[[0,'#d98a55'],[1,'#b7643f']]);c.fillRect(-W,1345,W*3,470);for(let i=0;i<9;i++)T(`M-600,${1392+i*50} C0,${1380+i*52} 700,${1410+i*49} 1700,${1390+i*51}`,'rgba(90,36,30,.13)',5);RR(66,1346,948,40,20,'rgba(80,30,40,.28)');
  c.fillStyle='#8a4632';c.fillRect(-W,1800,W*3,40);c.fillStyle='#5d2b2b';c.fillRect(-W,1840,W*3,900);
  G(262,1632,-.10,1,()=>{RR(-190,-104,392,226,14,'rgba(80,30,40,.30)');RR(-196,-112,392,220,12,'#2f7fb8');RR(-184,-104,184,204,8,'#fffaf0');RR(0,-104,184,204,8,'#f4ecdc');for(let i=0;i<5;i++){T(`M-168,${-70+i*36} L-20,${-70+i*36} M20,${-70+i*36} L168,${-70+i*36}`,'#c5d3e6',4)}for(let i=0;i<4;i++){T(`M${-160+i*36},-88 l10,12 l16,-24`,'#1fa35b',7);T(i==2?`M${20+i*36},-88 l10,12 l16,-24`:`M${22+i*36},-98 l20,20 m0,-20 l-20,20`,i==2?'#1fa35b':'#d8324a',7)}T('M-160,-20 q30,-20 60,0 t60,0 M20,-18 q30,-18 60,0 t70,0 M20,18 q30,-18 60,0','#7b8bb0',5)});
  G(520,1700,-.5,1,()=>{RR(-110,-11,180,22,4,'#ffd34f');F('M70,-11 L104,0 L70,11Z','#f2d3a8');F('M94,-4 L106,0 L94,4Z','#17122b');RR(-134,-11,26,22,6,'#ff7a8a')});
  G(842,1640,0,1,()=>{O(10,66,112,26,'rgba(80,30,40,.28)');c.beginPath();c.ellipse(98,-6,44,46,0,0,TAU);T2('#e9eef9',20);F('M-88,-74 L88,-74 L76,58 Q0,92 -76,58Z','#f6f8ff');F('M-88,-74 L-40,-74 L-40,76 Q-64,70 -76,58Z','rgba(90,110,170,.14)');O(0,-74,88,26,'#dfe6f5');O(0,-70,76,20,'#6b3b2a');O(-20,-74,26,6,'rgba(255,255,255,.2)');for(let i=0;i<2;i++){c.globalAlpha=.4;T(`M${-20+i*40},-96 q${16*osc(t,.4,i*.3)},-28 0,-54 q${-16*osc(t,.4,i*.3)},-26 0,-50`,'#fff',9);c.globalAlpha=1}corazon(-6,6,.5)});
  for(let i=0;i<8;i++)grano(470+az(i,31)*230,1510+az(i,32)*120,.62,az(i,33)*6)}
function tanque(k,{cor=0,t=0,tela=0}={}){RR(806,300,164,212,26,'rgba(225,246,255,.42)','#e9f4fb',8);c.save();c.beginPath();c.roundRect(812,306,152,200,20);c.clip();const y0=510-186*k;for(let i=0;i<44;i++){const f=Math.floor(i/5),x=824+(i%5)*32+(f%2)*14,y=500-f*24;if(y>y0)cor?corazon(x,y,.30,{rot:az(i,7)-.5}):grano(x,y,.62,az(i,7)*3)}c.restore();RR(796,284,184,30,12,'#c3cfe2');RR(822,300,14,150,7,'rgba(255,255,255,.55)');
  if(tela>0){c.save();c.globalAlpha=tela;T('M806,330 Q770,360 740,420 M806,380 Q780,400 740,420 M806,440 Q780,436 740,420 M790,350 Q782,395 790,437 M768,378 Q764,400 768,428','rgba(255,255,255,.8)',3);O(740,452,9,9,'#231c3a');T('M740,420 L740,446','#fff',2.5);c.restore()}}
function caja(t,{a='#ffc56b',b='#f08a4b',bot=0,col='#e5383b',col2='#a81f2c',lamp=1,k=1,cor=0,cerrado=0,dia=null,tela=0,pared}={}){
  tanque(k,{cor,t,tela});RR(66,496,948,858,50,'#f3f6fd');RR(66,1290,948,64,[0,0,50,50],'#cfd8ea');c.save();c.beginPath();c.roundRect(102,532,876,772,28);c.clip();c.fillStyle=grad(0,532,0,1304,[[0,a],[1,b]]);c.fillRect(102,532,876,772);
  if(dia!=null){const n=.5+.5*Math.cos(dia*TAU),al=[(Math.sin(dia*TAU)*.5+.5)];c.save();c.beginPath();c.roundRect(200,600,300,220,24);c.clip();c.fillStyle=`rgb(${lp(24,120,n)|0},${lp(22,205,n)|0},${lp(84,255,n)|0})`;c.fillRect(200,600,300,220);if(n<.5)for(let i=0;i<14;i++)O(210+az(i,3)*280,610+az(i,4)*150,2.6,2.6,'#fff');const an=dia*TAU;O(350+150*Math.sin(an),820-160*Math.cos(an),38,38,'#ffd84d');O(350-150*Math.sin(an),820+160*Math.cos(an),32,32,'#f4f1dc');c.restore();c.beginPath();c.roundRect(200,600,300,220,24);T2('#f3f6fd',14)}
  if(pared)pared();
  if(lamp>0){c.save();c.globalCompositeOperation='screen';c.globalAlpha=lamp;c.fillStyle=grad(0,540,0,1300,[[0,'rgba(255,250,220,.55)'],[1,'rgba(255,240,200,.05)']]);c.beginPath();c.moveTo(470,540);c.lineTo(610,540);c.lineTo(860,1304);c.lineTo(200,1304);c.fill();c.restore()}
  if(lamp<1){c.fillStyle=`rgba(14,16,58,${.46*(1-lamp)})`;c.fillRect(102,532,876,772)}
  RR(478,520,124,34,14,'#8793b5');O(540,558,44,16,lamp>.3?'#fffbe0':'#5d6688');
  c.fillStyle='rgba(60,30,60,.22)';c.fillRect(102,1262,876,60);for(let i=0;i<24;i++)T(`M${110+i*38},1268 L${96+i*38},1304`,'rgba(255,255,255,.35)',5);
  RR(846,520,150,800,0,'#dbe3f2');RR(846,520,12,800,0,'#b9c5dd');for(const y of[566,1130])O(958,y,8,8,'#9aa8c6');
  RR(896,540,34,620,17,'rgba(70,90,140,.28)');RR(902,546,8,606,4,'rgba(255,255,255,.6)');
  RR(836,1150,160,150,[60,0,0,0],'#2b3157');F('M846,1206 L716,1236 Q704,1240 708,1252 L716,1282 Q720,1292 732,1292 L846,1292Z','#a9b6d2');F('M846,1206 L716,1236 L846,1240Z','#7f8db0');
  if(cerrado>0){c.save();c.beginPath();c.rect(836,1146,160,160*cerrado);c.clip();RR(838,1150,158,146,[56,0,0,0],'#c9324a');T('M880,1186 L950,1262 M950,1186 L880,1262','#fff',16);c.restore()}
  RR(BOTX-4,BOTY-78,26,156,10,'#8793b5');c.save();c.beginPath();c.rect(BOTX-90,BOTY-90,90,180);c.clip();O(BOTX,BOTY,52*(1-.55*bot),62,col2);O(BOTX+3,BOTY-3,49*(1-.55*bot),58,col);O(BOTX-22*(1-.55*bot),BOTY-26,9,15,'rgba(255,255,255,.7)',.4);c.restore();
  if(bot>.03)luz(BOTX-30,BOTY,230,'255,190,150',.5*bot);c.restore()}
// el grano: baja por el tubo, sale por la bandeja y salta a la boca (bx,by)
function cae(t,z,bx,by,f=grano,s=1.15){const k=t-z;if(k<0||k>.62)return;if(k<.2)f(913,560+590*Math.pow(k/.2,1.5),s*.72);else if(k<.3)f(lp(846,762,(k-.2)/.1),lp(1180,1222,(k-.2)/.1),s);else{const q=clamp((k-.3)/.28);f(lp(762,bx,q),lp(1222,by,q)-250*Math.sin(q*Math.PI)*(1-.3*q),s*lp(1,.75,q),q*7)}}
const frente=()=>{c.save();c.globalAlpha=.10;F('M150,1290 L330,540 L430,540 L250,1290Z','#fff');F('M290,1290 L470,540 L500,540 L320,1290Z','#fff');c.restore()};
const AMB=['#ffc56b','#f08a4b'],VER=['#a8e87c','#35ad84'],MOR=['#c9a2ff','#7a59d6'],ROS=['#ff9fb8','#b4487e'];
function pics(t,L,n=99){L.forEach((z,i)=>{const k=(t-z)/.34;if(k<0||k>1||i>=n)return;G(690+(i%3-1)*70-40*az(i,5),800-90*az(i,6)-70*k,(az(i,8)-.5)*.5,lp(.7,1.15,sal(k)),()=>{c.font=MON(66,900);c.textAlign='center';c.lineWidth=14;c.strokeStyle='#17122b';c.lineJoin='round';c.strokeText('¡PIC!',0,0);c.fillStyle='#ffe14f';c.fillText('¡PIC!',0,0)},{a:1-ent(k)})})}
// ---------- 1. gancho ----------
const S1=3.55,S2=5.80,S3=8.02,S4=9.96,S5=12.68,S6=14.86,S7=16.68,S8=19.86,S9=21.72,S10=25.05,S11=26.3,S12=29.08,S13=30.94;
const P1=[.34,.66,.96,1.28,1.5,1.7,1.88,2.05,2.22];
function e1(t){const p=pica(t,P1),am=t>2.5,g=hund(t,P1),sal_=am&&t>3.02?Math.abs(Math.sin((t-3.02)*9))*60*Math.exp(-(t-3.02)*1.5):0;
  CAM(540+6*g*osc(t,15),lp(925,935,ss(0,3.5,t)),lp(1.0,1.075,ss(0,3.5,t)),0,()=>{labo(t);caja(t,{a:AMB[0],b:AMB[1],bot:g,k:.8});
    paloma(PX,PY-sal_,1.25,{pico:p,t,tipo:am?'amor':'',mx:.8,my:.1+.4*p,boca:am&&t>3?.9*Math.abs(osc(t,2.2)):0,sudor:t>1.2&&!am?1:0,dy:am?-10*osc(t,2):0,ala:am?.25*Math.abs(osc(t,4)):0});
    P1.forEach(z=>chispa(776,BOTY,t,z,.8));cae(t,2.42,650,940);if(t>3)for(let i=0;i<3;i++){const k=clamp((t-3-i*.1)/.7);if(k>0&&k<1)corazon(560+i*60-40*k,900-170*k-i*20,.4*Math.sin(k*3.1),{rot:.2*osc(t,1,i*.3)})}frente()});
  pics(t,P1);pastilla('¿SABÍAS QUE…?',290,pop(-.12,t,.35))}
// ---------- 2. frente a un boton ----------
function e2(t){const pa=t<4.75?(t-3.55)*11:0,x=kf(t,[[3.5,40],[4.75,392,'o'],[5.8,410]]),z=ent((t-4.98)/.5);
  CAM(lp(540,792,z),lp(860,BOTY,z),lp(.96,2.35,z),0,()=>{labo(t);
    cientifico(250,452,1.0,[clamp((x-250)/200,-1,1),.8],0,t);cientifico(520,456,1.0,[clamp((x-520)/200,-1,1),.8],1,t,.4);
    caja(t,{a:AMB[0],b:AMB[1],k:.8,bot:.12*Math.max(0,osc(t,1.6))});luz(790,BOTY,260,'255,120,110',.35+.25*osc(t,1.6));
    paloma(x,PY,1.25,{paso:pa,anda:t<4.75?1:0,dx:t<4.75?16*Math.sin(pa*2):kf(t,[[4.75,0],[5.0,46,'o'],[5.8,54]]),dy:t>4.75?14*ss(4.85,5.1,t):0,t,mx:.95,my:t>4.7?.1:0,tipo:t>4.8&&t<5.3?'susto':''});frente()});
  const q=pop(4.86,t,.25);if(q>0&&t<5.45)G(560,820,.1,q,()=>{c.font=MON(150,900);c.textAlign='center';c.lineWidth=20;c.strokeStyle='#17122b';c.strokeText('?',0,0);c.fillStyle='#ffe14f';c.fillText('?',0,0)},{a:1-ss(5.2,5.4,t)})}
// ---------- 3 y 4. siempre / a veces ----------
const P3=[6.10,6.56,7.02,7.48],P4=[[8.24,0],[8.56,0],[8.88,1],[9.24,0],[9.54,0]];
function e3(t){const g=hund(t,P3),p=pica(t,P3),n=P3.filter(z=>t>z+.5).length,go=1+.115*P3.reduce((s,z)=>s+pop(z+.52,t,.24),0);
  CAM(540+10*g,920,lp(1.0,1.07,ss(S2,S3,t)),0,()=>{labo(t);caja(t,{a:VER[0],b:VER[1],bot:g,k:.95});paloma(PX-18*(go-1)*4,PY,1.25,{pico:p,t,gordo:go,boca:P3.some(z=>t>z+.34&&t<z+.54)?1:.1,tipo:t>7.3&&p<.1?'amor':'',mx:.7});P3.forEach(z=>{chispa(776,BOTY,t,z,.8);cae(t,z,650,950)});frente()});
  P3.forEach((z,i)=>ficha(270+i*118,424,1,pop(z+.12,t,.24)));pastilla('SIEMPRE',290,pop(7.0,t,.3),'#12734a')}
function e4(t){const L=P4.map(q=>q[0]),g=hund(t,L),p=pica(t,L),ult=P4.filter(q=>t>q[0]+.12).pop(),mal=ult&&!ult[1]&&p<.1;
  CAM(540+10*g,920,lp(1.0,1.07,ss(S3,S4,t)),0,()=>{labo(t);caja(t,{a:MOR[0],b:MOR[1],bot:g,k:.95});paloma(PX,PY,1.25,{pico:p,t,boca:t>9.2&&t<9.42?1:.05,tipo:t>9.0&&t<9.4&&p<.2?'amor':'',mx:mal?.4:.7,my:mal?.75:.1,triste:mal&&(t<8.8||t>9.6)?.7:0});L.forEach(z=>chispa(776,BOTY,t,z,.8));cae(t,8.88,650,950);frente()});
  P4.forEach(([z,o],i)=>ficha(212+i*118,424,o,pop(z+.1,t,.24)));pastilla('A VECES',290,pop(8.6,t,.3),'#5a35b8')}
// ---------- 5. la maquina de la suerte ----------
const PA5=[10.42],ALTO=[11.2,11.72,12.38],META=[24,28,33];
function rodillo(x,i,t){const u=ALTO[i]-t,pos=META[i]-(u>0?(i<2?u*13:(u>.42?.42*4+(u-.42)*13:Math.pow(u/.42,1.6)*1.68)):-.10*Math.exp(u*9)*Math.sin(-u*22)),on=t>PA5[0]?1:0,q=on?pos:META[i]-ALTO[i]*0-9;
  c.save();c.beginPath();c.roundRect(x-104,560,208,270,18);c.clip();c.fillStyle=grad(0,560,0,830,[[0,'#cfc6e6'],[.25,'#fffdf6'],[.75,'#fffdf6'],[1,'#cfc6e6']]);c.fillRect(x-104,560,208,270);const b=Math.floor(q);for(let j=-1;j<=2;j++){const y=695+(j-(q-b))*200,m=((b+j)%4+4)%4;if(m==0)grano(x,y,2.7);else if(m==2){c.font=MON(150,900);c.textAlign='center';c.fillStyle='#7a59d6';c.fillText('?',x,y+52)}else T(`M${x-50},${y-50} L${x+50},${y+50} M${x+50},${y-50} L${x-50},${y+50}`,'#d8324a',30)}c.restore();c.beginPath();c.roundRect(x-104,560,208,270,18);T2('#5a1f2c',10)}
function e5(t){const p=pica(t,PA5),g=hund(t,PA5),fin=t>ALTO[2];CAM(540,lp(860,820,ss(S4,S5,t)),lp(.98,1.07,ss(S4,S5,t)),0,()=>{c.fillStyle=grad(0,-200,0,1500,[[0,'#2a1259'],[.6,'#6a2c9a'],[1,'#b4487e']]);c.fillRect(-W,-H,W*3,H*3);haces(540,690,18,1500,.16,t,4,'255,214,140');c.fillStyle=grad(0,1330,0,1900,[[0,'#7d1f4e'],[1,'#3a1140']]);c.fillRect(-W,1330,W*3,900);for(let j=0;j<6;j++)for(let i=0;i<9;i++)G(-60+i*150+(j%2)*75,1400+j*96,0,1+.06*j,()=>F('M0,-30 L46,0 L0,30 L-46,0Z',(i+j)%2?'rgba(255,211,79,.16)':'rgba(255,120,170,.13)'));for(let i=0;i<34;i++)grano(40+az(i,41)*1000,1520+az(i,42)*360,.8+.5*az(i,43),az(i,44)*6);
    G(1000,690,0,1,()=>{const b=kf(t,[[10.3,-.5],[10.46,.7,'o'],[10.9,-.5]]);RR(-30,-50,50,100,14,'#8a2436');G(0,0,b,1,()=>{T('M0,0 L56,-190','#d6deef',20);O(60,-206,38,38,'#ffd34f');O(48,-218,10,10,'#fff')})});
    RR(640,880,340,470,30,'#a32a40');RR(96,410,888,560,60,'#d63a50');RR(96,410,888,560,60,null,'#ffd34f',16);RR(138,520,804,350,34,'#7d1f33');
    for(let i=0;i<26;i++){const k=i/26*2888,q=k<888?[96+k,410]:k<1448?[984,410+k-888]:k<2336?[984-(k-1448),970]:[96,970-(k-2336)];O(q[0],q[1],13,13,(i+Math.floor(entero(t)*7))%2?'#fff6c9':'#ff9a3c')}
    [262,540,818].forEach((x,i)=>rodillo(x,i,t));RR(120,684,840,22,8,'rgba(255,211,79,.35)');
    c.font=MON(56,900);c.textAlign='center';c.fillStyle='#ffe9a8';c.fillText(fin?'CASI…':'¿SERÁ ESTE?',540,496);
    RR(626,1000,26,156,10,'#8793b5');c.save();c.beginPath();c.rect(540,980,86,200);c.clip();O(630,1078,52*(1-.55*g),62,'#a81f2c');O(633,1075,49*(1-.55*g),58,'#ff5a4d');c.restore();chispa(580,1078,t,PA5[0],.9);
    paloma(300,1330,1.08,{pico:p,t,mx:.4,my:fin?.3:-.95,tipo:t>10.6&&!fin?'susto':'',boca:t>10.6&&!fin?.45:0,triste:fin?.8:0,dy:t>10.6?-8+4*osc(t,6):0,dx:-10})})}
// ---------- 6. dejaron de darles a todas ----------
function mitad(t,x,al,f){c.save();c.translate(x,560);c.scale(.55,.55);c.translate(-540,-300);f();c.restore()}
function e6(t){const v=1-ss(13.1,13.75,t),fr=ss(14.18,14.32,t),pk=[13.2,13.62,14.05,14.46],pB=[13.05,13.4,13.72,14.0,14.3,14.62];CAM(540,lp(900,880,ss(S5,S6,t)),lp(1.0,1.05,ss(S5,S6,t)),0,()=>{labo(t);
    const ay=lp(0,34,ss(13.0,13.3,t));cientifico(300,470+ay,1.15,[-.2,.9],0,t);cientifico(780,470+ay,1.15,[.3,.9],1,t,.4);
    [[272,VER,1.46,pk],[808,MOR,1,pB]].forEach(([x,col,go,L],i)=>mitad(t,x,0,()=>{const g=hund(t,L);caja(t,{a:col[0],b:col[1],bot:g,k:.9*v,lamp:1-.9*fr,cerrado:sal(li(14.14,14.32,t))});paloma(PX,PY,1.25,{pico:pica(t,L),gordo:go,t,mx:.7,my:fr>.5?.8:.1,tipo:t>14.2&&t<14.6?'susto':'',boca:0});frente()}));
    for(const[x,s,q]of[[272,'SIEMPRE','#12734a'],[808,'A VECES','#5a35b8']])G(x,1236,0,.86,()=>{c.font=MON(43);const w=c.measureText(s).width;RR(-w/2-44,-46,w+88,92,46,q);c.fillStyle='#fffaf0';c.textAlign='center';c.fillText(s,0,16)})});
  const k=pop(14.3,t,.26);if(k>0)G(540,330,-.04,k,()=>{c.font=MON(74,900);const w=c.measureText('SE ACABÓ').width;RR(-w/2-46,-66,w+92,132,24,'#d8324a','#fff',9);c.fillStyle='#fff';c.textAlign='center';c.fillText('SE ACABÓ',0,27)})}
// ---------- 7. las primeras se rindieron ----------
function bandera(x,y,k,t){if(k<=0)return;G(x,y,.10,1,()=>{T(`M0,0 L0,${-330*k}`,'#8a5a34',15);c.beginPath();c.moveTo(4,-326*k);for(let i=0;i<=12;i++)c.lineTo(4+i*17*k,-326*k+11*Math.sin(i*.6-t*8)*i/12);for(let i=12;i>=0;i--)c.lineTo(4+i*17*k,-326*k+136*k+11*Math.sin(i*.6-t*8)*i/12);c.closePath();c.fillStyle='#fff';c.fill()})}
function e7(t){const L=[15.08,15.36],g=hund(t,L),ec=ss(15.62,15.95,t),du=ss(15.95,16.15,t);CAM(lp(540,500,ss(S6,S7,t)),lp(920,960,ss(S6,S7,t)),lp(1.02,1.2,ss(S6,S7,t)),0,()=>{labo(t);caja(t,{a:VER[0],b:VER[1],bot:g,k:0,lamp:.45,cerrado:1});
    bandera(268,1180,pop(15.66,t,.34)*1.35,t);paloma(PX,PY,1.25,{pico:pica(t,L),gordo:1.46,t,echada:ec,mx:t>15.45?-.2:.8,my:t>15.42?.7:.1,ab:lp(1,.0,du),dy:16*du,boca:0});L.forEach(z=>chispa(776,BOTY,t,z,.7));
    for(let i=0;i<3;i++){const k=((t-16.0)*.9-i*.3);if(k>0&&k<1)G(640+90*k+30*Math.sin(k*6),860-190*k,.2*Math.sin(k*5),.6+.7*k,()=>{c.font=MON(90,900);c.fillStyle='#fff';c.fillText('Z',0,0)},{a:Math.sin(k*3.1)})}frente()})}
// ---------- 8. y las otras siguieron picando ----------
const P8=(()=>{const L=[];let z=16.98;while(z<19.86){L.push(+z.toFixed(3));z+=lp(.40,.105,li(17,19.0,z))}return L})();
function e8(t){const g=hund(t,P8),p=pica(t,P8,.07,.12),d=t<17.2?0:Math.pow(t-17.2,1.5)*1.05,u=ss(S7,S8,t);CAM(lp(540,612,u)+(7+9*u)*g*osc(t,17),lp(920,960,u)+5*g*osc(t,13),lp(1.0,1.26,u),0,()=>{labo(t);const n=.5+.5*Math.cos(d*TAU);caja(t,{a:MOR[0],b:MOR[1],bot:g,k:0,lamp:.35+.65*n,cerrado:1,dia:d,tela:ss(18.0,18.8,t)});
    paloma(PX,PY,1.25,{pico:p,t,mx:.9,my:.1,sudor:ss(17.8,18.2,t),ojeras:ss(17.9,19.2,t),boca:.1,gordo:lp(1,.86,u)});P8.forEach(z=>chispa(776,BOTY,t,z,.8,'#ffd8ec'));frente()});pics(t,P8)}
function e8b(t){const z=21.36,p=pica(t,[z],.12,.4),ret=ss(20.7,21.18,t)*(1-li(21.24,21.3,t));CAM(540,960,lp(1,1.09,ss(S8,S9,t)),0,()=>{c.fillStyle=grad(0,0,0,1600,[[0,'#5b41b4'],[1,'#a77cf0']]);c.fillRect(-W,-H,W*3,H*3);haces(1000,960,12,1500,.16,t,3,'255,190,230',2.2,4.1);
    G(1010,1120,0,2.2,()=>{RR(-10,-78,60,156,10,'#8793b5');c.save();c.beginPath();c.rect(-90,-90,82,180);c.clip();const g=hund(t,[z]);O(0,0,52*(1-.55*g),62,'#a81f2c');O(3,-3,49*(1-.55*g),58,'#e5383b');c.restore()});
    paloma(150-60*ret+70*p,1990,3.3,{pico:p,t,mx:.75,my:lp(-.55,.05,ss(20.62,20.8,t)),ojeras:1,boca:t>21.45?.25:.08,tipo:t>21.42?'susto':'',ab:t>20.1&&t<20.2?.1:1});chispa(880,1120,t,z,1.6)});
  nube(620,560,1.35,pop(20.14,t,.32)*(1-ss(21.28,21.4,t)),()=>grano(0,-4,2.0+.1*osc(t,1.6),.12*osc(t,.8)));const k=pop(20.1,t,.25)*(1-ss(21.28,21.4,t));O(470,716,22*k,22*k,'#fffaf0');O(430,762,13*k,13*k,'#fffaf0');
  if(t>21.36)G(760,900,.06,pop(21.4,t,.22),()=>{c.font=MON(92,900);c.textAlign='center';c.lineWidth=18;c.strokeStyle='#17122b';c.strokeText('NADA',0,0);c.fillStyle='#fff';c.fillText('NADA',0,0)})}
// ---------- 9. tu tambien ----------
const DES=[22.02,22.44,22.86],TAP=[23.72,24.02,24.3,24.56,24.8];
function pagina(i,t){ // lo que sale en el telefono (600 x 1000)
  c.save();c.beginPath();c.rect(0,0,600,1000);c.clip();
  if(i==0){c.fillStyle=grad(0,0,0,1000,[[0,'#1a1450'],[1,'#7a4a9c']]);c.fillRect(0,0,600,1000);foco(320,360,1,1,t,{cable:-600,r:420});polilla(250+110*Math.cos(t*5),520+70*Math.sin(t*5),-.2,.62,{fase:t*8,t})}
  if(i==1){c.fillStyle=grad(0,0,0,1000,[[0,'#59c5ff'],[.55,'#bfeaff'],[.56,'#43b35c'],[1,'#2a8a48']]);c.fillRect(0,0,600,1000);T('M110,560 L110,300 L490,300 L490,560','#fff',18);const k=(t*1.3)%1;G(300+90*k,760-330*k,t*9,1.5-.8*k,()=>{O(0,0,50,50,'#fff');for(let q=0;q<5;q++)O(Math.cos(q*1.257)*34,Math.sin(q*1.257)*34,12,12,'#22233f');O(0,0,14,14,'#22233f')})}
  if(i==2){c.fillStyle='#ffd34f';c.fillRect(0,0,600,1000);G(300,640,.05*osc(t,1.5),1.6,()=>{F('M-90,40 C-130,-40 -110,-150 -90,-190 L-40,-130 L40,-130 L90,-190 C110,-150 130,-40 90,40Z','#2b2440');O(0,60,110,90,'#2b2440');for(const i of[-1,1]){O(i*42,-66,26,30,'#c8ff6b');O(i*42+6*osc(t,.8),-66,9,24,'#17122b')}F('M-12,-24 L12,-24 L0,-8Z','#ff8fa8')})}
  if(i==3){c.save();c.translate(-170,-250);c.scale(.87,.87);const L=TAP,g=hund(t,L);labo(t);caja(t,{a:AMB[0],b:AMB[1],bot:g,k:.8});paloma(PX,PY,1.25,{pico:pica(t,L),t,mx:t<23.6?-.1:.8,my:0,ab:t>23.3&&t<23.4?.1:1});L.forEach(z=>chispa(776,BOTY,t,z,.8));frente();c.restore();G(300,120,0,.8,()=>{c.font=MON(43);RR(-230,-48,460,96,48,'#0a0e24');c.fillStyle='#fffaf0';c.textAlign='center';c.fillText('¿SABÍAS QUE…?',0,15)})}
  for(let q=0;q<3;q++)G(540,560+q*125,0,1,()=>{c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=10;if(q==0)G(0,0,0,.56,()=>F(COR,'#fff'));if(q==1){O(0,0,31,28,'#fff');F('M-18,16 L-30,38 L4,26Z','#fff')}if(q==2)F('M-32,4 C-30,-22 -8,-26 4,-26 L4,-40 L36,-10 L4,20 L4,4 C-12,2 -24,6 -34,26Z','#fff')});
  c.restore()}
function e9(t){const s=DES.reduce((q,z)=>q+sal(li(z,z+.24,t)),0),tp=hund(t,TAP),pt=pica(t,TAP);let tx=890,ty=1130;for(const z of DES)if(t>z-.14&&t<z+.32){const k=li(z-.02,z+.2,t);ty=kf(t,[[z-.14,1150],[z-.02,1120],[z+.2,650,'o'],[z+.32,900]]);tx=800-30*Math.sin(k*3)}if(t>23.2){tx=lp(850,812,ss(23.2,23.6,t))-16*pt;ty=lp(980,948,ss(23.2,23.6,t))-10*pt}
  CAM(540,lp(900,880,ss(S9,S10,t)),lp(1.0,1.1,ss(23.0,S10,t))*lp(1.06,1,sal(li(S9,S9+.3,t))),.012*osc(t,.3),()=>{c.fillStyle=grad(0,0,0,1700,[[0,'#141338'],[1,'#3d2570']]);c.fillRect(-W,-H,W*3,H*3);luz(540,800,980,'150,140,255',.38);
    F('M330,2000 C250,1720 96,1520 150,1220 C166,1150 230,1090 290,1130 L620,1360 C760,1470 700,1640 660,2000Z','#d99468');F('M330,2000 C262,1740 150,1560 176,1330 C240,1480 420,1500 640,1520 C690,1640 640,1800 620,2000Z','#e3a076');
    RR(218,308,644,1050,64,'#0b0d24','#2b315f',9);c.save();c.beginPath();c.roundRect(240,332,600,1000,44);c.clip();c.translate(240,332);const b=Math.floor(s+1e-6);for(let i=b;i<=Math.min(3,b+1);i++){c.save();c.translate(0,(i-s)*1000);pagina(i,t);c.restore()}c.restore();RR(470,350,140,24,12,'#0b0d24');
    G(0,0,0,1,()=>{T(`M1130,1640 C1120,1420 1060,1300 ${tx+70},${ty+120}`,'#d99468',150);T(`M1120,1640 C1110,1400 1040,1270 ${tx},${ty}`,'#efb48c',116);O(tx-14,ty-16,34,40,'#ffd9bd',-.7);if(t>23.2){c.globalAlpha=tp;c.beginPath();c.arc(tx-20,ty-20,60+90*(1-tp),0,TAU);T2('#fff',10*tp);c.globalAlpha=1}});
    for(let i=0;i<4;i++)RR(196,1010+i*84,74,66,32,'#efb48c')})}
// ---------- 10 a 13. la misma caja, contigo adentro ----------
const pantalla=(t,o={})=>()=>{RR(130,600,300,290,26,'#2b1440','#fff',12);c.save();c.beginPath();c.roundRect(136,606,288,278,20);c.clip();c.fillStyle=grad(0,590,0,890,[[0,'#ff9fb8'],[1,'#ffd9a8']]);c.fillRect(130,600,300,290);busto(280,766,.78,{ella:1,mx:.6,my:.3,boca:.6,resp:osc(t,.3),...o});c.restore()};
const cor1=(x,y,s,r=0)=>corazon(x,y,s*.8,{rot:Math.sin(r)*.4});
function tuCaja(t,L,o={},ch={},p2={}){const g=hund(t,L),p=pica(t,L,.12,.2);caja(t,{a:ROS[0],b:ROS[1],bot:g,k:.75,cor:1,col:'#ff4d78',col2:'#b01f4e',pared:p2===0?null:pantalla(t,p2),...o});G(792,BOTY+2,0,.34*(1-.3*g),()=>F(COR,'#fff'));
  chibi(604,1292,1.16,{mx:.9,my:.2,boca:-.3,cejas:.4,manoD:[lp(92,140,p),lp(-206,-254,p)],...ch});L.forEach(z=>chispa(770,BOTY,t,z,.8,'#ffd0dc'))}
function e10(t){const L=[25.32,25.62,25.9,26.14];CAM(540,lp(925,935,ss(S10,S11,t)),lp(1.16,1.03,sal(li(S10,S10+.7,t))),0,()=>{labo(t);tuCaja(t,L);frente()})}
function burbuja(x,y,w,txt,mio,k,col){if(k<=0)return;G(x,y,0,k,()=>{c.shadowColor='rgba(10,6,30,.3)';c.shadowBlur=16;c.shadowOffsetY=6;RR(-w/2,-62,w,124,mio?[44,44,10,44]:[44,44,44,10],col||(mio?'#5a8dff':'#fffaf0'));c.shadowColor='transparent';c.font=MON(56,800);c.textAlign='center';c.fillStyle=mio?'#fff':'#17122b';c.fillText(txt,0,20)})}
function hoja(dia,k,t0){ // calendario
  G(540,360,0,1,()=>{RR(-190,-120,380,250,30,'rgba(10,6,30,.25)');RR(-190,-130,380,250,30,'#fffaf0');RR(-190,-130,380,84,[30,30,0,0],'#d8324a');for(const x of[-110,110]){RR(x-10,-156,20,54,10,'#e6ebf7')}c.font=MON(66,900);c.textAlign='center';c.fillStyle='#17122b';c.fillText(dia,0,62)});
  if(k>0&&k<1){c.save();c.translate(540,316);c.scale(1,Math.cos(k*Math.PI*.96));G(0,44,0,1,()=>{RR(-190,-46,380,166,[0,0,30,30],k<.5?'#fffaf0':'#e5dccb');if(k<.5){c.font=MON(66,900);c.textAlign='center';c.fillStyle='#17122b';c.fillText('LUNES',0,62)}});c.restore()}}
function e11(t){const F1=27.42,k=li(F1,F1+.34,t),m=ss(F1,F1+.4,t),ma=k>.45;CAM(540,900,lp(1.0,1.06,ss(S11,S12,t)),0,()=>{c.fillStyle=grad(0,0,0,1500,[[0,`rgb(${lp(255,36,m)|0},${lp(140,34,m)|0},${lp(150,92,m)|0})`],[1,`rgb(${lp(255,84,m)|0},${lp(205,70,m)|0},${lp(150,150,m)|0})`]]);c.fillRect(-W,-H,W*3,H*3);
      if(m<1)for(let i=0;i<9;i++){const q=(t*.5+i/9)%1;corazon(80+i*120,1250-900*q,.5+.3*az(i,3),{rot:.3*osc(t,.5,i*.2),a:(1-m)*.55*Math.sin(q*3.1)})}
      if(m>0)for(let i=0;i<40;i++){const q=(t*1.6+az(i,82))%1;c.globalAlpha=m;T(`M${az(i,84)*1200-60-50*q},${-60+1500*q} l-8,50`,'rgba(170,190,255,.35)',4)}c.globalAlpha=1;
      busto(540,1060,1.36,{mx:0,my:lp(-.5,.5,m),boca:lp(1.1,-1,m),cejas:lp(-.2,1.0,m),tipo:t<F1?'amor':'',resp:osc(t,.3),ab:t>28.2&&t<28.32?.1:1});
      if(m>0){c.fillStyle=`rgba(20,14,70,${.22*m})`;c.fillRect(-W,-H,W*3,H*3)}});
  hoja(k>0?'MARTES':'LUNES',k);
  if(t<F1+.12){const q=pop(26.86,t,.28)*(1-ss(F1,F1+.12,t));burbuja(540,640,430,'te amo   ',0,q);if(q>0)corazon(540+128*q,646,.62*q)}else{burbuja(650,590,300,'¿hola?',1,pop(27.72,t,.26));burbuja(620,730,360,'¿estás ahí?',1,pop(28.08,t,.26));const q=pop(28.46,t,.24);if(q>0)G(700,832,0,q,()=>{c.font=MON(50,900);c.textAlign='center';c.fillStyle='#ffd34f';c.fillText('✓✓ visto',0,12)})}}
function jefa(t,y,o={}){busto(545,y,1.5,{ella:1,ro:'#f3f4ff',ro2:'#d9dcf2',resp:osc(t,.25),...o})}
function e12(t){const L=[29.3,29.62,29.92,30.2,30.5,30.8],z=ss(29.3,30.0,t);CAM(540,lp(1090,760,z),lp(1.45,.96,z),0,()=>{labo(t,{sinMesa:1});jefa(t,250,{mx:lp(-.7,-.9,ss(30.2,30.4,t)),my:-.35,cejas:-.5,boca:.1,ab:t>30.3&&t<30.42?.1:.72});
    // el frasco de corazones, bien cerrado, en su mano
    G(250,360,-.08+.02*osc(t,.4),1,()=>{RR(-84,-100,168,210,34,'rgba(255,255,255,.35)','#fff',8);c.save();c.beginPath();c.roundRect(-78,-60,156,164,28);c.clip();for(let i=0;i<20;i++)corazon(-58+(i%4)*38+(Math.floor(i/4)%2)*12,86-Math.floor(i/4)*36,.38,{rot:az(i,4)-.5});c.restore();RR(-94,-128,188,44,14,'#ffd34f')});for(let i=0;i<4;i++)RR(318,300+i*38,58,34,17,'#f6bf98');mesa(t);
    G(540,925,0,.86,()=>{c.translate(-540,-925);tuCaja(t,L,{k:.04},{sudor:(t*1.4)%1,cejas:.9,boca:-.6,my:-.3},{mx:-.8,my:-.6,boca:.1});frente()})})}
function e13(t){const L=[31.1,31.38,31.66],am=t>32.6;CAM(lp(560,610,ss(S13,CORTE,t)),lp(860,945,ss(31.2,32.4,t)),lp(.96,1.16,ss(31.2,33.2,t)),0,()=>{labo(t,{sinMesa:1});jefa(t,190,{mx:.7,my:.8,cejas:-.3,boca:.5,rot:.05});
    mesa(t);// suelta uno solo
    const g=kf(t,[[31.4,0],[31.86,1,'o'],[32.1,1],[32.5,0]]);const hx=lp(925,896,g),hy=lp(640,196,g);T(`M960,700 Q${lp(990,1090,g)},${lp(680,380,g)} ${hx},${hy}`,'#f3f4ff',66);O(hx-6,hy,34,32,'#f6bf98');if(t<31.98)corazon(hx-6,hy+34,.6);else if(t<32.12)corazon(890,232+90*Math.pow((t-31.98)/.14,2),.6);
    tuCaja(t,L,{k:.04,lamp:1},{tipo:am?'amor':'',boca:am?1.1:-.5,cejas:am?-.5:.8,mx:.8,my:t>32.0&&!am?.5:-.1,manoD:t>32.05?[lp(92,84,ss(32.05,32.4,t)),lp(-206,-246,ss(32.05,32.4,t))]:[lp(92,140,pica(t,L,.12,.2)),lp(-206,-254,pica(t,L,.12,.2))]},{mx:.7,my:.6,boca:.6});
    cae(t,32.1,706,1030,cor1,1.0);if(am){corazon(706,1030,.72*pop(32.6,t,.2)*(1+.08*osc(t,2)));for(let i=0;i<5;i++){const k=clamp((t-32.6-i*.06)/.7);if(k>0&&k<1)corazon(604+(i-2)*90,820-190*k,.42*Math.sin(k*3.1),{rot:.3*(i-2)*k})}}frente()})}
const ESC=[[0,S1,e1],[S1,S2,e2],[S2,S3,e3],[S3,S4,e4],[S4,S5,e5],[S5,S6,e6],[S6,S7,e7],[S7,S8,e8],[S8,S9,e8b],[S9,S10,e9],[S10,S11,e10],[S11,S12,e11],[S12,S13,e12],[S13,CORTE,e13]];
function negro(t){c.fillStyle='#000';c.fillRect(0,0,W,H);const k=Math.exp(-(t-CORTE)*10);if(k>.02){c.globalAlpha=k;luz(790,1010,230,'255,70,110',.9);G(780,1012,0,.5,()=>F(COR,'#ff6d8f'));c.globalAlpha=1}}
const RAP=[[0,2.4],[4.95,5.8],[6,8],[8.1,9.7],[10.3,12.4],[16.9,19.9],[21.2,21.6],[21.9,23.2],[25,25.4],[32,32.7]];
const BARR=[[S1,1],[S2,1],[S3,1],[S4,1],[S11,1]];
