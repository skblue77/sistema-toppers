// LAS HORMIGAS. SUB y FR (tiempos de la voz) vienen de voz_hormigas.js
const H1='#9c3a2e',H2='#6f241f',H3='#d0634a';
// ---------- hormiga de lado (mira a la derecha, las patas en y=0) ----------
function hormiga(x,y,s,{paso=0,rot=0,mx=.5,my=0,tipo='',ab=1,triste=0,boca=0,ant=0,t=0,ciega=.5,panza=0,fant=0,sudor=0,dir=1}={}){
  const a=fant?'#eaf2ff':H1,b=fant?'#c9d8f5':H2,d=fant?'#fff':H3;G(x,y,rot,[s*dir,s*(panza?-1:1)],()=>{if(panza)c.translate(0,panza*150);
    const pata=(i,j)=>{const f=paso+i*2.1+(j?Math.PI:0),q=panza?.35*Math.sin(t*9+i*2+j):Math.sin(f),hx=-14+i*20,fx=hx+(i-1)*46+q*20,l=panza?20:Math.max(0,Math.cos(f))*20;T(`M${hx},-62 L${lp(hx,fx,.55)},${-100-l*.4} L${fx},${-2-l}`,j?b:a,10)};
    for(let i=0;i<3;i++)pata(i,1);
    const bo=panza?0:Math.abs(Math.sin(paso))*4;G(0,-bo,0,1,()=>{
      G(-96,-82,-.16+.03*Math.sin(paso*2),1,()=>{c.save();c.beginPath();c.ellipse(0,0,70,50,0,0,TAU);c.clip();O(0,0,70,50,a);for(const q of[-34,-4,26])T(`M${q},-56 Q${q+16},0 ${q},56`,b,9);O(-6,-24,44,13,'rgba(255,220,190,.35)');O(0,46,76,22,'rgba(50,10,30,.25)');c.restore()});
      O(-34,-64,13,15,b);O(2,-70,42,29,a);O(4,-82,27,10,'rgba(255,220,190,.3)');
      const an=(j)=>{const w=osc(t,1.7,j*.4)*7,x0=78+j*14,y0=-134,kx=lp(x0+26,x0+40,ant)+w*.4,ky=lp(-196,-168,ant)+w,ex=lp(x0+72,x0+66,ant)+w,ey=lp(-206,-58,ant)+w*1.4;T(`M${x0},${y0} L${kx},${ky} L${ex},${ey}`,j?a:b,7.5);O(ex,ey,6,6,j?a:b)};an(0);
      O(76,-100,49,46,a);O(70,-128,28,11,'rgba(255,220,190,.35)');O(80,-74,38,16,'rgba(50,10,30,.18)');an(1);
      const m=.25*boca+.06*osc(t,2);G(112,-74,.2+m,1,()=>F('M-4,-8 C16,-10 28,0 26,16 C16,8 6,8 -4,8Z',d));G(112,-70,.5-m,1,()=>F('M-4,-6 C14,-2 20,10 14,22 C8,14 2,10 -6,8Z',b));
      ojos(68,-108,20,{mx,my,tipo,ab,triste,t,lid:b,lid2:a});if(ciega&&!tipo){O(68,-108,20.5,20.5,`rgba(214,226,255,${ciega})`);O(99,-105.6,20.5,20.5,`rgba(214,226,255,${ciega})`)}
      if(sudor)for(let i=0;i<3;i++){const k=(t*1.4+i/3)%1;G(48-40*k,-150-20*Math.sin(k*3)+40*k,-.4,.7,()=>F('M0,-16 C10,-1 11,11 0,12 C-11,11 -10,-1 0,-16Z','#a9e2ff'),{a:sudor*(1-k)})}});
    for(let i=0;i<3;i++)pata(i,0)})}
// ---------- hormiga desde arriba: se dibuja una vez y se repite ----------
const _HA={};
function chapaH(col=H1,col2=H2,luzz=H3){const k=col;if(_HA[k])return _HA[k];const L=[];for(let f=0;f<12;f++){const cv=new OffscreenCanvas(240,200),a=c;c=cv.getContext('2d');c.translate(120,100);c.scale(1.3,1.3);const p=f/12*TAU;
    for(let i=0;i<3;i++)for(const g of[-1,1]){const q=Math.sin(p+i*Math.PI+(g>0?Math.PI:0)),hx=6-i*9,fx=hx+(1-i)*22+q*9;T(`M${hx},${g*5} L${lp(hx,fx,.6)},${g*24} L${fx},${g*40}`,col2,4.6)}
    T('M44,-5 L58,-18 L78,-14 M44,5 L58,18 L78,14',col2,3.6);O(-38,0,28,19,col);T('M-46,-15 Q-40,0 -46,15 M-32,-17 Q-26,0 -32,17',col2,4);O(-42,-7,14,4,'rgba(255,220,190,.35)');O(-7,0,6,6,col2);O(6,0,16,11,col);O(34,0,17,16,col);O(30,-6,8,3.4,'rgba(255,220,190,.4)');F('M48,-7 Q60,-4 55,1 Q50,-1 47,-1Z M48,7 Q60,4 55,-1 Q50,1 47,1Z',luzz);O(42,-9,3.4,3.4,'#fff');O(42,9,3.4,3.4,'#fff');c=a;L.push(cv)}return _HA[k]=L}
