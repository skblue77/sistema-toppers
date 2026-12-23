// LA POLILLA. Todos los tiempos estan en segundos del video y salen de la voz (audio/palabras).
const FIN=45.667,CORTE=33.3,CLIP=33.85,AMOR=34.86;
const SUB=[[.2,.84,'*¿Sabías que*'],[.84,1.48,'las *polillas*'],[1.48,2.42,'*no aman* la luz?'],[2.5,3.46,'Unos *científicos*'],[3.46,4.26,'las grabaron en'],[4.26,5.22,'*cámara súper lenta,*'],[5.3,6.34,'y descubrieron'],[6.34,7.12,'algo *triste.*'],[7.2,8.8,'Durante *millones* de años,'],[8.8,9.68,'lo más *brillante*'],[9.68,10.24,'de la noche'],[10.24,11.02,'fue el *cielo.*'],[11.1,11.98,'Por eso vuelan'],[11.98,13.18,'dándole la *espalda*'],[13.18,13.84,'a la luz:'],[13.9,14.62,'así saben'],[14.62,15.68,'dónde es *arriba.*'],[15.75,16.71,'Hasta que aparece'],[16.71,17.28,'un *foco.*'],[17.35,18.23,'Lo *confunden*'],[18.23,18.74,'con el *cielo…*'],[18.8,19.44,'y se quedan'],[19.44,20.32,'dando *vueltas,*'],[20.32,21.36,'*sin poder* salir.'],[21.45,22.25,'No es *amor.*'],[22.25,22.95,'Es que están'],[22.95,23.88,'*perdidas.*'],[23.95,24.91,'Igual que *tú,*'],[24.91,25.48,'con *ella.*'],[25.55,27.05,'No la amabas *tanto.*'],[27.15,28.88,'Estabas a *oscuras,*'],[28.95,29.83,'ella *brilló*'],[29.83,31.18,'un *poquito…*'],[31.25,32.21,'y creíste que'],[32.21,33.3,'era *tu cielo.*']].map(([a,b,txt])=>({a,b,txt}));
const BX=540,BY=790,RO=286;      // el foco y el radio de las vueltas: la misma imagen en el dato y en el giro
const entero=t=>Math.round(t*30)/30;   // el cuadro exacto: los numeros y las letras no se desenfocan
// ---------- el jardin ----------
function jardin(t,{luzF=0,est=1,cx=540,calor=0,tierra=1}={}){
  c.fillStyle=grad(0,-300,0,1340,[[0,'#0d0a33'],[.42,'#231a63'],[.78,'#4a3390'],[1,'#7a4a9c']]);c.fillRect(-W,-H,W*3,H*2.6);
  G(0,0,0,1,()=>{c.save();c.globalCompositeOperation='screen';c.globalAlpha=.34;c.translate(560,430);c.rotate(-.55);c.scale(1,.24);c.fillStyle=rad(0,0,1100,[[0,'rgba(150,120,255,.8)'],[.5,'rgba(110,84,210,.35)'],[1,'rgba(80,60,170,0)']]);c.fillRect(-1200,-1200,2400,2400);c.restore()});
  if(est>0)estrellas(120,1,t,1150,est);
  loma(1130,46,.6,'#33246f',(cx-540)*.3);loma(1210,34,2.1,'#271b58',(cx-540)*.55);
  c.fillStyle=grad(0,1290,0,1980,[[0,'#246a62'],[.35,'#1d5454'],[1,'#143a42']]);loma2(1296);
  if(tierra){rayas(1330,2000,46,31,'rgba(8,30,40,.42)')}
  if(luzF>0){c.save();c.beginPath();c.rect(-W,1290,W*3,900);c.clip();G(BX,1360,0,[1,.30],()=>luz(0,0,820,'255,206,120',.62*luzF));c.restore()}
}
function loma2(y){c.beginPath();c.moveTo(-W,H*1.6);for(let x=-W;x<=2*W;x+=40)c.lineTo(x,y+12*Math.sin(x*.006));c.lineTo(2*W,H*1.6);c.closePath();c.fill()}
function matas(t){mata(40,1330,1.35,t,['#36b277','#25875c'],.1);mata(1052,1326,1.2,t,['#36b277','#25875c'],.6);mata(152,1350,.72,t,['#2b9464','#1f7350'],.3);mata(962,1348,.66,t,['#2b9464','#1f7350'],.8)}
// polvo de luz alrededor del foco
function polvo(x,y,r,n,t,a,s=9){for(let i=0;i<n;i++){const q=az(i,s)*TAU+t*(.1+.2*az(i,s+1)),d=r*(.25+.75*az(i,s+2));c.globalAlpha=a*(.3+.5*az(i,s+3))*(.6+.4*osc(t,.5,az(i,s+4)));O(x+Math.cos(q)*d,y+Math.sin(q)*d*.9+30*osc(t,.07,az(i,s+5)),2.2+2.6*az(i,s+6),2.2+2.6*az(i,s+6),'#ffe9b0')}c.globalAlpha=1}
// fase de aleteo continua (vueltas de ala) a partir de una velocidad por tramos
const aleteo=(t,p)=>{let f=0,d=1/120;for(let z=p[0][0];z<t;z+=d)f+=kf(z,p)*d;return f};
// chispa de golpe
function chispa(x,y,t,t0,s=1,col='#fff3c4'){const k=(t-t0)/.3;if(k<0||k>1)return;for(let i=0;i<9;i++){const a=i/9*TAU+.3,r0=(30+90*sal(k))*s,r1=(48+120*sal(k))*s;c.globalAlpha=1-k;T(`M${x+Math.cos(a)*r0},${y+Math.sin(a)*r0} L${x+Math.cos(a)*r1},${y+Math.sin(a)*r1}`,col,8*s*(1-k)+1)}c.globalAlpha=1}
// ---------- 1. ¿Sabias que las polillas no aman la luz? ----------
const TOC=[.36,.98];
function e1(t){
  const px=kf(t,[[0,238],[TOC[0],372,'i'],[.62,250,'o'],[TOC[1],372,'i'],[1.3,262,'o'],[2.4,276]]),py=kf(t,[[0,960],[TOC[0],822,'i'],[.62,920,'o'],[TOC[1],818,'i'],[1.3,950,'o'],[2.4,985]])+10*osc(t,1.3);
  const no=1.52,g=Math.max(0,...TOC.map(z=>t>z?Math.exp(-(t-z)*7):0)),bal=TOC.reduce((s,z)=>s+(t>z?.05*Math.exp(-(t-z)*2.2)*Math.sin((t-z)*11):0),0);
  CAM(lp(540,506,ss(0,2.4,t))+g*9*osc(t,16),lp(960,930,ss(0,2.4,t)),lp(1.04,1.15,ss(0,2.4,t)),0,()=>{
    jardin(t,{luzF:1,est:.8});haces(BX,BY,14,1150,.10,t,5);foco(BX,BY,1.28,1-.25*g*(osc(t,20)>0?1:0),t,{bal});polvo(BX,BY,420,40,t,.9);
    const am=t<no;polilla(px,py,kf(t,[[0,-.5],[TOC[0],-.2],[.62,-.55],[TOC[1],-.2],[1.35,-.1],[2.4,-.02]]),1.12,{fase:aleteo(t,[[0,7.4],[3,7.4]]),t,tipo:am?'amor':'',esp:1,mx:t<1.85?.7:.1,my:t<1.85?-.4:.35,ab:t>1.98&&t<2.08?.1:1,boca:am?.9:-.5,sombra:am});
    TOC.forEach(z=>chispa(424,812,t,z,1.05));
    // el corazon que se rompe
    const ro=ss(no,no+.22,t);corazon(px-20,py-330+130*ent((t-no-.3)/.7),1.35*pop(-.2,t,.3)*(1+.08*osc(t,1.7)*(1-ro)),{roto:ro*1.15,gris:ro,a:1-ss(2.05,2.35,t)});
    chispa(px-20,py-330,t,no,1.2,'#ffb3bf');matas(t)});
  pastilla('¿SABÍAS QUE…?',290,pop(-.12,t,.35))}
