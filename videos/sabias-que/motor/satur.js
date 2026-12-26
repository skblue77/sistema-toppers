// SATURNO (esta perdiendo sus anillos). Corto de 30 s. Las horas salen de la voz
const S1=cor('b'),S2=cor('c'),S3=cor('d'),S4=FR.d[1]+.4,LA=CORTE-S4,A1=S4+LA*.2,A2=S4+LA*.42,A3=S4+LA*.64,A4=S4+LA*.87;
const SINSUB=t=>t>=S2-.05;
const YO19={ro:'#3f78c4',ro2:'#2f5fa4'},AM19=[{ro:'#e8485a',ro2:'#c02e44',pelo:'#8a5a2a'},{ella:1,ro:'#ffb03a',ro2:'#dc8a1a',pelo:'#5a3020'},{ro:'#5ac88a',ro2:'#3a9a68',pelo:'#2a1c1e'}];
const auto19=(x,y,s,co='#e8384f',r=0,t=0)=>G(x,y,r,s,()=>{F('M-290,-50 C-290,-120 -220,-130 -150,-136 C-100,-210 60,-220 120,-140 C200,-130 290,-120 296,-60 L290,-30 L-284,-30Z',co);F('M-128,-138 C-90,-190 -20,-196 -10,-196 L-10,-138Z','#bfe8fa');F('M10,-196 C60,-194 86,-160 98,-138 L10,-138Z','#bfe8fa');F('M-290,-70 C-100,-90 120,-90 294,-76 L290,-30 L-284,-30Z','rgba(90,0,20,.18)');O(270,-84,20,12,'#fff6b8');for(const e of[-170,170]){O(e,-30,58,58,'#2a2438');O(e,-30,32,32,'#c8d0e0');for(let i=0;i<5;i++)T(`M${e},-30 l${28*Math.cos(i*1.257+t*4)},${28*Math.sin(i*1.257+t*4)}`,'#6a7088',6)}destello(-40,-120,1.1*Math.abs(Math.sin(t*3)));destello(200,-110,.9*Math.abs(Math.sin(t*3+1)))});
// ---------- 1. esta perdiendo sus anillos ----------
function e1(t){const z=pal('está perdiendo')-.12;if(t<z)CAM(540,1000,lp(1.12,1.0,ss(0,1.3,t)),0,()=>{saturn18(t,{n:0});haces(540,1100,18,1500,.14,t,3,'255,226,160');satu(540,1420+14*Math.sin(t*1.5),1.75,{t,mx:.2*Math.sin(t*2),my:-.1,cejas:-.4,boca:1.7,mI:[-250,-330],mD:[250,-330]});brillos(540,1100,480,220,12,t,.9)});
  else{const u=li(z,S1,t);CAM(540,1000,lp(1.0,1.08,u),0,()=>{saturn18(t,{n:.5});satu(540,1420+14*Math.sin(t*1.5),1.75,{t,an:lp(1,.55,u),cae:1,mx:.4*Math.sin(t*5),my:.5,cejas:1,boca:-.7})})}
  pastilla('¿SABÍAS QUE…?',210,pop(-.12,t,.35)*(1-ss(z-.35,z-.15,t)));if(t>=z)letrero('SE LE CAEN',540,430,-.04,1.3*pop(z+.2,t),0,'#a8502a')}
// ---------- 2. le caen encima, como lluvia ----------
function e2(t){const z=pal('Un día')-.12;if(t<z)CAM(540,1060,lp(1.15,1.3,li(S1,z,t)),0,()=>{saturn18(t,{n:.6});satu(540,1420,1.75,{t,an:.45,cae:1,mx:0,my:-.7,cejas:.8,boca:-.3});for(let i=0;i<40;i++){const w=(t*.9+az(i,3))%1;RR(az(i,1)*1080,-60+1500*w,7+7*az(i,5),16+14*az(i,6),4,['#f4dcb0','#ffffff','#d8b48a'][i%3])}});
  else{const u=li(z,S2,t);CAM(540,1000,lp(1.06,1.0,u),0,()=>{saturn18(t,{n:1});satu(540,1420+14*Math.sin(t*1.5),1.75,{t,an:Math.max(.02,lp(.35,0,u*1.3)),mx:0,my:.6,cejas:1,boca:-.8})})}
  if(t>=z)numero('0','ANILLOS','#ffd97a',400,pop(pal('sin ellos.')-.15,t))}