const deArriba=(x,y,rot,s,paso,ch=chapaH())=>{const f=((Math.floor(paso/TAU*12)%12)+12)%12;c.save();c.translate(x,y);c.rotate(rot);c.scale(s/1.3,s/1.3);c.drawImage(ch[f],-120,-100);c.restore()};
// anillos de hormigas; v = pixeles por segundo; muertas: cuantas se quedan quietas
function anillos(cx,cy,R,t,{v=170,s=.62,paso=62,sal=null,ch,gira=1,ap=1}={}){R.forEach((r,j)=>{const n=Math.round(TAU*r/paso);for(let i=0;i<n;i++){const a=(i+.35*az(i,j+3))/n*TAU+gira*t*v/r+j*.7,q=r*ap+7*Math.sin(i*2.3+t*1.3+j);if(sal&&sal(i,j,n))continue;deArriba(cx+Math.cos(a)*q,cy+Math.sin(a)*q,a+gira*Math.PI/2+.10*Math.sin(t*3+i),s*(.92+.16*az(i,j)),t*v*.13+i*1.7,ch)}})}
const surco=(cx,cy,r0,r1,col='rgba(110,50,30,.28)')=>{c.beginPath();c.arc(cx,cy,r1,0,TAU);c.arc(cx,cy,r0,0,TAU,true);c.fillStyle=col;c.fill()};
// ---------- hojas y selva ----------
function hojaG(x,y,rot,s,a,b,t=0,p=0){G(x,y,rot+.025*osc(t,.22,p),s,()=>{F('M0,0 C50,-104 210,-132 340,0 C210,132 50,104 0,0Z',a);F('M0,0 C50,-104 210,-132 340,0Z',b);T('M-40,0 L320,0','rgba(255,255,255,.22)',7);for(let i=1;i<6;i++)T(`M${i*50},0 L${i*50+44},${-66+i*4} M${i*50},0 L${i*50+44},${66-i*4}`,'rgba(255,255,255,.13)',5)})}
function helecho(x,y,rot,s,a,t,p=0){G(x,y,rot+.03*osc(t,.25,p),s,()=>{T('M0,0 Q120,-60 300,-30',a,10);for(let i=1;i<11;i++){const k=i/11,X=lp(0,300,k),Y=-60*4*k*(1-k)*.9-30*k,l=90*Math.sin(Math.PI*Math.min(1,k*.85+.12));for(const g of[-1,1])G(X,Y,g*1.1-.1,1,()=>F(`M0,0 Q${l*.5},-16 ${l},0 Q${l*.5},16 0,0Z`,a))}})}
function suelo(t,{n=0,hojas=1}={}){c.fillStyle=rad(540,860,1250,[[0,'#f3c274'],[.45,'#dd9a50'],[1,'#a95f33']]);c.fillRect(-W,-H,W*3,H*3);for(let i=0;i<150;i++){const x=-300+az(i,3)*1680,y=-300+az(i,4)*2520,r=5+13*az(i,5);O(x+3,y+4,r,r*.72,'rgba(90,40,30,.22)');O(x,y,r,r*.72,['#c98a52','#e8b877','#b77544','#f1cd94'][i%4])}
  for(let i=0;i<26;i++){const x=-200+az(i,13)*1480,y=-200+az(i,14)*2320,d=Math.hypot(x-540,y-860);if(d<590)continue;hojaG(x,y,az(i,15)*6,.26+.2*az(i,16),['#b8682f','#8f9a3c','#c9823a','#6f8f3c'][i%4],'rgba(255,255,255,.12)')}
  if(hojas)hojasB(t);
  if(n>0){c.fillStyle=`rgba(16,18,74,${.74*n})`;c.fillRect(-W,-H,W*3,H*3)}else haces(1000,-300,9,2500,.12,t,7,'255,246,200',1.1,2.5)}
function hojasB(t,n=0){{const v=[['#1f8a5b','#2ba56d'],['#17724f','#218a60'],['#2f9f55','#43b768']];[[-60,140,.35,1.5,0],[-90,430,-.25,1.2,1],[1150,60,2.75,1.5,2],[1170,380,3.3,1.25,0],[-80,1560,-.5,1.6,1],[-40,1860,-.35,1.7,2],[1170,1500,3.75,1.55,2],[1130,1840,3.5,1.75,0],[300,2010,-1.4,1.3,0],[760,2030,-1.75,1.35,1],[250,-90,1.3,1.2,2],[830,-110,1.8,1.25,1]].forEach(([x,y,r,s,k],i)=>{hojaG(x+12,y+18,r,s,'rgba(60,20,30,.20)','rgba(0,0,0,0)',t,i*.17);hojaG(x,y,r,s,v[k][0],v[k][1],t,i*.17);if(n>0){c.save();c.globalAlpha=.70*n;hojaG(x,y,r,s,'#10124a','rgba(0,0,0,0)',t,i*.17);c.restore()}})}}
function selva(t,cam=0,{sep=0,noche=0,mor=0}={}){const g=mor?[[0,'#150f3d'],[.45,'#3b2275'],[.8,'#8a4596'],[1,'#d67a9a']]:[[0,'#06343a'],[.42,'#14705a'],[.8,'#6fc173'],[1,'#d7ec94']];c.fillStyle=grad(0,-250,0,1250,g);c.fillRect(-W,-H,W*3,H*3);
  if(mor)estrellas(90,19,t,700,.9);luz(620,820,760,mor?'255,170,210':'235,255,170',.42);
  for(let i=0;i<9;i++){const x=((i*230-cam*.12)%2070+2070)%2070-500,w=60+50*az(i,21);c.fillStyle=mor?'#2a1a5c':'#0f5a4c';c.fillRect(x,-400,w,1700)}
  for(let i=0;i<9;i++){const x=((i*310-cam*.35)%2790+2790)%2790-850,w=90+70*az(i,22);c.fillStyle=mor?'#1f1249':'#0a4540';c.beginPath();c.moveTo(x,-400);c.lineTo(x+w,-400);c.lineTo(x+w,1010);c.quadraticCurveTo(x+w,1140,x+w+90,1190);c.lineTo(x-90,1190);c.quadraticCurveTo(x,1140,x,1010);c.fill()}
  for(let i=0;i<14;i++){const x=((i*210-cam*.5)%2940+2940)%2940-900;hojaG(x,1190,-1.57+(az(i,24)-.5)*1.3,.7+.5*az(i,25),mor?'#35205f':'#1a7a55',mor?'#40286f':'#23905f',t,az(i,26))}
  haces(900,-200,9,1900,.13,t,8,mor?'255,190,230':'245,255,190',1.2,2.6);
  c.fillStyle=mor?grad(0,1180,0,1950,[[0,'#7a4a86'],[.25,'#56336f'],[1,'#2a1850']]):grad(0,1180,0,1950,[[0,'#e8ab5c'],[.2,'#c47f43'],[1,'#7a4030']]);c.fillRect(-W,1180,W*3,1500);c.fillStyle=mor?'rgba(255,200,230,.22)':'rgba(255,236,170,.45)';c.fillRect(-W,1180,W*3,12);
  for(let i=0;i<70;i++){const y=1215+Math.pow(az(i,31),1.2)*700,x=((az(i,32)*2400-cam*(1+(y-1180)/900))%2400+2400)%2400-600,r=8+20*az(i,33)*(y-900)/600;O(x+4,y+5,r*1.25,r*.6,'rgba(50,16,30,.22)');O(x,y,r*1.25,r*.6,mor?['#8d5c98','#6b4384','#a873a8'][i%3]:['#d99a55','#b06a3c','#f0c27a'][i%3])}
  for(let i=0;i<7;i++){const y=1560+az(i,41)*330,x=((i*390-cam*1.7)%2730+2730)%2730-800;if(i%3==0)G(x,y,0,1.3,()=>{for(const[a,s]of[[0,1],[52,.7],[-40,.55]])G(a,0,0,s,()=>{RR(-13,-70,26,74,12,'#fff3dc');F('M-62,-62 C-60,-130 60,-130 62,-62 C40,-48 -40,-48 -62,-62Z',mor?'#b05bd0':'#e5383b');O(-24,-88,10,7,'#fff');O(14,-96,8,6,'#fff');O(32,-74,7,5,'#fff')})});else hojaG(x,y,-.4+az(i,42),.55+.3*az(i,43),mor?'#7a4fa0':['#8f9a3c','#c9823a'][i%2],'rgba(255,255,255,.14)')}}