// ---------- 2. Unos cientificos ----------
function cientifico(x,y,s,mir,canas,t,p=0){G(x,y+4*osc(t,.5,p),0,s,()=>{F('M-78,300 L-78,92 C-78,36 -40,20 0,20 C40,20 78,36 78,92 L78,300Z','#f3f4ff');F('M30,300 L30,30 C58,36 78,52 78,92 L78,300Z','#d9dcf2');T('M0,40 L0,300','#cfd3ec',5);F('M-24,24 L0,66 L24,24Z','#5aa0d8');RR(-18,-10,36,44,14,'#e0a57e');O(0,-54,60,62,'#f4c39c');
  F(canas?'M-62,-56 C-70,-128 -30,-140 2,-138 C40,-138 70,-118 62,-54 C52,-80 30,-92 0,-92 C-30,-92 -52,-80 -62,-56Z':'M-62,-50 C-72,-130 -20,-146 14,-140 C52,-136 72,-106 62,-50 C54,-78 44,-86 16,-88 C-10,-78 -40,-84 -62,-50Z',canas?'#c9c7d6':'#4b2e22');
  for(const i of[-1,1]){O(i*25,-50,21,21,'#fff');O(i*25+mir[0]*8,-50+mir[1]*8,8.5,8.5,'#17122b');c.beginPath();c.arc(i*25,-50,23,0,TAU);T2('#2a2340',5.5)}T('M-3,-50 L3,-50','#2a2340',6);T(canas?'M-14,-12 q14,8 28,0':'M-12,-12 L12,-12','#9a4f3a',5);if(canas)F('M-26,-20 q26,-20 52,0 q-26,-4 -52,0Z','#c9c7d6')})}
function camara2(x,y,s,t){G(x,y,0,s,()=>{T('M0,40 L-86,330 M0,40 L86,330 M0,40 L0,330','#2a2350',15);RR(-150,20,300,26,10,'#3a3170');for(const i of[-1,1])G(i*86,0,0,1,()=>{RR(-74,-62,148,92,18,'#f7b52c','#b97a10',7);RR(-74,-62,148,20,[18,18,0,0],'rgba(255,255,255,.28)');O(0,-14,40,40,'#17203f');O(0,-14,30,30,'#33599a');O(0,-14,18,18,'#14264f');O(-11,-25,8,6,'#d8ecff');O(58,-46,8,8,osc(t,1.6)>0?'#ff3b46':'#8d2230')})})}
function e2(t){const u=t-2.32,mx=kf(t,[[2.3,-140],[3.4,560,'l'],[4.1,990,'l']]),my=560+90*Math.sin(t*4.2),z=ent((t-3.55)/.52);
  CAM(lp(kf(t,[[2.32,500],[3.6,560]]),718,z),lp(940,956,z),lp(1.04,1.12,ss(2.32,3.6,t))*Math.pow(17,z),0,()=>{
    c.fillStyle=grad(0,0,0,1300,[[0,'#07203f'],[.5,'#0e4568'],[1,'#2b7f8e']]);c.fillRect(-W,-H,W*3,H*2.6);estrellas(90,4,t,760,.85);O(850,360,74,74,'#fdf0c0');luz(850,360,330,'255,240,190',.35);
    F('M-200,1200 L330,640 C360,618 410,618 440,640 L1000,1200Z','#134a63');F('M330,640 C360,618 410,618 440,640 L486,686 C450,700 440,672 410,690 C380,706 350,672 296,676Z','#2c6a80');for(let i=0;i<4;i++){const k=((t*.25+i/4)%1);c.globalAlpha=.35*(1-k);O(388+70*k,616-150*k,26+50*k,20+36*k,'#cfe6ee')}c.globalAlpha=1;
    loma(1080,40,1.2,'#0f4f56');for(const [x,s,a] of[[80,1.1,.05],[1010,1.25,-.06],[930,.8,.04]]){G(x,1230,a+.012*osc(t,.3,x),s,()=>{T('M0,0 C10,-160 -8,-300 6,-440','#0a3540',24);for(let i=0;i<7;i++)G(6,-440,-2.7+i*.76+.03*osc(t,.4,i*.2),1,()=>F('M0,0 C60,-34 150,-30 210,40 C140,6 70,10 0,0Z',i%2?'#1d7a62':'#176a58'))})}
    c.fillStyle='#17635a';loma2(1240);rayas(1290,2000,40,8,'rgba(5,35,40,.4)');
    const mir=[clamp((mx-400)/380,-1,1),-.55];cientifico(268,1000,1.25,mir,0,t);cientifico(470,1010,1.2,[clamp((mx-560)/380,-1,1),-.55],1,t,.4);
    camara2(790,985,1.18,t);for(let i=0;i<13;i++){const x=-40+i*98,h=70+46*az(i,95);O(x,1378-h*.2,86,h,i%2?'#1c7a5f':'#23906c');O(x-20,1360-h*.45,34,h*.34,'rgba(255,255,255,.07)')}mata(20,1310,1.1,t,['#2f9f69','#237d56'],.2);mata(1060,1310,.95,t,['#2f9f69','#237d56'],.7);
    polilla(mx,my,-.12+.2*Math.cos(t*4.2),.62,{fase:aleteo(t,[[2,7.6],[5,7.6]]),t,mx:.6,boca:.6})});
  pastilla('COSTA RICA',290,pop(2.4,t,.3)*(1-ss(3.55,3.75,t)))}