// ---------- en negro ----------
function e3(t){negro10(t,'c',[['PUEDES PERDER LO QUE'],['MÁS TE ADORNABA…']],-1)}
function e4(t){negro10(t,'d',[['Y SEGUIR'],['SIENDO TÚ.']],1,'#ffd34f')}
// ---------- sin voz: tenia carro y amigos; se los llevan; llega uno en bici; se rien ----------
function a1(t){const u=li(S4,A1,t);CAM(540,1000,lp(1.0,1.06,u),0,()=>{urbeS(t,0);AM19.forEach((o,i)=>chibi([200,860,1000][i],1440,1.15,{...o,dir:i?-1:1,mx:.5,my:.2,cejas:-.2,boca:1.7,manoD:[90,-400]}));chibi(500,1500,1.45,{...YO19,mx:.2,my:-.1,cejas:-.5,boca:1.7,manoI:[-90,-420]});auto19(540,1760,1.35,'#e8384f',0,t);brillos(540,1600,460,160,12,t,1)})}
const urbeS=(t,n)=>urbe(t,{n,y0:1480});
function a2(t){const u=li(A1,A2,t),k=ent(li(.15,.95,u));CAM(540,1000,lp(1.0,1.07,u),0,()=>{urbeS(t,.6);AM19.forEach((o,i)=>chibi([120,820,960][i]+(i?1:-1)*560*ent(li(.3,1,u)),1480,1.1,{...o,dir:i?1:-1,mx:.5,cejas:.1,boca:0,anda:1,paso:t*8+i}));chibi(400,1720,1.6,{...YO19,mx:.6,my:.2,cejas:1,boca:-.8,manoI:[-60,-150],manoD:[60,-150]});auto19(lp(760,1500,k),lp(1440,1330,k),.9,'#e8384f',-.12*Math.min(1,u*4),t*3)});letrero('YA NO ES TUYO',560,480,-.04,1.1*pop(A1+.2,t),0,'#6a5a8a')}
function a3(t){const u=li(A2,A3,t),X=lp(1300,760,sal(li(0,.5,u)));CAM(540,1000,lp(1.0,1.06,u),0,()=>{urbeS(t,.85);chibi(300,1720,1.6,{...YO19,mx:.6,my:lp(.6,.1,ss(.3,.6,u)),cejas:lp(1,.1,ss(.4,.7,u)),boca:lp(-.7,.9,ss(.4,.7,u)),manoI:[-60,-150],manoD:[60,-150]});G(X,1720,0,[-1,1],()=>{chibi(-40,-210,1.15,{...AM19[2],sent:1,mx:.5,cejas:-.3,boca:1.7,manoD:[130,-150]});bici18(0,0,1.15,t,u<.5?1:.05)})});globoT(740,720,'¡Súbete!',pop(A2+(A3-A2)*.5,t),{px:60,cola:[0,110]})}
function a4(t){const u=li(A3,A4,t);CAM(540,1000,lp(1.0,1.08,u),.012*Math.sin(t*6),()=>{campo(t*3,{suelo:1450});haces(540,900,18,1600,.25,t,3,'255,246,210');const y=8*Math.abs(Math.sin(t*9));G(540,1720-y,0,1,()=>{chibi(-170,-230,1.25,{...YO19,sent:1,mx:.3,my:-.4,cejas:-.3,boca:1.9,manoI:[-110,-380],manoD:[110,-380]});chibi(50,-240,1.25,{...AM19[2],sent:1,mx:.5,cejas:-.3,boca:1.8,manoD:[120,-160]});bici18(0,0,1.45,t,1)});for(let i=0;i<7;i++){const v=((t*1.4+i/7)%1);T(`M${1080-1300*v},${1560+i*30} h90`,'rgba(255,255,255,.5)',7)}})}
function a5(t){const u=li(A4,CORTE,t),k=ss(0,.8,u);CAM(540,lp(1000,980,k),lp(1.0,1.12,k),0,()=>{saturn18(t,{n:k});satu(540,1440,1.75,{t,an:lp(.02,1,k),mx:lp(.3,0,k),my:0,cejas:lp(-.1,-1,ss(.35,.8,u)),boca:lp(1.4,-.2,k),ab:lp(1,.75,k)})})}
const ESC=[[0,S1,e1],[S1,S2,e2],[S2,S3,e3],[S3,S4,e4],[S4,A1,a1],[A1,A2,a2],[A2,A3,a3],[A3,A4,a4],[A4,CORTE,a5]];
const RAP=[];
const BARR=[[S1,1],[A2,1]];