function marco(t,mor=0){const k=mor?[['#2a1a62','#38247a'],['#1f1350','#2c1c66']]:[['#14704c','#1e8a5e'],['#0f5a42','#187552']];[[-110,1960,-1.05,1.7,0],[60,2060,-1.35,1.5,1],[1190,1960,-2.1,1.7,0],[1010,2060,-1.75,1.5,1],[-130,60,.6,1.35,1],[1210,40,2.5,1.35,0]].forEach(([x,y,r,s,q],i)=>hojaG(x,y,r,s,k[q][0],k[q][1],t,i*.2))}
const VIO='255,110,190';
// el rastro de olor: cinta rosada que ondea sobre el suelo
function olor(x0,x1,y,t,a=1){if(a<=0)return;c.save();for(let j=0;j<3;j++){c.beginPath();for(let x=x0;x<=x1;x+=20)c.lineTo(x,y-14*j+9*Math.sin(x*.014-t*4+j*1.4));c.strokeStyle=`rgba(${VIO},${a*(.55-.13*j)})`;c.lineWidth=22-5*j;c.lineCap='round';c.stroke()}c.restore();for(let i=0;i<26;i++){const k=(t*.55+az(i,51))%1,x=lp(x0,x1,az(i,52));c.globalAlpha=a*Math.sin(k*3.1)*.9;O(x+14*Math.sin(t*2+i),y-20-90*k,4+5*az(i,53),4+5*az(i,53),i%2?'#ff8fd0':'#ffd0ec')}c.globalAlpha=1}
// ---------- 1. gancho ----------
const S1=3.56,S2=4.66,S3=7.04,S4=10.08,S5=15.06,S6=17.42,S7=19.2,S8=22.42,S9=23.5,S10=27.1,S11=29.9,S12=31.74,CX=540,CY=860,AN=[262,322,382,442,502,562,622];
function e1(t){const u=ss(0,1.5,t),z=lp(1.75,1.0,sal(li(-.25,1.3,t)))*lp(1,1.12,ss(2.4,3.56,t)),k=ss(2.72,2.98,t);CAM(CX,lp(CY,900,ss(1,3,t)),z,.10*Math.sin(t*.5)-.05,()=>{suelo(t,{hojas:0});surco(CX,CY,222,650);anillos(CX,CY,AN,t,{v:250});hojasB(t);
    hormiga(lp(520,540,k),lp(940,915,k)+(t<2.72?0:0),1.35,{t,paso:t<2.72?t*7*(1-.6*ss(1.8,2.7,t)):0,rot:t<2.72?.04*Math.sin(t*7):0,tipo:k>.5?'x':'',ab:t<2.72?lp(1,.45,ss(1.4,2.5,t)):1,panza:k>.5?1:0,sudor:t<2.7?1:0,boca:-1,ciega:.35,ant:.4,triste:ss(1.4,2,t)*.6});
    if(t>2.72&&t<3.0)for(let i=0;i<7;i++){const q=(t-2.72)/.28;O(540+Math.cos(i*.9)*(90+130*q),930+30*Math.sin(i*2),26*(1-q),20*(1-q),'rgba(255,232,190,.8)')}
    if(t>2.95){const q=t-2.95;c.save();c.globalAlpha=.85*ss(0,.2,q);hormiga(560+26*Math.sin(q*5),830-190*q,1.0,{t,fant:1,ab:.2,ciega:0,ant:0,paso:1});c.beginPath();c.ellipse(636+26*Math.sin(q*5),650-190*q,42,12,0,0,TAU);T2('#ffe14f',9);c.restore()}});
  pastilla('¿SABÍAS QUE…?',290,pop(-.12,t,.35))}