// ---------- 3. camara lenta: algo triste ----------
function e3(t){const u=t-4.05,z=kf(t,[[4.05,1],[5.3,1.1,'l'],[6.3,1.2],[6.62,1.92,'o'],[7.0,1.98,'l']]),tr=ss(6.32,6.62,t);
  CAM(lp(540,618,(z-1)/.98),lp(960,872,(z-1)/.98),z,0,()=>{jardin(t*.3,{luzF:.35,est:.5});haces(980,250,12,1500,.13,t*.3,2);luz(980,250,900,'255,214,130',.6);matas(t*.3);
    polilla(508+14*osc(t,.25),936+12*osc(t,.3),-.08,2.25,{fase:aleteo(t,[[4,6],[4.35,.62,'o'],[9,.45]]),t:t*.35,mx:lp(.75,.05,tr),my:lp(-.55,.2,tr),triste:tr,boca:lp(.5,-1,tr),ab:t>5.55&&t<5.75?ss(.06,.1,Math.abs(t-5.65))*1:1});
    if(tr>0){const k=ss(6.62,7.1,t);G(735,888+44*k*k,0,1,()=>F('M0,-20 C12,-2 13,14 0,16 C-13,14 -12,-2 0,-20Z','rgba(150,214,255,.95)'),{a:tr})}
  });
  // visor
  const v=1-ss(6.3,6.55,t);c.save();c.globalAlpha=v;[[110,400,1,1],[970,400,-1,1],[110,1290,1,-1],[970,1290,-1,-1]].forEach(([x,y,a,b])=>T(`M${x+110*a},${y} L${x},${y} L${x},${y+110*b}`,'#fff',11,'butt'));O(178,478,15,15,osc(t,1.4)>-.2?'#ff3b46':'rgba(255,59,70,.2)');c.font=MON(44);c.fillStyle='#fff';c.fillText('REC',208,494);
  c.textAlign='right';c.fillText('0:0'+(1+(u/4|0))+'.'+String(Math.floor(entero(u)*24)%100).padStart(2,'0'),902,494);c.restore();
  pastilla('CÁMARA LENTA',290,pop(4.3,t,.3)*v);c.fillStyle=`rgba(255,255,255,${.95*(1-li(4.05,4.2,t))})`;if(t<4.2)c.fillRect(0,0,W,H)}
// ---------- 4. millones de años ----------
const SAURO='M0,0 C-10,-60 20,-110 90,-120 C150,-130 180,-120 214,-160 C246,-204 250,-280 300,-300 C330,-310 360,-296 372,-282 C366,-268 340,-268 322,-262 C300,-240 300,-160 262,-104 C244,-78 236,-60 236,0 L200,0 L196,-46 L150,-44 L148,0 L112,0 L104,-40 L64,-36 L60,0 L26,0 L18,-50 C-30,-40 -90,-6 -160,4 C-110,-40 -60,-80 0,-84Z',
 REX='M0,0 L26,-70 C-20,-80 -80,-60 -150,-70 C-90,-100 -20,-130 40,-140 C70,-200 90,-240 150,-250 C200,-254 214,-226 208,-206 L150,-196 L196,-184 C180,-170 150,-170 132,-160 C126,-120 116,-90 92,-70 L104,-30 L98,0 L124,8 L74,8 L70,-40 L52,-50 L30,0 L52,8Z',
 MAMUT='M0,0 L4,-90 C-10,-160 40,-200 100,-200 C130,-240 190,-246 214,-206 C240,-170 230,-110 250,-60 C258,-36 280,-34 284,-50 C290,-16 246,-6 232,-40 C224,-70 214,-90 200,-96 C196,-60 190,-50 186,0 L146,0 L142,-60 L84,-56 L80,0 L40,0 L34,-50 L38,0Z';
function e4(t){const u=t-6.98,k=ss(7.35,10.0,t),an=Math.round(kf(entero(t),[[7.35,150],[8.3,72,'l'],[8.85,5,'l'],[9.6,1,'l'],[9.8,0,'l']])),sc=kf(t,[[6.9,-60,'l'],[8.15,330,'l'],[8.85,1330],[9.5,1640,'l'],[10.2,2560],[10.9,2800,'l']]),br=ss(8.8,9.4,t);
  CAM(540,960+lp(26,-18,ss(7,10.85,t)),lp(1.04,1.1,ss(6.98,10.85,t)),.012*osc(t,.16),()=>{
    c.fillStyle=grad(0,-100,0,1300,[[0,'#07092c'],[.4,'#1a1a5e'],[.75,'#34418f'],[1,'#5a6fb5']]);c.fillRect(-W,-H,W*3,H*2.6);
    c.save();c.globalCompositeOperation='screen';c.globalAlpha=.30+.40*br;c.translate(470,620);c.rotate(-.62);c.scale(1,.2);c.fillStyle=rad(0,0,1200,[[0,'rgba(190,190,255,.95)'],[.4,'rgba(130,130,240,.45)'],[1,'rgba(80,80,190,0)']]);c.fillRect(-1200,-1200,2400,2400);c.restore();
    estrellas(210,12,t,1120,.8+.2*br,-sc*.03);
    haces(800,690,12,1400,.05+.09*br,t,8,'210,225,255');luz(800,690,460+120*br,'214,226,255',.42+.38*br);O(800,690,96,96,'#f4f1dc');O(770,668,19,19,'rgba(190,186,170,.55)');O(826,716,27,27,'rgba(190,186,170,.45)');O(816,644,11,11,'rgba(190,186,170,.5)');
    for(let i=0;i<5;i++){const q=(t*.9+i/5)%1,x=az(i+Math.floor(t*.9+i/5)*7,40)*W,y=az(i+Math.floor(t*.9+i/5)*7,41)*900+120,s=br*30*Math.sin(q*Math.PI);if(s>1)T(`M${x-s},${y} L${x+s},${y} M${x},${y-s} L${x},${y+s}`,'#fff',5)}
    loma(1130,60,3.3,'#2b3a86',sc*.35);
    const o='#151a4d',X=q=>q-sc;
    // volcan, dinosaurios, mamut, pinos, casa
    G(X(260)+sc*.35,1210,0,1.25,()=>{F('M-300,40 L-60,-300 L50,-300 L300,40Z','#212c70');F('M-60,-300 L50,-300 L74,-262 C40,-240 20,-280 -4,-250 C-30,-226 -60,-262 -84,-264Z','#ff7a45');luz(-5,-310,200,'255,120,60',.7)});
    G(X(560)+20*(t-7),1262,0,1.5+.01*osc(t,.8),()=>{F(SAURO,o);O(330,-284,5,5,'#cfd8ff')});G(X(40)+60*(t-7),1262-10*Math.abs(osc(t,1.6)),.02*osc(t,1.6),1.35,()=>{F(REX,o);O(170,-226,6,6,'#ffd34f')});G(X(1650),1264,0,1.12,()=>{F(MAMUT,o);T('M252,-120 C290,-110 312,-70 296,-36','#e9e6d8',9)});G(X(2000),1264,0,.8,()=>{F(MAMUT,o);T('M252,-120 C290,-110 312,-70 296,-36','#e9e6d8',9)});
    for(let i=0;i<9;i++){const x=X(2380+i*118),s=.8+.5*az(i,60);G(x,1270,0,s,()=>{F('M-12,0 L12,0 L12,-40 L-12,-40Z',o);F('M-82,-34 L82,-34 L36,-112 L60,-112 L22,-186 L40,-186 L0,-270 L-40,-186 L-22,-186 L-60,-112 L-36,-112Z',o)})}
    for(let i=0;i<7;i++){const x=X(-120+i*210+az(i,71)*90);if(i<7)G(x,1275,0,.9+.5*az(i,70),()=>{for(let q=0;q<7;q++)G(0,0,-2.75+q*.41,1,()=>F('M0,0 C40,-30 110,-30 150,10 C100,-6 50,2 0,0Z','#1c2563'))})}
    c.fillStyle='#1c2d62';loma2(1262);rayas(1300,2000,40,14,'rgba(6,10,40,.45)');
    polilla(380+16*osc(t,.6),830+20*osc(t,.9),-.10+.05*osc(t,.9,.2),1.12,{fase:aleteo(t,[[6,7.2],[12,7.2]]),t,mx:.6,my:-.2,boca:.5,lomo:.55+.45*br})});
  numero(an==0?'HOY':String(an),an==0?'':an==1?'MILLÓN DE AÑOS ATRÁS':'MILLONES DE AÑOS ATRÁS','#ffd34f',400,pop(7.2,t,.3)*(1-ss(10.62,10.82,t)),1+(k>0&&k<1?.03*osc(t,9):0))}