// ---------- 2. casi no ven ----------
// fondo desenfocado: se dibuja a un sexto del tamano, se desenfoca ahi y se amplia (rapido)
let _bo=null;function borroso(f,t){if(!_bo){_bo=[0,1].map(()=>new OffscreenCanvas(216,360));}const a=c,[p,q]=_bo.map(v=>v.getContext('2d'));c=p;c.setTransform(1/6,0,0,1/6,18,20);f();c=a;q.filter='blur(3px)';q.drawImage(_bo[0],0,0);c.imageSmoothingQuality='high';c.drawImage(_bo[1],-108,-120,1296,2160)}
function e2(t){const u=t-S1;CAM(540,960,lp(1.08,1.0,ss(S1,S2,t)),0,()=>{borroso(()=>selva(t,t*260),t);c.fillStyle='rgba(235,240,255,.20)';c.fillRect(-W,-H,W*3,H*3);hormiga(330,1560,4.3,{t,mx:.9*Math.sin(t*4.4),my:.3*Math.sin(t*3),ab:t>4.2&&t<4.32?.1:.86,ciega:.72,ant:.15+.25*osc(t,.9),paso:.6});});
  if(t>3.9){const k=pop(3.9,t,.25);G(800,560,.1*osc(t,1.2),k*1.0,()=>{c.font=MON(170,900);c.textAlign='center';c.lineWidth=20;c.strokeStyle='#17122b';c.strokeText('?',0,50);c.fillStyle='#ffe14f';c.fillText('?',0,50)})}}
// ---------- 3. siguen el olor de la de adelante ----------
function fila(t,cam,xs,s,y,o={}){xs.forEach((x,i)=>hormiga(x-cam,y,s,{t:t+i*.3,paso:t*9.5+i*1.3,ant:.85+.15*osc(t,1.3,i*.3),ciega:.6,mx:.5,ab:.85,...o}))}
function e3(t){const cam=(t-S2)*330,z=lp(1.5,1.0,ss(S2,5.5,t));CAM(lp(700,540,ss(S2,5.5,t)),lp(1080,985,ss(S2,5.5,t)),z,0,()=>{selva(t,cam*1);const a=ss(5.2,5.6,t);olor(-200,1300,1206,t,.35+.65*a);fila(t,0,[-190,140,470,800,1130],.92,1212);
    // el olor sale de la panza de cada una y llega a la antena de la siguiente
    for(const x of[140,470,800,1130])for(let i=0;i<4;i++){const k=(t*1.25+i/4)%1,X=lp(x-160,x-212,k),Y=1140+36*k-34*Math.sin(k*3.1);c.globalAlpha=a*Math.sin(k*3.1);corazon(X,Y,0);O(X,Y,13-5*k,13-5*k,'#ff7fc6');c.globalAlpha=1}marco(t)});
  pastilla('RASTRO DE OLOR',290,pop(5.6,t,.3)*(1-ss(6.85,7.0,t)),'#b3247c')}
// ---------- 4. pierden el camino ----------
const RC=250,YC=850,PEG=YC+RC;
const sLid=t=>kf(t,[[S3,330],[7.62,540,'o'],[8.3,556],[8.7,760],[9.35,1660,'l'],[10.1,2700,'l']]);
const camino=s=>{if(s<540)return[s,PEG,0];const f=(s-540)/RC;return[540+RC*Math.sin(f),YC+RC*Math.cos(f),-f]};
function e4(t){const L=sLid(t),cae=li(7.3,7.62,t),z=lp(1.02,1.12,ss(S3,S4,t));CAM(540,lp(960,900,ss(S3,S4,t)),z,.03*osc(t,.2),()=>{suelo(t);
    c.save();c.lineCap='round';const p=.75+.25*osc(t,1.3);c.strokeStyle=`rgba(${VIO},.30)`;c.lineWidth=66;const ruta=()=>{c.beginPath();c.moveTo(-600,PEG);c.lineTo(Math.min(L,540),PEG);if(L>540)c.arc(540,YC,RC,Math.PI/2,Math.PI/2-Math.min(TAU,(L-540)/RC),true);c.stroke()};ruta();c.lineWidth=26;c.strokeStyle=`rgba(${VIO},${.5*p})`;ruta();const v=1-ss(7.55,7.9,t);if(v>0){c.globalAlpha=v;c.lineWidth=66;c.strokeStyle=`rgba(${VIO},.30)`;c.beginPath();c.moveTo(540,PEG);c.lineTo(1700,PEG);c.stroke();c.lineWidth=26;c.strokeStyle=`rgba(${VIO},.5)`;c.stroke();c.globalAlpha=1}c.restore();
    for(let i=0;i<30;i++){const s=L-i*82;if(s<-250)break;const[x,y,r]=camino(s);const lost=i==0&&t>7.6&&t<8.35;deArriba(x,y+4*Math.sin(i*2+t*2),r+(lost?.5*Math.sin((t-7.6)*11):.07*Math.sin(t*4+i)),.98,s*.09+i,i==0?chapaH('#e0532f','#8d2418','#ffb27a'):chapaH())}
    // la hoja que cae y tapa el rastro
    const y=lp(-500,PEG-10,cae*cae),q=1-cae;G(890+120*Math.sin(cae*5)*q,y,0,1,()=>{hojaG(-150+18,20,.12+q*2,1.05,'rgba(60,20,30,.25)','rgba(0,0,0,0)');hojaG(-150,0,.12+q*2,1.05,'#e2662f','#f08a45')});if(t>7.62&&t<8.0){const k=(t-7.62)/.38;for(let i=0;i<9;i++){const a=i/9*TAU;O(890+Math.cos(a)*(120+140*k),PEG+Math.sin(a)*(60+90*k),20*(1-k),16*(1-k),'rgba(255,232,190,.8)')}}
    const k=pop(7.72,t,.22)*(1-ss(8.35,8.5,t));if(k>0)G(560,PEG-120,.12*osc(t,2),k,()=>{c.font=MON(130,900);c.textAlign='center';c.lineWidth=18;c.strokeStyle='#17122b';c.strokeText('?',0,0);c.fillStyle='#ffe14f';c.fillText('?',0,0)});
    if(t>9.35){const q=pop(9.42,t,.3);c.save();c.globalAlpha=q*(.7+.3*osc(t,2));c.beginPath();c.arc(540,YC,RC-92,0,TAU);c.setLineDash([34,24]);c.lineDashOffset=t*160;T2('#d8324a',14);c.restore()}})}
// ---------- 5. 365 metros ----------
function explorador(x,y,s,t,o={}){chibi(x,y,s,{ro:'#d2a765',ro2:'#a97f45',pant:'#8a6a3c',...o});G(x,y-(376+4)*s,0,s*.72,()=>{F('M-118,-70 C-112,-196 112,-196 118,-70Z','#f2e2b8');F('M-118,-70 C-112,-196 -30,-190 -20,-172 C-70,-150 -84,-110 -84,-70Z','rgba(120,80,30,.16)');RR(-122,-92,244,26,8,'#8a5a34');RR(-172,-74,344,30,15,'#e6d09a');RR(-14,-186,28,16,8,'#e6d09a');F('M-40,68 C-30,50 -8,52 0,62 C8,52 30,50 40,68 C24,80 8,74 0,70 C-8,74 -24,80 -40,68Z','#5a3a22')})}
const ELX=440,ELY=118,ELC=1040;
function e5(t){const an=Math.round(kf(entero(t),[[10.24,2026],[11.05,1921,'o']])),k=li(12.45,14.25,t),kn=li(12.45,14.25,entero(t)),m=Math.round(365*(1-Math.pow(1-kn,1.6)));const pulgar=t>14.3;CAM(540,lp(960,945,ss(S4,S5,t)),lp(1.0,1.08,ss(S4,S5,t)),0,()=>{selva(t*.7,120);
    // sombra del camino y las hormigas alrededor
    c.beginPath();c.ellipse(540,ELC+190,ELX+34,ELY+22,0,0,TAU);c.ellipse(540,ELC+190,ELX-34,ELY-22,0,0,TAU,true);c.fillStyle='rgba(90,40,30,.28)';c.fill();
    const fin=k*TAU,dib=(y0,y1)=>{c.save();c.beginPath();c.rect(-300,y0,1700,y1-y0);c.clip();const n=34;for(let i=0;i<n;i++){const a=-(i/n*TAU+t*.35);c.save();c.translate(540+Math.cos(a)*ELX,ELC+190+Math.sin(a)*ELY);c.scale(1,.55);deArriba(0,0,Math.atan2(-Math.cos(a)*ELY/.55,Math.sin(a)*ELX),.86,t*22+i*1.7);c.restore()}
      if(k>0){c.beginPath();c.ellipse(540,ELC+172,ELX+62,ELY+34,0,-Math.PI/2,-Math.PI/2+fin);c.strokeStyle='#b8860b';c.lineWidth=30;c.lineCap='butt';c.stroke();c.strokeStyle='#ffd34f';c.lineWidth=23;c.stroke();c.setLineDash([4,18]);c.strokeStyle='#5a3a10';c.lineWidth=15;c.stroke();c.setLineDash([])}c.restore()};
    dib(-400,ELC+190);
    const a=-Math.PI/2+fin;explorador(540,ELC+205,1.05,t,{mx:k>0&&k<1?Math.cos(a)*.9:.1,my:.5,cejas:-.3,boca:pulgar?1:.3,manoD:k>0?[lp(96,128,Math.max(0,Math.cos(a))),-168+34*Math.sin(a)]:[98,-206],manoI:k>0?[lp(-96,-128,Math.max(0,-Math.cos(a))),-168+34*Math.sin(a)]:[-92,-130],ab:t>11.8&&t<11.9?.1:1,resp:osc(t,.3),rot:.05*Math.cos(a)*(k>0&&k<1?1:0)});
    if(k<=0||t<12.3){G(540+98*1.05,ELC+205-206*1.05,.3,.9,()=>{T('M0,30 L20,92','#8a5a34',18);O(0,-20,52,52,'#8a5a34');O(0,-20,42,42,'#cfefff');O(-12,-34,12,9,'#fff')})}
    dib(ELC+190,2200);marco(t)});
  if(t<12.4)numero(String(an),'',"#ffd34f",470,pop(10.2,t,.3)*(1-ss(12.15,12.35,t)),1);else numero(String(m),'METROS','#ffd34f',400,pop(12.5,t,.3)*(1-ss(14.9,15.05,t)),1+(k>=1?.06*Math.exp(-(t-14.25)*6):0))}
// ---------- 6. dos horas y media por vuelta ----------
function e6(t){const k=kf(t,[[15.2,0],[17.15,1,'l']]),z=lp(1.02,1.1,ss(S5,S6,t));CAM(540,930,z,0,()=>{suelo(t);const y=900;surco(540,y,318,412);anillos(540,y,[366],t,{v:190,s:.8,paso:84});
    O(552,y+16,286,286,'rgba(60,20,30,.28)');O(540,y,284,284,'#d63a50');O(540,y,254,254,'#fffaf0');for(let i=0;i<60;i++)G(540,y,i*TAU/60,1,()=>T(`M0,-238 L0,${i%5?-226:-208}`,'#17122b',i%5?4:9,'butt'));
    c.beginPath();c.moveTo(540,y);c.arc(540,y,200,-Math.PI/2,-Math.PI/2+TAU*Math.min(1,k*2.5%1.0001));c.closePath();c.fillStyle='rgba(255,211,79,.45)';c.fill();
    G(540,y,k*2.5/12*TAU,1,()=>T('M0,24 L0,-120','#17122b',20));G(540,y,k*2.5*TAU,1,()=>T('M0,34 L0,-186','#d8324a',13));O(540,y,19,19,'#17122b');O(540,y,8,8,'#ffd34f');
    // una marcada da exactamente una vuelta
    const a=-Math.PI/2+k*TAU;c.beginPath();c.arc(540,y,366,-Math.PI/2,a);T2('rgba(255,84,40,.55)',26);deArriba(540+Math.cos(a)*366,y+Math.sin(a)*366,a+Math.PI/2,1.5,t*30,chapaH('#ff6a35','#a32c17','#ffd9a0'))});
  numero('2 h 30','MINUTOS POR VUELTA','#fff6c9',330,pop(15.3,t,.3)*(1-ss(17.2,17.36,t)),1)}