// ---------- 5-7. una sola toma: el cielo, cae el foco y las vueltas ----------
const T5=10.85,CAE=16.12,PREND=16.72,ORB=17.0;
const giro=t=>{let a=0,d=1/120;for(let z=ORB;z<t;z+=d)a+=kf(z,[[ORB,.05],[17.6,.34],[18.8,.46],[19.5,1.25],[20.3,1.45],[21.3,1.55]])*d;return a}; // vueltas dadas
function anillo(k,a=1,col='#ffe28a'){if(k<=0)return;const n=44;for(let i=0;i<n*Math.min(1,k);i++){const q=Math.PI/2-i/n*TAU;c.globalAlpha=a*.85;O(BX+Math.cos(q)*RO,BY+Math.sin(q)*RO,6,6,col)}c.globalAlpha=1}
function e5(t){
  const on=t<PREND?0:(t<PREND+.05?.9:t<PREND+.11?.25:1),cie=1-.86*ss(PREND,PREND+.5,t),by=lp(-900,0,rebote((t-CAE)/.55)),rf=t>13.55?kf(t,[[13.55,0],[13.86,1.25,'o'],[14.35,1.05],[14.78,-.12,'o'],[14.98,.04],[15.2,0]]):0;
  const v=giro(t),q0=Math.PI/2-v*TAU,ko=ss(ORB,ORB+.5,t);
  // de volar bajo el cielo a dar vueltas
  const x0=kf(t,[[T5,430],[13.5,520],[16.1,520],[16.4,560],[17,540]])+12*osc(t,.6),y0=kf(t,[[T5,1010],[12,960],[13.5,930],[16.1,960],[16.45,1070,'o'],[17,BY+RO+10]])+16*osc(t,.8);
  const ti=t>20.3?.5+.5*osc(t,.9):0,R=RO+kf(t,[[20.3,0],[20.62,95,'o'],[20.84,0,'i'],[21.0,70,'o'],[21.2,0,'i']]);
  const x=lp(x0,BX+Math.cos(q0)*R,ko),y=lp(y0,BY+Math.sin(q0)*R,ko),rot=lp(rf,q0-Math.PI/2+v*TAU*0,ko);
  const zc=kf(t,[[T5,1.34],[13.4,1.42],[15.4,1.36],[16.4,1.04],[18.6,1.06],[20.2,1.1],[21.2,1.16]]),yc=kf(t,[[T5,930],[15.4,890],[16.4,900],[18.6,880],[21.2,862]]),xc=kf(t,[[T5,480],[13.5,530],[21.2,540]]);
  CAM(xc,yc,zc,.015*osc(t,.13),()=>{
    jardin(t,{luzF:on,est:cie});
    if(t<17.4){const a=.30*(1-ss(PREND-.2,PREND+.5,t))*(1+.5*ss(11.9,12.3,t)*(1-ss(13.3,13.8,t)));haces(540,-900,17,2500,a,t,21,'205,220,255',.62,Math.PI-.62)}
    if(t>CAE-.05){if(on)haces(BX,BY,14,1150,.10*on,t,5);foco(BX,BY+by,1.28,on,t,{bal:t>CAE+.5?.045*Math.exp(-(t-CAE-.5)*1.6)*Math.sin((t-CAE)*8):0});if(on)polvo(BX,BY,460,46,t,.9*ss(PREND,17.2,t))}
    if(t>PREND&&t<PREND+.4)luz(BX,BY,1500,'255,240,200',1-(t-PREND)/.4);
    if(ko>0)anillo(v*1.02,ko);
    // otras polillas atrapadas
    [[19.35,.60,1.9,.9,.42],[19.7,1.36,.6,-.6,.40],[20.05,1.52,3.0,.55,.36],[20.3,.70,4.6,-1.15,.32]].forEach(([a,r,p,w,s],i)=>{const k=ss(a,a+.5,t);if(k>0){const g=p+(t-a)*w*TAU*.8,rr=RO*r+(1-k)*900,dir=w<0?1:-1;polilla(BX+Math.cos(g)*rr,BY+Math.sin(g)*rr,dir<0?g-Math.PI/2+(w>0?0:0):g-Math.PI/2,s,{esp:w>0?-1:1,fase:aleteo(t,[[a,7+i*.4],[30,7+i*.4]]),t,mx:.5,boca:-.2})}});
    // lineas del cielo al lomo
    const li2=ss(12.0,12.35,t)*(1-ss(13.35,13.6,t));if(li2>0)for(let i=0;i<4;i++){c.globalAlpha=li2;c.setLineDash([26,20]);c.lineDashOffset=-t*170;T(`M${x-96+i*52},${y-560} L${x-96+i*52},${y-190}`,'#dbe8ff',8);c.setLineDash([]);c.globalAlpha=1}
    const su=t>PREND&&t<17.35;polilla(x,y,rot,1.12*lp(1,.86,ko),{fase:aleteo(t,[[10,7.4],[13.5,7.4],[13.9,13],[14.8,8],[30,8]]),t,tipo:su?'susto':'',mx:t>13.5&&t<14.8?-.5:.5,my:su?-.9:ko?-.5:-.1,boca:t>13.55&&t<14.7?-.9:su?-.3:t>19.6?-.8:.6,lomo:Math.max(li2,.35*(1-ko)),ab:t>17.3&&t<17.4?.1:1});
    if(t>13.5&&t<14.5)for(let i=0;i<5;i++){const k=(t-13.5-i*.05)/.55;if(k>0&&k<1){c.globalAlpha=Math.sin(k*Math.PI);T(`M${-100+1300*k-160},${780+i*62} q80,-26 160,0`,'#dfeaff',7);c.globalAlpha=1}}
    // el letrero ARRIBA va pegado al lomo: apunta a lo que ella cree que es el cielo
    const kl=t<17?pop(14.72,t,.34)*(1-ss(16.14,16.32,t)):pop(17.24,t,.32),d=lp(210,150,ko),ax=x+Math.sin(rot)*d,ay=y-Math.cos(rot)*d;if(t>14.7&&t<19.0){const f=1-ss(18.72,18.98,t);letrero('ARRIBA',lp(ax,ax,ko),ay,ko<.5?rot*.9:rot,kl*f*lp(1,.72,ko))}
    if(t>17.28&&t<18.95){}
    matas(t)});
  if(on)pastilla('¿EL CIELO?',290,pop(17.9,t,.3)*(1-ss(19.02,19.2,t)),'#0a0e24','#ffd34f');
  const n=t<19.42?1:Math.round(lp(1,99,Math.pow(li(19.42,20.7,entero(t)),1.7)));numero(n>=99?'+99':String(n),n==1?'VUELTA':'VUELTAS','#ffd34f',286,pop(19.22,t,.3)*(1-ss(21.0,21.18,t)),1+.05*Math.max(0,osc(t,6)))}