// ---------- 7. toda la noche ----------
function e7(t){const n=ss(S6,17.9,t);CAM(CX,lp(900,880,ss(S6,S7,t)),lp(1.18,1.0,ss(S6,S7,t)),lp(-.05,.06,ss(S6,S7,t)),()=>{suelo(t,{n:.55+.45*n,hojas:0});surco(CX,CY,222,650,'rgba(10,8,50,.35)');anillos(CX,CY,AN,t,{v:150,sal:(i,j)=>az(i,j+60)<.10,ch:chapaH('#5a2a4a','#33163a','#a05a80')});
    AN.forEach((r,j)=>{for(let i=0;i<4+j;i++){const a=(i*9+.35*az(i*9,j+3))/Math.round(TAU*r/62)*TAU+t*150/r+j*.7,x=CX+Math.cos(a)*(r+34),y=CY+Math.sin(a)*(r+34);luz(x,y,105,'255,206,110',.75*n);RR(x-7,y-10,14,20,5,'#fff3c0')}});hojasB(t,.55+.45*n);
    for(let i=0;i<9;i++){const a=az(i,71)*TAU,r=60+150*az(i,72);c.save();c.globalAlpha=.9;deArriba(CX+Math.cos(a)*r,CY+Math.sin(a)*r,az(i,73)*6,.62,0,chapaH('#4a2a50','#2a1538','#7a5080'));c.restore()}
    O(CX,CY-20,0,0,'#fff');for(let i=0;i<16;i++){const q=(t*.25+az(i,81))%1,x=az(i,82)*1200-60+40*Math.sin(t+i),y=300+az(i,83)*1300;luz(x,y,40,'190,255,140',.8*Math.max(0,osc(t,.6,az(i,84))))}});
  // la luna cruza el cielo
  const k=li(S6,S7,t),mx=lp(120,960,k),my=430-210*Math.sin(k*Math.PI);luz(mx,my,330,'214,226,255',.5*n);O(mx,my,70,70,'#f4f1dc');O(mx-20,my-14,15,15,'rgba(190,186,170,.55)');O(mx+20,my+16,20,20,'rgba(190,186,170,.45)')}
// ---------- 8. todas creen que van avanzando ----------
function e8(t){const cam=(t-S7)*330,m=pop(21.12,t,.34);CAM(540,lp(960,975,ss(S7,S8,t)),lp(1.0,1.07,ss(S7,S8,t)),0,()=>{selva(t,cam);fila(t,0,[-60,1120],1.0,1208,{ab:.7});hormiga(500,1222,1.9,{t,paso:t*9.5,ant:.5,ciega:.3,mx:.8,my:-.2,boca:.4,ab:t>20.2&&t<20.3?.1:1,sudor:.9});marco(t)});
  const k=pop(19.9,t,.3)*(1-ss(21.02,21.14,t));if(k>0){nube(600,520,1.75,k,()=>{T('M-84,34 L56,-26','#1fa35b',12);T('M30,-34 L58,-27 L46,0','#1fa35b',12);G(84,-30,0,.8,()=>{T('M0,20 L0,-46','#8a5a34',7);F('M3,-46 L46,-32 L3,-16Z','#d8324a')});G(-78,26,0,.5,()=>deArriba(0,0,-.4,1.1,t*20))});O(560,745,24*k,24*k,'#fffaf0');O(580,800,14*k,14*k,'#fffaf0')}
  const b=pop(19.5,t,.28)*(1-ss(21.02,21.14,t));if(b>0)G(540,290,0,b,()=>{RR(-330,-52,660,104,52,'#0a0e24');RR(-306,-30,440,60,30,'#28305c');RR(-306,-30,440*lp(.90,.985,li(19.5,20.4,t)),60,30,'#2fc873');c.font=MON(50,900);c.fillStyle='#fff';c.textAlign='right';c.fillText(lp(90,99,li(19.5,20.4,entero(t)))|0,248,18);c.textAlign='left';c.fillText('%',254,18)});
  // el mapa de verdad
  if(m>0)G(540,520,0,m,()=>{c.shadowColor='rgba(10,6,30,.4)';c.shadowBlur=26;O(0,0,268,268,'#fffaf0');c.shadowColor='transparent';c.save();c.beginPath();c.arc(0,0,250,0,TAU);c.clip();c.scale(.62,.62);c.translate(-540,-860);suelo(t,{hojas:0});surco(540,860,200,340);anillos(540,860,[230,292],t,{v:220,s:.72,paso:70});c.restore();const a=t*2.2-1;c.save();c.beginPath();c.arc(0,0,164,a-2.2,a);T2('rgba(216,50,74,.55)',14);c.restore();const x=Math.cos(a)*164,y=Math.sin(a)*164;O(x,y,26,26,'#fff');O(x,y,19,19,'#d8324a')})}
// ---------- 9. tu tambien ----------
const andando=(t,o={})=>({paso:t*9.5,anda:1,mx:.35,my:.75,boca:.25,cejas:.15,manoD:[104,-226],manoI:[-70,-140],...o});
function tel(x,y,s,rot=0){G(x,y,rot,s,()=>{luz(0,-10,170,'150,200,255',.55);RR(-24,-46,48,88,11,'#0b0d24','#3a4170',5);RR(-17,-36,34,66,5,'#a9d4ff')})}
function e9(t){const p=kf(t,[[S8,0],[22.95,1,'o'],[23.5,1.05]]);CAM(lp(-260,540,p),975,lp(1.0,1.1,ss(22.8,23.5,t)),0,()=>{selva(t,(t-S8)*330,{mor:1});fila(t,0,[-760,-430,-100,240,1010,1330],1.05,1212,{ab:.6});chibi(610,1222,1.3,andando(t,{sorpresa:0,ab:t>23.1&&t<23.2?.1:1}));tel(610+112*1.3,1222-250*1.3,1.15,-.12);marco(t,1)})}
// ---------- 10 y 11. el planeta que da vueltas ----------
const PLY=1640,PLR=560;
function planeta(t,g,est,o={}){const{noche=.5}=o;c.save();c.translate(540,PLY);luz(0,0,PLR*1.55,'255,150,200',.30);O(0,0,PLR,PLR,'#6a3c8e');c.save();c.beginPath();c.arc(0,0,PLR,0,TAU);c.clip();O(0,60,PLR*1.0,PLR*1.0,'#56307c');c.rotate(g);for(let i=0;i<22;i++){const a=az(i,91)*TAU,r=PLR*(.25+.66*Math.sqrt(az(i,92)));O(Math.cos(a)*r,Math.sin(a)*r,26+46*az(i,93),22+40*az(i,93),i%2?'rgba(255,190,230,.13)':'rgba(30,12,70,.22)')}for(let i=1;i<6;i++){c.beginPath();c.arc(0,0,PLR-i*74,0,TAU);c.setLineDash([30+6*i,26]);T2(`rgba(255,190,235,${.34-.05*i})`,11)}c.setLineDash([]);c.restore();c.beginPath();c.arc(0,0,PLR-9,0,TAU);T2('#b06ac0',18);
    c.save();c.rotate(g);for(let i=0;i<60;i++){const a=i/60*TAU;G(Math.sin(a)*(PLR-4),-Math.cos(a)*(PLR-4),a,1,()=>{if(i%3)T(`M0,4 l${(az(i,95)-.5)*16},${-14-18*az(i,96)} M9,4 l${(az(i,97)-.5)*16},${-10-16*az(i,98)}`,'#b06ac0',6);else{c.globalAlpha=.55;RR(-24,-2,16,9,4,'#3a1f63');RR(4,6,16,9,4,'#3a1f63');c.globalAlpha=1}})}
      est.forEach(([a,f])=>G(Math.sin(a)*PLR,-Math.cos(a)*PLR,a,1,f));c.restore();c.restore()}
const pared=(f,h=300)=>()=>{T(`M0,6 L0,${-h}`,'#4a2a6e',20);G(0,-h,0,1,f)};
const estChat=pared(()=>{RR(-150,-190,300,210,36,'#fffaf0');RR(-124,-164,170,54,24,'#e6e8f4');RR(-24,-96,148,54,24,'#5a8dff');O(-100,-137,7,7,'#9aa3c0');O(-78,-137,7,7,'#9aa3c0');O(-56,-137,7,7,'#9aa3c0');c.font=MON(34,900);c.fillStyle='#fff';c.textAlign='center';c.fillText('hola',50,-58)});
const estFotos=pared(()=>{G(-46,-70,-.10,1,()=>{RR(-104,-120,208,236,10,'#fff');c.save();c.beginPath();c.rect(-88,-104,176,170);c.clip();c.fillStyle='#ffb0a0';c.fillRect(-88,-104,176,170);busto(-34,12,.52,{mx:.4,boca:1});busto(44,16,.50,{ella:1,mx:-.4,boca:1});c.restore();corazon(0,92,.34)});G(86,-90,.16,1,()=>{RR(-74,-88,148,170,9,'#fff');c.save();c.beginPath();c.rect(-62,-76,124,122);c.clip();c.fillStyle='#ffd9a8';c.fillRect(-62,-76,124,122);busto(0,10,.46,{ella:1,boca:1});c.restore()})});
const estPelea=t=>pared(()=>{corazon(0,-80,2.1,{roto:.8,gris:.35});for(const g of[-1,1]){G(g*150,-150,g*.2+.08*osc(t,5,g*.2),1,()=>{F('M14,-62 L-34,10 L-4,10 L-18,66 L36,-14 L4,-14 L26,-62Z','#ffd34f')})}});
const giroP=t=>kf(t,[[S9,.62],[24.44,-.02,'s'],[24.62,-.10],[25.24,-1.98,'s'],[25.5,-2.10],[26.5,-4.10,'s'],[26.75,-4.18],[27.1,-4.9,'i']]);
const cieloP=(t,h=0)=>{c.fillStyle=grad(0,-200,0,1500,[[0,'#120d3a'],[.5,'#3a2272'],[1,'#c0609a']]);c.fillRect(-W,-H,W*3,H*3);estrellas(150,27,t,1300,1);haces(540,1000,12,1500,.07,t,6,'255,190,230')};
function e10(t){const g=giroP(t),v=Math.abs(giroP(t+.02)-giroP(t-.02))/.04,pe=ss(26.1,26.5,t);CAM(540,960,lp(1.0,1.06,ss(S9,S10,t)),0,()=>{cieloP(t);planeta(t,g,[[.30,estChat],[2.32,estFotos],[4.42,estPelea(t)]]);
    chibi(500,PLY-PLR+6,1.12,andando(t,{paso:-g*9,anda:clamp(v*1.4),my:.1,mx:.7,boca:lp(.6,-.8,pe),cejas:lp(-.1,1,pe),manoD:[98,-130]}))});
  ['CHAT','FOTOS','PELEA'].forEach((s,i)=>{const a=[24.3,25.08,26.36][i],b=[24.95,25.95,26.95][i];pastilla(s,300,pop(a,t,.22)*(1-ss(b-.1,b,t)),['#2f66d0','#d0673a','#c9263f'][i])})}
const cartel=n=>pared(()=>{const v=[0,.45,.95][n];c.save();c.rotate([-.03,.10,-.24][n]);RR(-190,-120,380,130,18,['#2fc873','#8fb27a','#8d8a86'][n],'#fff',n==2?5:9);c.font=MON(52,900);c.textAlign='center';c.fillStyle=['#fff','#f1f1e6','#d6d3cf'][n];c.fillText('ESTA VEZ SÍ',0,-38);if(n>0)T('M-60,-118 L-34,-76 L-52,-50 L-20,-6','rgba(40,30,50,.55)',5);if(n>1){T('M90,-118 L70,-70 L104,-40 L88,8','rgba(40,30,50,.6)',6);T('M-188,-10 C-150,-60 -190,-90 -150,-126 M-120,8 C-130,-20 -96,-30 -104,-60','#3f8a4a',9)}c.restore()},230);
function e11(t){const T0=[27.72,28.55,29.3],i=t<28.14?0:t<28.93?1:2,g=-(t-T0[i])*2.5,d=(t-S10)/(S11-S10);CAM(540,lp(960,930,d),lp(1.06,1.16,d),0,()=>{cieloP(t);const o=.5+.5*Math.cos((t-27.72)/.80*TAU);if(o>.5)luz(540,600,900,'255,220,150',.35*(o-.5)*2);planeta(t,g,[[.42,cartel(i)],[-1.05,estChat],[1.95,estFotos],[3.2,estPelea(t)]]);
    chibi(480,PLY-PLR+6,1.12,andando(t,{paso:t*14,my:-.15,mx:.8,boca:1.0-.35*i,cejas:-.4+.25*i,tipo:i==0&&t>27.5?'amor':'',manoD:[98,-130],sudor:i>0?(t*1.3)%1:0}))});
  numero((i+1)+'ª','VEZ','#ffd34f',330,pop(27.3,t,.3),1+.10*Math.exp(-Math.max(0,t-[27.3,28.14,28.93][i])*9))}