// ---------- 8. no es amor: estan perdidas ----------
function e8(t){const u=t-21.2,z=lp(1.02,1.14,ss(21.2,23.75,t));CAM(540,940,z,-.02+.05*ss(21.2,23.75,t),()=>{
    jardin(t,{luzF:.55,est:.25});haces(540,-250,14,2100,.12,t,6);luz(540,-150,1100,'255,212,120',.55);
    const x=520+22*osc(t,.45),y=kf(t,[[21.2,900],[22.2,1000],[23.75,1035]]);
    polilla(x,y,.16*osc(t,.5)+.06,1.92,{fase:aleteo(t,[[21,2.4],[30,1.9]]),amp:.8,t,tipo:'mareo',boca:-.8,cae:.18});
    const ro=ss(21.98,22.16,t);corazon(330,545+240*ent((t-22.12)/.6),2.0*pop(21.42,t,.3),{roto:ro,gris:ro,a:1-ss(22.5,22.72,t)});chispa(330,545,t,21.98,1.7,'#ffb3bf');
    // brujula loca
    const kb=pop(22.5,t,.34);if(kb>0)G(775,560+8*osc(t,.9),.06*osc(t,2.2),kb*1.12,()=>{RR(-22,-176,44,40,12,'#a87a1f');O(0,0,146,146,'#8a6016');O(0,0,136,136,'#e0ab3a');O(0,0,112,112,'#fff7e4');O(0,0,112,112,'rgba(180,140,70,.10)');for(let i=0;i<16;i++)G(0,0,i*TAU/16,1,()=>T(`M0,-104 L0,${i%4?-94:-84}`,'#6d4a1c',i%4?5:9,'butt'));c.font=MON(34,900);c.textAlign='center';c.fillStyle='#d01c37';c.fillText('N',0,-52);
      const g=kf(t,[[22.5,0],[23.0,9.5,'l'],[23.2,8.2],[23.5,15.5],[23.75,12]]);G(0,0,g,1,()=>{F('M0,-86 L17,0 L-17,0Z','#d01c37');F('M0,86 L17,0 L-17,0Z','#37406e')});O(0,0,13,13,'#6d4a1c');G(-40,-58,-.6,1,()=>O(0,0,44,16,'rgba(255,255,255,.5)'))});
    matas(t)})}
// ---------- 9. igual que tu, con ella ----------
const cieloR=(t,e=1)=>{c.fillStyle=grad(0,-200,0,1500,[[0,'#0b0a2c'],[.45,'#221750'],[.8,'#4d2b6e'],[1,'#8a4a72']]);c.fillRect(-W,-H,W*3,H*2.6);c.save();c.globalCompositeOperation='screen';c.globalAlpha=.4;c.translate(700,700);c.rotate(-.7);c.scale(1,.22);c.fillStyle=rad(0,0,1200,[[0,'rgba(190,110,210,.8)'],[.5,'rgba(130,70,170,.35)'],[1,'rgba(90,50,140,0)']]);c.fillRect(-1300,-1300,2600,2600);c.restore();estrellas(130,17,t,1200,e)};
const mini=(t,s=.36,o={})=>busto(0,-8,s,{ella:1,mx:.7*osc(t,.23),my:.1,boca:.5,cejas:-.1,resp:osc(t,.3),...o});
function corredor(x,y,rot,s,f,dir=1){const az2='#4f8fe0',o='#3569b0';G(x,y,rot,[s*dir,s],()=>{const p=TAU*f,pi=(a,co)=>{const h=Math.sin(a)*.95,r=.35+.75*Math.max(0,Math.cos(a));G(-4,2,-h,1,()=>{T('M0,0 L0,46',co,26);G(0,46,r,1,()=>T('M0,0 L0,44 L14,46',co,21))})},br=(a,co)=>G(2,-62,Math.sin(a)*.9,1,()=>{T('M0,0 L0,36',co,19);G(0,36,-1.35,1,()=>T('M0,0 L0,34',co,17))});
  pi(p+Math.PI,o);br(p,o);G(0,-4*Math.abs(Math.sin(p)),.12,1,()=>{RR(-29,-84,56,96,26,az2);O(-6,-92,34,17,o);O(8,-120,34,36,'#efb48c');F('M-28,-112 C-36,-166 38,-174 44,-128 C28,-144 2,-140 -8,-126 C-12,-112 -20,-104 -28,-112Z','#2b1b2c');for(const i of[14,32]){O(i,-120,7,8,'#fff');O(i+2,-122,4,4.6,'#17122b')}T('M18,-102 q8,6 16,0','#8f3f3a',4)});pi(p,az2);br(p+Math.PI,'#6aa5ee')})}
function e9(t){const v=21.2>t?0:5+(t-23.75)*.62,q=Math.PI/2-v*TAU;CAM(540,lp(845,865,ss(23.75,25.35,t)),lp(1.14,1.04,ss(23.75,25.35,t)),0,()=>{
    cieloR(t);loma(1130,46,.6,'#2c1a4e');loma(1210,34,2.1,'#21133f');c.fillStyle='#17102f';loma2(1296);c.save();c.beginPath();c.rect(-W,1290,W*3,900);c.clip();G(BX,1360,0,[1,.30],()=>luz(0,0,820,'255,130,150',.5));c.restore();
    haces(BX,BY,14,1150,.10,t,5,'255,190,190');foco(BX,BY,1.28,1,t,{tinte:'255,176,168',dentro:()=>G(0,12,.05*osc(t,.6),1,()=>mini(t))});polvo(BX,BY,460,40,t,.8);
    anillo(1,1,'#ffc2c8');const a=q-Math.PI/2;corredor(BX+Math.cos(q)*(RO+44),BY+Math.sin(q)*(RO+44),a,1.3,t*2.5,1);
    const k=pop(24.35,t,.3);for(let i=1;i<5;i++){const z=q+.42+i*.27;corazon(BX+Math.cos(z)*(RO+110),BY+Math.sin(z)*(RO+110),(.52-.09*i)*k*(1+.1*osc(t,2,i*.2)),{rot:z-Math.PI/2,a:1-i*.17})}corazon(BX+Math.cos(q)*(RO+34),BY+Math.sin(q)*(RO+34),0*k*(1+.1*osc(t,2)),{rot:a})})}
// ---------- 10. no la amabas tanto ----------
function e10(t){const u=t-25.35;CAM(540,lp(940,960,ss(25.35,26.95,t)),lp(1.0,1.09,ss(25.35,26.95,t)),0,()=>{cieloR(t,.9);c.fillStyle='#17102f';c.fillRect(-W,1330,W*3,1200);
    foco(540,430,.95,1,t,{tinte:'255,184,160',bal:.02*osc(t,.3),r:820});
    const lz=(x)=>{c.fillStyle='rgba(26,10,52,.20)';c.fillRect(0,0,W,H);c.fillStyle=rad(540,560,820,[[0,'rgba(255,214,180,.26)'],[1,'rgba(255,190,170,0)']]);c.fillRect(0,0,W,H)};
    capa(()=>busto(820,960,1.36,{ella:1,mx:kf(t,[[25.3,-.4],[25.75,-.4],[26.0,.9,'o'],[27,.9]]),my:.1,cejas:-.25,boca:-.15,rot:lp(0,.05,ss(25.8,26.1,t)),ab:t>25.82&&t<25.92?.15:1,resp:osc(t,.3)}),lz);
    capa(()=>busto(262,960,1.36,{mx:.95,my:.05,cejas:lp(.3,.95,ss(26.1,26.5,t)),boca:lp(.8,-.35,ss(26.15,26.55,t)),rot:.04,ab:t>26.62&&t<26.72?.12:1,resp:osc(t,.3,.4)}),lz);
    const des=ss(26.28,26.75,t);corazon(540,905+20*des,lp(1.75,.42,des)*pop(25.5,t,.32)*(1+.07*osc(t,1.8)*(1-des)),{gris:des*.55,rot:des*.3+.05*des*osc(t,9)})})}
// ---------- 11-12. a oscuras / ella brillo un poquito ----------
const LUZT=29.02;
function cuarto(t,l){c.fillStyle='#0d0924';c.fillRect(-W,-H,W*3,H*3);c.fillStyle=grad(0,0,0,1400,[[0,'#120c30'],[1,'#1c1340']]);c.fillRect(-W,-H,W*3,H+1400);
  c.save();c.beginPath();c.roundRect(640,300,330,520,18);c.clip();c.fillStyle=grad(0,300,0,820,[[0,'#1c1a5c'],[1,'#4c2f7c']]);c.fillRect(600,280,420,560);O(880,420,46,46,'#fbe7b0');O(858,408,42,42,'#201c60');
  for(let i=0;i<7;i++){const h=120+140*az(i,80);c.fillStyle='#120c33';c.fillRect(630+i*54,820-h,50,h);for(let q=0;q<4;q++)if(az(i*9+q,81)>.55){c.fillStyle='#ffd98a';c.fillRect(642+i*54+(q%2)*18,834-h+q*26,7,10)}}
  for(let i=0;i<34;i++){const k=(t*(1.5+az(i,82))+az(i,83))%1,x=620+400*az(i,84)-40*k,y=280+580*k;T(`M${x},${y} l-7,40`,'rgba(170,190,255,.45)',3)}c.restore();
  c.beginPath();c.roundRect(640,300,330,520,18);T2('#2c2160',18);T('M805,300 L805,820 M640,560 L970,560','#2c2160',11,'butt');
  G(210,520,-.05,1,()=>{RR(-100,-128,200,256,12,'#1f1648','#2d2263',14);corazon(0,0,1.1,{gris:1,a:.35})});c.fillStyle='#171039';c.fillRect(-W,1250,W*3,40)}