// ---------- 12. no estas avanzando con ella ----------
function e12(t){const k=ss(S11,30.6,t),g=-(t-S11)*3.1,d=ss(30.1,30.5,t);CAM(540,960,lp(1.12,1.0,k),0,()=>{cieloP(t);
    c.save();const z=lp(1,.52,k);c.translate(lp(0,-80,k),lp(0,640,k));c.scale(z,z);planeta(t,g,[[.6,cartel(2)],[2.1,estChat],[3.7,estFotos],[5.2,estPelea(t)]]);chibi(520,PLY-PLR+6,1.12,andando(t,{paso:t*15,my:-.5,mx:.8,boca:-.3,cejas:.7,manoD:[126,-300],sudor:(t*1.4)%1}));c.restore();
    // ella, en su propio mundo
    const y=lp(-500,0,k);G(800,700+y,0,1,()=>{luz(0,0,380,'255,190,160',.4);O(0,120,190,190,'#e2577a');O(0,146,184,176,'#c9425e');O(-60,70,34,26,'rgba(255,255,255,.14)');O(70,170,44,36,'rgba(80,10,50,.18)');chibi(0,-62,.92,{ella:1,mx:.7,my:-.2,boca:.15,ab:t>30.9&&t<31?.1:1,manoD:[92,-196]});tel(92,-262,.9,.1)});
    if(d>0){const a=[338,1010],b=[628,800];c.save();c.globalAlpha=d;c.setLineDash([26,20]);T(`M${a[0]},${a[1]} L${lp(a[0],b[0],d)},${lp(a[1],b[1],d)}`,'#ffd34f',10);c.setLineDash([]);c.restore()}});
  const p=pop(30.45,t,.28);if(p>0)G(330,560,-.03,p,()=>{RR(-222,-92,444,184,34,'#0a0e24','#ffd34f',7);c.textAlign='center';c.font=MON(38);c.fillStyle='#ffd34f';c.fillText('DISTANCIA',0,-34);c.font=MON(76,900);c.fillStyle='#fff';c.fillText('IGUAL',0,48)})}
// ---------- 13. otra vuelta ----------
function e13(t){const u=t-S12,a=-Math.PI/2+u*2.6,z=lp(1.45,.98,sal(li(S12,32.6,t)));CAM(CX,CY,z,.08*u,()=>{suelo(t,{n:.55,hojas:0});c.fillStyle='rgba(120,30,110,.20)';c.fillRect(-W,-H,W*3,H*3);surco(CX,CY,300,650,'rgba(20,8,50,.35)');anillos(CX,CY,AN.slice(1).map(r=>r+30),t,{v:260,ch:chapaH('#8a3350','#4d1a3a','#d0708a')});hojasB(t,.6);
    luz(CX,CY,420,'150,200,255',.55);G(CX,CY,-.08*u,1,()=>{RR(-86,-150,172,300,30,'#0b0d24','#4a5290',9);c.save();c.beginPath();c.roundRect(-72,-136,144,272,20);c.clip();c.fillStyle='#ff9fb8';c.fillRect(-72,-136,144,272);busto(0,-10,.62,{ella:1,mx:Math.cos(a)*.8,my:Math.sin(a)*.6,boca:.5});c.restore()});
    c.beginPath();c.arc(CX,CY,262,0,TAU);T2('rgba(255,140,190,.45)',16);for(let i=1;i<9;i++){const q=a-i*.14;c.globalAlpha=.5*(1-i/9);O(CX+Math.cos(q)*262,CY+Math.sin(q)*262,9,9,'#ffd0e4')}c.globalAlpha=1;
    G(CX+Math.cos(a)*258,CY+Math.sin(a)*258,a+Math.PI/2,1,()=>chibi(0,0,.44,andando(t,{paso:t*15,my:.7,mx:-.1,boca:-.5,cejas:.9})))});
  const n=Math.round(kf(entero(t),[[32.2,3],[33.1,99,'i']]));numero(n>=99?'+99':String(n),'VUELTAS','#ffd34f',330,pop(31.95,t,.28),1+.04*Math.max(0,osc(t,6)));
  const r=kf(t,[[32.95,1250],[33.3,120,'i']]);if(t>32.95){c.save();c.beginPath();c.rect(0,0,W,H);c.arc(CX,960,r,0,TAU,true);c.fillStyle='#000';c.fill();c.restore()}}
function negro(t){c.fillStyle='#000';c.fillRect(0,0,W,H);const k=1-li(CORTE,CORTE+.16,t);if(k>0)O(540,960,110*k,110*k,'#ff9fb8')}
const ESC=[[0,S1,e1],[S1,S2,e2],[S2,S3,e3],[S3,S4,e4],[S4,S5,e5],[S5,S6,e6],[S6,S7,e7],[S7,S8,e8],[S8,S9,e9],[S9,S10,e10],[S10,S11,e11],[S11,S12,e12],[S12,CORTE,e13]];
const RAP=[[0,.9],[7.2,7.8],[22.42,23],[23.5,27.1],[31.74,32.3],[32.9,33.3]];
const BARR=[[S3,1],[S4,1],[S5,1],[S7,1]];