function telefono(x,y,s,t,k){G(x,y,0,s,()=>{RR(-118,-10,236,440,34,'#07091d','#232a57',7);O(0,30,16,16,'#141a3a');O(0,30,8,8,'#2f4c8c')})}
function dedos(lado){for(let i=0;i<4;i++)RR(lado<0?-172:96,1.0*(70+i*62),78,50,25,'#efb48c')}
function e11(t){const l=t<LUZT?0:kf(t,[[LUZT,0],[LUZT+.12,1.15,'o'],[LUZT+.35,.9],[31,1.0]]),osc1=ss(26.95,27.6,t),z=kf(t,[[26.95,1.0],[28.8,1.1],[29.05,1.12],[30.6,1.2],[31.0,2.1,'i']]),cy=kf(t,[[26.95,960],[30.6,930],[31,872,'i']]),cx=kf(t,[[26.95,540],[30.6,540],[31,592,'i']]);
  CAM(cx,cy,z,0,()=>{cuarto(t,l);
    const alza=ss(28.45,28.95,t),yT=lp(1750,1150,alza);
    if(l>0){luz(540,yT+90,900,'255,170,176',.40*l)}
    capa(()=>{busto(540,900,1.62,{mx:.0,my:lp(-.1,.75,ss(28.8,29.05,t))-(ss(30.2,30.5,t))*.45,cejas:lp(1.1,-.1,ss(29.1,29.5,t)),boca:lp(-.7,.75,ss(29.35,29.9,t)),ab:[27.55,28.3].some(z=>t>z&&t<z+.12)?.08:1,sorpresa:ss(29.05,29.25,t)*(1-.5*ss(29.8,30.2,t)),resp:osc(t,.28)})},
      ()=>{c.save();c.resetTransform();c.fillStyle=`rgba(8,5,30,${lp(.50,.76,osc1)-.60*Math.min(1,l)})`;c.fillRect(0,0,W,H);c.restore();if(l>0){c.globalCompositeOperation='source-atop';c.globalAlpha=Math.min(1,l);c.fillStyle=rad(540,yT+60,760,[[0,'rgba(255,200,190,.46)'],[.35,'rgba(255,160,175,.16)'],[1,'rgba(255,150,170,0)']]);c.fillRect(-W,-H,W*3,H*3)}});
    // brillo en los ojos
    if(l>0)for(const i of[-1,1])luz(540+i*73-8,900+4,34,'255,240,235',.7*l);
    if(alza>0){capa(()=>{telefono(540,yT,1.16,t,l);G(540,yT,0,1.16,()=>{dedos(-1);dedos(1)})},()=>{c.fillStyle=`rgba(8,5,30,${.62-.42*Math.min(1,l)})`;c.fillRect(-W,-H,W*3,H*3)});if(l>0)luz(540,yT-20,330,'255,190,190',.75*l)}
  });
  // el mensaje
  const k=pop(LUZT+.02,t,.32)*(1-ss(30.72,30.95,t));if(k>0)G(540,430,.012*osc(t,.5),k,()=>{c.shadowColor='rgba(255,150,170,.55)';c.shadowBlur=60;RR(-350,-105,700,210,44,'#fffaf0');c.shadowColor='transparent';O(-255,0,64,64,'#e2466a');G(-255,0,0,1,()=>{c.save();c.beginPath();c.arc(0,0,64,0,TAU);c.clip();mini(0,.40);c.restore()});c.textAlign='left';c.font=MON(50,900);c.fillStyle='#17122b';c.fillText('Ella',-160,-22);c.font=MON(56);c.fillStyle='#d01c37';const m='hola, ¿estás?';c.fillText(m.slice(0,Math.ceil(m.length*li(LUZT+.1,LUZT+.75,entero(t)))),-160,52);O(300,-62,17,17,'#ff3b56')});
  if(t<27.2){c.fillStyle=`rgba(4,2,16,${1-ss(26.95,27.2,t)})`;c.fillRect(0,0,W,H)}
}
// ---------- 13. creiste que era tu cielo ----------
function chicoEspalda(x,y,s,t){G(x,y,0,s,()=>{T('M-20,0 L-22,-74 M20,0 L22,-74','#1d2347',30);RR(-58,-190,116,136,46,'#3f78c4');RR(-58,-190,40,136,[46,0,0,46],'rgba(10,14,50,.22)');T('M-54,-160 C-84,-140 -84,-100 -76,-70 M54,-160 C84,-140 84,-100 76,-70','#3667ab',28);O(0,-190,52,24,'#2d5c9f');O(0,-240,47,51,'#2b1b2c');T('M-8,-288 q-4,-16 10,-20 M8,-290 q6,-12 20,-10','#2b1b2c',9);T('M-22,-268 q16,-14 34,-10','rgba(255,230,190,.35)',7);O(-46,-232,9,14,'#e0a07a');O(46,-232,9,14,'#e0a07a');T('M-28,-160 C-10,-146 10,-146 28,-160','#2d5c9f',8)})}
function e13(t){const A=31.95;
  if(t<A){ // dentro del ojo
    const z=lp(1,1.55,ent((t-31)/.95));CAM(540,960,z,0,()=>{todo('#d99a78');c.fillStyle='rgba(30,10,50,.30)';c.fillRect(-W,-H,W*3,H*3);const ab=1;c.save();c.beginPath();c.ellipse(540,960,640*1.02,520,0,0,TAU);c.clip();todo('#fff4f2');c.fillStyle=grad(0,440,0,900,[[0,'rgba(90,50,90,.45)'],[1,'rgba(90,50,90,0)']]);c.fillRect(-W,0,W*3,1000);
      O(540,960,400,400,'#2a1a33');c.save();c.beginPath();c.arc(540,960,372,0,TAU);c.clip();c.fillStyle=grad(0,560,0,1340,[[0,'#0d0a36'],[.6,'#33226f'],[1,'#7a3f86']]);c.fillRect(0,400,W,1200);c.save();c.translate(0,540);estrellas(90,23,t,820,1);c.restore();luz(540,930,330,'255,220,170',.85);O(540,930,66,66,'#fff1cf');chicoEspalda(540,1330,.62,t);c.restore();
      O(410,800,70,56,'rgba(255,255,255,.92)');O(690,1130,30,26,'rgba(255,255,255,.55)');c.restore();
      T('M-110,960 C100,330 980,330 1190,960','#1d1024',74,'butt');for(let i=0;i<7;i++){const a=-2.5+i*.32;T(`M${540+Math.cos(a)*600},${960+Math.sin(a)*500} l${Math.cos(a)*130},${Math.sin(a)*150}`,'#1d1024',26)}});
    const f=ss(31.75,A,t);if(f>0){c.fillStyle=`rgba(255,240,214,${f})`;c.fillRect(0,0,W,H)}return}
  const off=t>=CORTE,rev=t<32.4?0:t>=32.72?1:[1,0,0,1,1,0,1,0,0,1][Math.min(9,Math.floor((t-32.4)*30+1e-6))],yc=kf(t,[[A,1120],[32.3,1010,'o'],[33.3,820]]),z=kf(t,[[A,1.5],[32.35,1.12,'o'],[33.3,1.02]]);
  CAM(540,yc,z,0,()=>{c.fillStyle=grad(0,-300,0,1300,[[0,'#07072a'],[.45,'#1f1758'],[.8,'#4c2d80'],[1,'#94508c']]);c.fillRect(-W,-H*1.5,W*3,H*3);estrellas(230,29,t,1180,1-.55*rev);
    haces(540,560,18,1500,.12+.05*rev,t,9,'255,226,180');
    // la luna que en realidad es un foco
    c.save();c.globalAlpha=rev;foco(540,540,1.95,rev,t,{cable:-1600,bal:.02*Math.sin((t-32.4)*6)*2.2*Math.exp(-(t-32.4)*1.5)*rev,tinte:'255,206,150',r:1000,dentro:()=>{c.globalAlpha=rev;G(0,12,0,1,()=>mini(t,.36,{mx:0,my:.6}))}});c.restore();
    if(rev<1){c.save();c.globalAlpha=1-rev;luz(540,592,720,'255,236,200',.8);O(540,592,172,172,'#fff3d2');O(480,552,34,34,'rgba(222,200,150,.6)');O(590,640,48,48,'rgba(222,200,150,.5)');O(574,520,20,20,'rgba(222,200,150,.55)');c.restore()}
    loma(1200,30,1.1,'#2a1a55');c.fillStyle='#160f38';c.beginPath();c.moveTo(-600,2600);c.bezierCurveTo(-200,1330,300,1262,540,1262);c.bezierCurveTo(780,1262,1280,1330,1700,2600);c.fill();for(let i=0;i<46;i++){const x=60+i*21.5,y=1266+Math.pow(Math.abs(x-540)/540,2)*78;T(`M${x},${y+6} l${(az(i,90)-.5)*14+4*osc(t,.4,i*.1)},${-16-16*az(i,91)}`,'#160f38',6)}
    chicoEspalda(540,1272,.98,t)});
}
// ---------- clip real, horizontal y centrado, con la letra encima ----------
const LETRA=[[34.93,36.96,'AMOR'],[37.23,41.0,'ES TAN CORTO EL CARIÑO'],[41.13,44.5,'PERO MI AMOR']];
const nClip=t=>Math.max(27,Math.min(373,Math.round((t-32.95)*30)));   // cuadro del clip que toca en el segundo t
const _AM=new Path2D('M145,95 L240,95 L285,310 Q300,370 325,430 L348,455 L215,455 L237,428 L225,346 L163,346 L148,428 L166,453 L60,453 L95,420 Q135,280 168,128Z M192,212 L212,288 L186,305 L177,290Z M340,93 L415,93 Q445,105 460,135 L525,242 L655,32 L663,45 L660,260 L665,420 L698,453 L562,453 L595,428 L597,250 L540,362 L450,255 L448,428 L480,455 L345,455 L375,425 L375,130Z M790,95 L850,93 C930,95 972,170 974,265 C974,370 930,452 845,455 C755,455 697,370 697,265 C697,190 735,130 785,108Z M845,140 C800,145 788,200 788,270 C790,340 805,395 850,403 C888,395 890,330 890,270 C888,200 885,150 845,140Z M962,93 L1120,93 C1195,95 1225,140 1223,185 C1220,250 1185,285 1145,295 Q1175,370 1205,425 L1246,453 L1150,455 L1072,300 L1075,425 L1108,453 L962,453 L1000,425 L1000,130Z M1075,140 C1130,140 1150,155 1150,190 C1150,225 1125,245 1075,243Z'),_ROM=new Path2D('M835,226 L888,268 L850,328 L793,268Z');
function clip(t,img){c.fillStyle='#000';c.fillRect(0,0,W,H);const g=Math.max(...LETRA.map(l=>t>=l[0]?Math.exp(-(t-l[0])*9):0)),d=(t-AMOR>0?Math.exp(-(t-34.93)*6):0)*(t>=34.93?1:0),h=646,y=960-h/2;
  c.save();c.beginPath();c.rect(0,y,W,h);c.clip();c.translate(540+d*13*Math.sin(t*95),960+d*11*Math.cos(t*113));const z=1.0625*(1.012+.03*g);c.scale(z,z);c.imageSmoothingQuality='high';c.drawImage(img,-540,-304,1080,608);c.restore();
  const f=Math.max(1-ss(CLIP,CLIP+.12,t),ss(44.95,45.42,t));if(f>0){c.fillStyle=`rgba(0,0,0,${f})`;c.fillRect(0,y-2,W,h+4)}
  for(const [a,b,s] of LETRA)if(t>=a&&t<b){const k=1+(s=='AMOR'?.09:.035)*Math.exp(-(t-a)*16);c.save();
    if(s=='AMOR'){c.translate(746,916);c.scale(.46875*k,.46875*k);c.translate(-652,-274);c.fillStyle='#000';for(let i=0;i<=6;i++){c.save();c.translate(20*i/6,12*i/6);c.fill(_AM,'evenodd');c.fill(_ROM);c.restore()}c.fillStyle='#f30000';c.fill(_AM,'evenodd');c.fill(_ROM)}
    else{c.translate(540,962);c.scale(k,k);c.font='78px LB';c.textAlign='center';c.textBaseline='middle';const w=c.measureText(s).width,q=Math.min(1,1030/w);c.scale(q,q);c.fillStyle='rgba(0,0,0,.85)';c.fillText(s,4,5);c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=14;c.fillStyle='#fff';c.fillText(s,0,0)}
    c.restore()}}
const ESC=[[0,2.32,e1],[2.32,4.05,e2],[4.05,6.98,e3],[6.98,T5,e4],[T5,21.2,e5],[21.2,23.75,e8],[23.75,25.35,e9],[25.35,26.95,e10],[26.95,31.0,e11],[31.0,CORTE,e13]];
// apagado: queda un instante la brasa del filamento
function negro(t){c.fillStyle='#000';c.fillRect(0,0,W,H);const k=Math.exp(-(t-CORTE)*11);if(k>.02){c.globalAlpha=k;luz(540,588,190,'255,120,50',.9);T('M505,560 L525,600 L540,574 L555,600 L575,560','#ffb070',7);c.globalAlpha=1}}
const RAP=[[2.17,2.55],[3.6,4.05],[6.3,6.66],[6.83,7.2],[13.3,13.7],[16.1,16.6],[23.6,23.95],[25.2,25.6],[31,31.95]];   // tramos rapidos: doble de muestras en el desenfoque
const BARR=[[2.32,1],[6.98,1],[25.35,0]]; // cortes con barrido de camara
let TF=null;   // tiempo del cuadro: decide la escena, para que el desenfoque nunca mezcle dos escenas en un corte
function escena(t){const f=TF==null?t:TF;if(f>=CORTE-1e-6){negro(Math.max(t,CORTE));return}const e=ESC.find(q=>f>=q[0]-1e-6&&f<q[1]-1e-6);t=clamp(t,e[0],e[1]-1e-4);let dx=0;for(const [z,s] of BARR)if(s){if(t<z&&t>z-.13)dx=-W*.55*Math.pow((t-z+.13)/.13,3);if(t>=z&&t<z+.2)dx=W*.5*Math.pow(1-(t-z)/.2,3)}
  if(dx){todo('#120c30')}c.save();if(dx)c.translate(dx,0);e[2](t);if(dx){c.restore();c.save()}c.restore()}
function textos(t){const s=SUB.find(q=>t>=q.a&&t<q.b);if(s&&t<CORTE)subtitulo(s,t)}
