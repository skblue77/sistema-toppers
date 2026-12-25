// LA VOYAGER. SUB y FR (tiempos de la voz) vienen de voz_voyager.js
const S1=4.86,S2=6.42,S3=9.25,S4=13.7,S5=16.27,S6=20.77,S7=23.85,S8=27.26,S9=30.78;
const negroE=(t,n=170,s=71,y1=H*1.1)=>{fondo([[0,'#05061f'],[.55,'#0f0d3a'],[1,'#2a1a5e']]);c.save();c.globalCompositeOperation='screen';c.globalAlpha=.35;c.translate(640,800);c.rotate(-.9);c.scale(1,.2);c.fillStyle=rad(0,0,1300,[[0,'rgba(110,120,235,.8)'],[.5,'rgba(90,60,180,.3)'],[1,'rgba(60,40,140,0)']]);c.fillRect(-1400,-1400,2800,2800);c.restore();estrellas(n,s,t,y1,1)};
// ---------- la sonda: la antena es su cara ----------
// ofs = cuantos aparatos ya le apagaron (0 a 3)
function sonda(x,y,s,rot,t,{mx=0,my=0,boca=.6,ab=1,triste=0,tipo='',ofs=0,brazo=0,lz=1,cejas=0,atras=0}={}){G(x,y,rot,s,()=>{const led=(X,Y,i,r=11)=>{const on=ofs<=i;if(on)luz(X,Y,r*7,'120,255,190',.55*lz);O(X,Y,r,r,on?'#7dffb8':'#4a4d68')};
  const cel=(x0,x1,y0,y1,n)=>{T(`M${x0},${y0-13} L${x1},${y1-9} M${x0},${y0+13} L${x1},${y1+9}`,'#9aa3c4',6);for(let i=0;i<n;i++){const u=i/n,v=(i+1)/n;T(`M${lp(x0,x1,u)},${lp(y0,y1,u)+(i%2?-12:12)} L${lp(x0,x1,v)},${lp(y0,y1,v)+(i%2?12:-12)}`,'#7a83a8',4)}};
  cel(60,300,70,40+brazo,6);G(318,34+brazo,.1,1,()=>{RR(-34,-34,86,56,12,'#5b6286');O(52,-6,24,24,'#17203f');O(52,-6,15,15,ofs>0?'#39405e':'#59b8ff');RR(-34,22,60,40,8,'#8d93ab')});led(300,-22+brazo,0);
  cel(-60,-270,70,96-brazo,5);for(let i=0;i<3;i++)G(-292-i*44,100+i*6-brazo,.12,1,()=>{RR(-18,-36,36,72,8,'#3b3f5c');for(let j=-1;j<2;j++)RR(-24,j*20-4,48,8,3,'#6a7096')});led(-292,44-brazo,1);
  T('M-20,120 L-150,330 M20,120 L170,350','#9aa3c4',7);O(-150,330,9,9,'#e8263e');O(170,350,9,9,'#e8263e');
  F('M-86,48 L86,48 L104,140 L-104,140Z','#d9a441');F('M-86,48 L-20,48 L-30,140 L-104,140Z','#f0c566');G(0,98,0,1,()=>{O(0,0,36,36,'#ffd34f');for(const r of[28,21,14]){c.beginPath();c.arc(0,0,r,0,TAU);T2('#c98d1c',2.5)}O(0,0,6,6,'#8a5a10');G(0,0,t*2,1,()=>T('M10,-10 L23,-23','rgba(255,255,255,.8)',4))});
  if(atras){O(0,-20,132,132,'#c3c9de');O(0,-20,112,112,'#aab2cc');T('M-90,-20 L90,-20 M0,-110 L0,70','#8d95b4',8);led(0,-20,2,16);return}
  O(0,-20,136,136,'#8d95b4');O(0,-22,130,130,'#f5f7ff');O(0,-22,106,106,'#e4e8f6');O(0,-22,82,82,'#f5f7ff');
  if(cejas)T(`M-66,${-88+cejas*16} L-26,${-90-cejas*8} M66,${-88+cejas*16} L26,${-90-cejas*8}`,'#3b3f5c',8);
  ojos(-38,-34,28,{mx,my,ab,triste,tipo,t,lid:'#e4e8f6',lid2:'#cfd5ea'});for(const i of[-1,1])O(i*78,10,16,9,'rgba(255,120,130,.45)');T(`M-22,${26-boca*6} Q0,${26+boca*24} 22,${26-boca*6}`,'#5b4a5e',7);
  led(0,-138,2,13)})}
// ---------- el mensaje: un sobre de luz con ojos ----------
function sobre(x,y,s,rot,t,{ab=1,mx=.6,my=0,boca=.6,mochila=0,sudor=0,cor=1,a=1,lz=1,patas=0}={}){G(x,y,rot,s,()=>{luz(0,0,230,'255,196,214',.75*lz);if(mochila){RR(-128,-44,56,92,18,'#2f9a7a');RR(-122,-8,40,44,10,'#1f7a5e');RR(-128,-70,56,26,12,'#ffd34f')}
  if(patas)for(const i of[-1,1])T(`M${i*30},56 l${22*Math.sin(t*patas+(i>0?Math.PI:0))},34 l12,2`,'#7a3a4e',9);
  RR(-90,-60,180,120,16,'#fffaf0');T('M-84,54 L-20,4 M84,54 L20,4','#ecd8c8',6);F('M-86,-54 L86,-54 L0,22Z','#ffe3e0');T('M-86,-54 L0,22 L86,-54','#eab8b4',6);if(cor)corazon(0,20,.36);
  for(const i of[-1,1]){O(i*34,-22,14,14*Math.max(.12,ab),'#fff');if(ab>.3)O(i*34+mx*5,-22+my*5,8,8,'#17122b')}T(`M-12,${2-boca*3} Q0,${2+boca*10} 12,${2-boca*3}`,'#8f3f3a',5);if(sudor)G(74,-70+20*((t*1.6)%1),0,.5,()=>F('M0,-26 C16,-2 18,18 0,20 C-18,18 -16,-2 0,-26Z','#9fdcff'))},{a})}
function antena(x,y,s,rot,on,t){G(x,y,0,s,()=>{F('M-120,0 L-60,-230 L60,-230 L120,0Z','#c8ccdc');F('M0,0 L20,-230 L60,-230 L120,0Z','#9aa0ba');T('M-96,-70 L76,-150 M96,-70 L-76,-150','#7d83a0',9);RR(-160,-14,320,60,12,'#5b6286');G(0,-250,rot,1,()=>{RR(-40,-30,80,70,16,'#7d83a0');F('M-250,-120 C-190,20 190,20 250,-120Z','#f5f7ff');F('M40,-20 C140,-24 214,-60 250,-120 L120,-120Z','#cfd5ea');c.beginPath();c.ellipse(0,-120,250,46,0,0,TAU);c.fillStyle='#dfe4f4';c.fill();c.beginPath();c.ellipse(0,-116,222,36,0,0,TAU);c.fillStyle='#b9c1dc';c.fill();T('M-150,-108 L0,-300 L150,-108 M0,-92 L0,-300','#7d83a0',8);O(0,-306,20,20,on>0?'#ff9ab0':'#5b6286');if(on>0)luz(0,-306,190,'255,170,190',on)})})}
const PLA={marte:(x,y,r)=>planeta(x,y,r,'#e0683c','',{franjas:[[-.3,.12,'#c9522c'],[.25,.18,'#f08a58']]}),jupi:(x,y,r)=>planeta(x,y,r,'#e8b98a','',{franjas:[[-.7,.18,'#c98a5a'],[-.25,.22,'#f6dcb8'],[.1,.2,'#c07a4c'],[.5,.2,'#d9a070']]}),satu:(x,y,r)=>planeta(x,y,r,'#f0d08a','',{anillo:'#d9b070',franjas:[[-.3,.2,'#e0b868'],[.2,.2,'#fae6b8']]}),nept:(x,y,r)=>planeta(x,y,r,'#3f74e8','',{franjas:[[-.2,.15,'#6a9af6'],[.3,.12,'#2f58c4']]})};
function tierra3(x,y,r,t){luz(x,y,r*1.7,'120,190,255',.5);O(x,y,r,r,'#2f8fd8');c.save();c.beginPath();c.arc(x,y,r,0,TAU);c.clip();for(let i=0;i<8;i++){const X=((az(i,231)*4*r+t*r*.12)%(4*r))-2*r;G(x+X,y+(az(i,232)*2-1)*r*.85,az(i,233)*3,r/200,()=>F('M-60,-20 C-50,-70 20,-70 50,-40 C90,-10 60,40 20,36 C0,70 -50,50 -50,20 C-80,10 -76,-10 -60,-20Z',i%2?'#5ac46a':'#49b05c'))}for(let i=0;i<4;i++)RR(x+((az(i,235)*4*r+t*r*.2)%(4*r))-2*r,y+(az(i,236)*1.6-.8)*r,r*.6,r*.12,r*.06,'rgba(255,255,255,.75)');c.restore()}
function gente3(x,y,s,o={}){chibi(x,y,s,o)}
const camino=(p,t,a=.5)=>{c.save();c.globalAlpha*=a;c.setLineDash([4,26]);c.lineDashOffset=-t*40;T(p,'#fff6d8',7);c.restore()};
// ---------- 1. gancho: le mandamos cartas a alguien ----------
function e1(t){const cy=kf(t,[[0,960],[1.55,960],[2.75,-560],[3.35,-600],[4.2,-1040]]),z=lp(1.06,1.0,ss(0,.6,t));CAM(540,cy,z,0,()=>{fondo([[0,'#0b0d36'],[.5,'#2a2170'],[.8,'#7a3f8c'],[1,'#e0788a']],1500);c.save();c.translate(0,-1900);const e=ss(500,-600,cy);c.fillStyle=grad(0,0,0,2100,[[0,'#05061f'],[.6,'#0f0d3a'],[1,'rgba(15,13,58,0)']]);c.fillRect(-W,-H,W*3,H+2100);c.restore();
    c.save();c.translate(0,-1900);estrellas(260,71,t,3300,1);c.restore();loma(1330,46,.6,'#3d2a78');loma(1430,34,2.2,'#2a1d5e');const on=Math.max(0,...[.35,1.25,2.0].map(q=>t>q-.12?Math.exp(-Math.max(0,t-q)*6):0));antena(400,1500,1.35,.16,on,t);loma(1530,24,4.1,'#1b1346');
    chibi(800,1560,1.0,{ella:0,ro:'#e0982c',mx:-.4,my:-.8,boca:.8,dir:1,manoD:[92,-300+14*osc(t,2)],resp:osc(t,.3)});
    const px=400+1.35*48,py=1500-1.35*545;for(const[q,i]of[[.35,0],[1.25,1],[2.0,2]]){const u=(t-q)/(2.4-.25*i);if(u<=0||u>1.1)continue;const e=u<.35?u*.9:.315+(u-.35)*1.05;sobre(px+120*Math.sin(u*3+i)+150*u,py-2050*e,lp(.5,1.0,ss(0,.25,u)),.14*Math.sin(t*3+i),t,{mx:.2,my:-.8,cor:1})}
    // alguien, alla arriba
    const k=ss(3.45,4.75,t),sx=lp(560,860,k),sy=lp(-760,-1420,k),se=lp(1.22,.34,k),sil=1-ss(3.38,3.62,t);
    if(t>2.2){if(sil>0){luz(560,-760,620,'255,240,200',.5*sil);capa(()=>sonda(sx,sy,se,.05*osc(t,.4),t,{lz:0,mx:0}),()=>{c.fillStyle=`rgba(16,12,58,${sil})`;c.fillRect(-W,-H*2,W*3,H*4)});G(560,-775,.05*osc(t,.8),pop(2.55,t,.25)*(1-ss(3.36,3.5,t)),()=>texto('?',0,80,240,'#ffd34f',{bor:'#17122b',gb:26}))}else{camino(`M560,-700 Q720,-900 ${sx-40*se},${sy+150*se}`,t,.7);sonda(sx,sy,se,.05*osc(t,.4)+.12*k,t,{boca:.9,mx:-.5,my:.7,brazo:40*osc(t,2.2)})}}
    if(t>3.9)letrero('NO REGRESA',330,-960,-.06,pop(3.95,t,.22),0,'#c9263f')});
  pastilla('¿SABÍAS QUE…?',250,pop(-.12,t,.35)*(1-ss(2.3,2.5,t)))}
// ---------- 2. se llama Voyager ----------
function e2(t){const z=lp(1.14,1.0,sal(li(S1,5.4,t)));CAM(540,960,z,0,()=>{negroE(t);haces(540,820,18,1500,.10,t,5,'150,190,255');const b=26*osc(t,.45);sonda(540,800+b,1.3,.06*osc(t,.3),t,{mx:.5*osc(t,.35),my:.1,boca:1,ab:t>5.9&&t<5.99?.1:1,brazo:t>5.3?46*osc(t,1.9):0});brillos(540,960+b,120,110,5,t,.9,3,.8)});letrero('VOYAGER 1',540,1240,-.04,pop(5.5,t,.24),0,'#5a3aa8')}
// ---------- 3. se fue en 1977 ----------
const FAJA=['#d8443a','#f0893a','#ffc24a','#3fa89a'];
function cohete(x,y,s,t,fue){G(x,y,0,s,()=>{if(fue>0){for(let i=0;i<3;i++){const l=(210-60*i)*fue*(1+.14*osc(t,13,i*.3));F(`M${-44+13*i},150 Q0,${150+l*1.9} ${44-13*i},150Z`,['#ff7a2a','#ffc24a','#fffbe0'][i])}luz(0,210,420,'255,180,90',.8*fue)}F('M-60,60 L-124,170 L-60,150Z','#c9263f');F('M60,60 L124,170 L60,150Z','#a51f33');F('M0,-330 C74,-250 72,-150 72,150 L-72,150 C-72,-150 -74,-250 0,-330Z','#f5f7ff');F('M0,-330 C74,-250 72,-150 72,150 L26,150 C30,-150 34,-250 0,-330Z','#cfd5ea');RR(-72,-40,144,26,0,'#c9263f');RR(-72,96,144,26,0,'#c9263f');O(0,-130,40,40,'#5b6286');O(0,-130,30,30,'#9fdcff')})}
function e3(t){const u=ent(li(7.0,8.35,t)),cy=lp(960,-420,ss(7.35,8.25,t)),k=ss(8.2,9.2,t);const q=sacude(t,6.95,14,2.2);CAM(540+q[0],cy+q[1],1,0,()=>{fondo([[0,'#ffcf7a'],[.45,'#ff9a5a'],[.8,'#e0607a'],[1,'#8a3f7a']],1700);c.fillStyle=grad(0,-1900,0,300,[[0,'#05061f'],[.55,'#2a1a5e'],[1,'rgba(224,96,122,0)']]);c.fillRect(-W,-2400,W*3,2700);c.save();c.translate(0,-1700);estrellas(130,75,t,1500,1);c.restore();
    for(let i=0;i<4;i++){c.beginPath();c.arc(540,1250,760-86*i,Math.PI,TAU);T2(FAJA[i],86)}O(540,1250,430,430,'#ffe9a8');loma(1290,14,1.2,'#5a2f6a');RR(-W,1310,W*3,900,0,'#3d2350');
    const Y=1090-2100*u-700*ss(8.3,8.9,t);if(t<8.3){RR(690,820,44,480,6,'#7a3f58');for(let i=0;i<6;i++)T(`M690,${850+i*78} L734,${900+i*78}`,'#a85a70',6);RR(640,900,60,22,4,'#7a3f58')}
    for(let i=0;i<13;i++){const kk=li(6.95,7.5,t),X=540+(i-6)*92*kk,r=(74+50*az(i,81))*kk*(1+.05*osc(t,1.2,i*.2));if(kk>0)O(X,1290-24*az(i,82),r,r,i%2?'#fff3e4':'#ffdcc4')}
    for(let i=0;i<9;i++){const a=i/9,yy=lp(1180,Y+260,a),r=(56-20*a)*ss(0,.12,u);if(u>.02)O(540+18*Math.sin(i*2.1+t*5),yy,r,r,`rgba(255,243,228,${.85-.5*a})`)}
    cohete(540,Y,1.25*(t<8.5?1:1),t,ss(6.85,7.05,t));
    for(const[x,e,ro,i]of[[150,1,'#2f9a7a',0],[330,0,'#e0982c',1],[905,1,'#c9425e',2]]){const h=osc(t,2.4,i*.3);chibi(x,1560,.98,{ella:e,ro,mx:x<540?.4:-.4,my:-.9,boca:1,manoD:[76,-310+24*h],manoI:i==1?[-76,-310-24*h]:undefined,sorpresa:.4});if(i!=1)G(x+76,1560-310+24*h-20,.3*h,1,()=>F('M0,0 C20,-30 50,-20 70,-44 C74,-10 60,10 30,14Z','#fffaf0'))}
    // ya en el espacio se suelta y dice adios
    if(t>8.05){const m=ss(8.15,8.6,t);sonda(540+60*k,-560-120*k,lp(.2,1.05,m),.08*osc(t,.5),t,{mx:-.2,my:.9,boca:.7,brazo:60*osc(t,2.2)})}});
  {const k=pop(S2+.05,t,.24);G(540,340,-.03,k*(1+.03*osc(t,.6)),()=>{texto('1977',14,16,250,'#8a2f4a');texto('1977',0,0,250,'#fffaf0',{bor:'#c9263f',gb:34});texto('1977',0,0,250,'#ffc24a')})}}
// ---------- 4. un dia entero para llegar (los planetas pasan en las primeras 4 horas de 24) ----------
const HOR=t=>kf(t,[[9.55,0],[11.2,4.2,'l'],[13.1,24,'s']]);
function e4(t){const h=HOR(t),X=lp(0,2300,li(0,4.2,h))+lp(0,1700,li(4.2,24,h)),llega=ss(12.55,13.15,t);CAM(540,960,1.0,0,()=>{negroE(t*.4,90,71);for(let i=0;i<70;i++){const p=.12+.5*az(i,93),x=((az(i,91)*1500-X*p)%1500+1500)%1500-200,y=az(i,92)*1900,l=6+60*p*clamp((HOR(t+.03)-HOR(t-.03))/.8);RR(x,y,l,4+3*p,2,`rgba(255,255,255,${.35+.5*p})`)}
    const P_=(x,f)=>{const q=x-X;if(q>-700&&q<1500)f(q)};P_(250,q=>tierra3(q-60,1010,150,t));P_(900,q=>PLA.marte(q,590,74));P_(1400,q=>PLA.jupi(q,1080,200));P_(1980,q=>PLA.satu(q,580,115));P_(2560,q=>PLA.nept(q,1100,100));
    const et=(x,y,s)=>P_(x,q=>texto(s,q,y,40,'#fff'));et(900,722,'MARTE');et(1980,770,'SATURNO');et(2560,1255,'NEPTUNO');et(1400,1336,'JÚPITER');
    if(t>11.3)for(const[x,s,y]of[[3050,'NADA',700],[3420,'MÁS NADA',1140]])P_(x,q=>{c.globalAlpha=.75;texto(s,q,y,52,'#8d95d8');c.globalAlpha=1});
    if(llega>0)sonda(lp(1500,770,llega),800,.95,.05*osc(t,.6),t,{mx:-.9,my:.2,boca:.9,sorpresa:1,brazo:30*osc(t,1.6)});
    camino('M-100,890 L330,890',t*6,.5);const lat=osc(t,1.5);sobre(lp(400,lp(400,480,llega),1),880+22*lat,lp(1.35,1.0,llega),.06*lat,t,{mochila:1,mx:1,boca:t>12.7?1:.4,ab:t>11.6&&t<12.6?.55:1,sudor:t>11.6&&t<12.8,patas:14})});
  const H_=Math.floor(HOR(entero(t))+.02);numero(String(H_),H_==1?'HORA':'HORAS','#ffd98a',330,.86*pop(9.5,t,.22),1+(t>13.08?.14*Math.exp(-(t-13.08)*7):0))}
// ---------- 5. y otro dia para volver ----------
function sala(t,{noche=1}={}){fondo([[0,'#1a2356'],[1,'#33408a']]);for(let i=0;i<5;i++)RR(-20+i*230,-60,200,1000,18,'rgba(255,255,255,.03)')}
function e5(t){const v=kf(t,[[13.8,0],[15.5,1]]),d=t>15.5;CAM(540,960,1,0,()=>{negroE(t,150,71,1000);PLA.satu(860,300+20,46);PLA.jupi(610,610,64);PLA.marte(380,420,24);camino('M980,420 Q600,700 210,960',t*-4,.6);sonda(960,350,.34,.1,t,{mx:-.8,my:.6,boca:.6});
    // abajo, quien espera
    c.save();c.beginPath();c.rect(-W,1010,W*3,1200);c.clip();sala(t);RR(-W,1010,W*3,14,0,'#0d1236');c.restore();RR(560,1290,560,40,10,'#7a5a3c');RR(560,1330,560,600,0,'#5a3f2c');
    const des=ss(15.5,15.62,t);chibi(330,1690,1.18,{ro:'#e0982c',mx:d?.7:0,my:d?-.7:.6,ab:d?1:.06,boca:d?1:-.1,sorpresa:d?1:0,rot:d?0:.16+.02*osc(t,.4),manoD:d?[80,-300]:[86,-190],resp:osc(t,.25)});if(!d)for(let i=0;i<3;i++){const k=((t*.7+i/3)%1);texto('Z',440+60*k+20*Math.sin(k*6),1200-150*k,34+34*k,`rgba(255,255,255,${Math.sin(Math.PI*k)})`)}
    if(!d)T('M70,1030 Q170,1090 210,1200 M70,1030 Q110,1130 120,1240 M100,1086 Q140,1090 178,1118','rgba(255,255,255,.35)',4);
    G(860,1290,0,1.1,()=>{RR(-130,-150,260,130,18,'#d8324a');RR(-130,-150,260,46,[18,18,0,0],'#ef5368');RR(-90,-92,180,14,7,'#7a1526');RR(110,-150-60*des,14,60,4,'#ffd34f');RR(110,-150-60*des,46,26,4,'#ffd34f');texto('BUZÓN',0,-44,34,'#fff')});
    const p=v,x=lp(lp(980,600,p),lp(600,210,p),p),y=lp(lp(420,700,p),lp(700,960,p),p);if(v<1)sobre(x,y,lp(.55,1.05,v),-.2+.08*osc(t,2),t,{mochila:1,mx:-.8,boca:-.4,ab:.5,sudor:1,patas:8});else{const k=rebote(li(15.5,15.95,t));sobre(lp(210,860,sal(li(15.5,15.8,t))),lp(960,1105,k)-160*Math.sin(Math.PI*li(15.5,15.8,t)),1.0,lp(-.2,-1.5,ss(15.6,15.85,t))*0+.1,t,{mochila:1,boca:.8,ab:.2});}});
  const H_=24+Math.floor(24*kf(entero(t),[[13.8,0],[15.5,1]])+.001);G(0,0,0,1,()=>numero(String(H_),'HORAS',d?'#8dffb0':'#ffd98a',290,.8*pop(13.74,t,.2),1+(d?.16*Math.exp(-(t-15.5)*7):0)))}
// ---------- 6. cada año, menos energia ----------
function bateria(x,y,s,k,t){G(x,y,0,s,()=>{RR(-170,-70,320,140,24,'#17122b','#fffaf0',10);RR(156,-30,26,60,8,'#fffaf0');const n=5,co=k>.6?'#3ddc84':k>.3?'#ffc24a':'#ff4b5c';for(let i=0;i<n;i++){const f=clamp(k*n-i);if(f>0)RR(-150+i*57,-50,48*f,100,9,co)}})}
const OFF=[18.62,19.05,19.45];
function e6(t){const n=OFF.filter(q=>t>=q).length,en=kf(t,[[16.6,1],[18.3,.34],[18.6,.34],[19.5,.18]]),fr=ss(18.9,20,t),tb=fr*3*Math.sin(t*62);CAM(540,960,lp(1.0,1.09,ss(18.5,S6,t)),0,()=>{fondo([[0,mz('#05061f','#02030f',fr)],[.6,mz('#141250','#090a2a',fr)],[1,mz('#2a1a5e','#12103a',fr)]]);estrellas(140,77,t,H,lp(1,.6,fr));if(t>19.6)luz(540,790,560,'120,255,190',.30*(.8+.2*osc(t,.6)));sonda(540+tb,840,1.24,.04*osc(t,.3),t,{ofs:Math.min(2,n),lz:1,mx:n==0?.2*osc(t,.4):n==1?.9:n==2?-.9:0,my:n?.1:.4,boca:n<3?lp(.5,-.5,ss(16.6,18.4,t)):.55,triste:n>=3?.15:.55*ss(17,18.4,t),ab:n>=3?.72:1,brazo:18*fr});
    if(fr>0)for(let i=0;i<26;i++){const k=(t*.12+az(i,95))%1;c.globalAlpha=fr*.8*Math.sin(Math.PI*k);O(az(i,96)*1100,k*1900,4+5*az(i,97),4+5*az(i,97),'#cfe6ff')}c.globalAlpha=1;
    const OP=[[930,810],[180,930]];for(let i=0;i<2;i++)if(t>OFF[i]){const p=OP[i];humo(p[0],p[1]-20,56,7,li(OFF[i],OFF[i]+.7,t),60+i,'#8d95b4')}
    });
  bateria(540,400,1.1*pop(16.45,t,.25),en,t);if(t>18.5)letrero('CÁMARA',875,1130,.05,pop(OFF[0],t,.2),0,'#4a4d68');if(t>19)letrero('CALOR',205,1210,-.05,pop(OFF[1],t,.2),0,'#4a4d68');
  if(t<18.45)pastilla(String(Math.round(lp(1977,2026,kf(entero(t),[[16.6,0],[18.3,1]])))),240,pop(16.4,t,.2),'#5a3aa8')}
// ---------- 7. alguien la sigue escuchando ----------
function e7(t){const g=22.62,k=ss(g,g+.35,t),z=lp(1.0,1.10,ss(21.6,S7,t));CAM(lp(540,520,k),lp(960,930,k),z,0,()=>{sala(t);ventana(790,430,380,400,()=>{fondo([[0,'#0b0d36'],[1,'#4d2b6e']],700);estrellas(60,79,t,640,1);antena(800,660,.42,.2,0,t)});reloj(300,330,92,TAU*(3.1/12),TAU*(7/60));texto('3:07 A. M.',300,500,40,'#cfd8ff');
    // monitor con la señal
    RR(560,820,480,330,26,'#0d1236');RR(582,842,436,286,16,'#062a24');c.save();c.beginPath();c.rect(582,842,436,286);c.clip();for(let i=1;i<6;i++)T(`M582,${842+i*48} l436,0 M${582+i*73},842 l0,286`,'rgba(125,255,184,.12)',3);c.beginPath();for(let x=0;x<=436;x+=4){const tx=t-(436-x)/150,a=[22.62,23.12,23.55].reduce((s,q)=>s+Math.exp(-Math.pow((tx-q)/.045,2))*(q<22.7?1:.8),0);const y=985+4*Math.sin(x*.21+t*9)*az(Math.floor(x/9),3)-104*a*Math.sin((tx)*150);x?c.lineTo(582+x,y):c.moveTo(582+x,y)}T2('#7dffb8',7);c.restore();RR(760,1150,80,70,0,'#0d1236');
    RR(-W,1210,W*3,46,8,'#8a6646');RR(-W,1256,W*3,900,0,'#6a4a30');
    // quien escucha
    G(300,900,.05*k,1.12,()=>{busto(0,0,1,{ro:'#e0982c',mx:.85,my:.35,ab:t<g?.62:1,boca:t<g?-.1:1,sorpresa:k,cejas:-.2,resp:osc(t,.25)});T('M-104,-6 C-120,-190 120,-190 104,-6','#17122b',18);for(const i of[-1,1])RR(i*112-24,-36,48,86,20,'#d8324a')});
    RR(-W,1210,W*3,46,8,'#8a6646');RR(-W,1256,W*3,900,0,'#6a4a30');G(470,1160,0,1,()=>{RR(-40,-40,80,92,12,'#fffaf0');c.beginPath();c.arc(50,4,22,-1.4,1.4);T2('#fffaf0',12);corazon(0,10,.3);for(let i=0;i<2;i++)T(`M${-14+i*28},-56 q${12*osc(t,.6,i*.3)},-26 0,-52`,'rgba(255,255,255,.45)',8)});
    if(t>g)for(let i=0;i<3;i++){const q=[22.62,23.12,23.55][i],u=(t-q)/.8;if(u>0&&u<1){c.beginPath();c.arc(800,985,60+230*u,0,TAU);T2(`rgba(125,255,184,${.7*(1-u)})`,7)}}});if(t>g)letrero('¡AQUÍ SIGUE!',545,655,-.05,pop(g+.08,t,.22),0,'#1fa35b')}
// ---------- 8. tu tambien le escribes ----------
function cuarto(t,cielo){fondo([[0,'#2c2466'],[1,'#4a3a8c']]);RR(-W,1480,W*3,900,0,'#3a2a5c');RR(-W,1480,W*3,20,0,'#6a5296');ventana(700,520,520,560,cielo)}
const G8=[[24.35,'hola','¡HOLA!'],[25.45,'','BUENOS DÍAS ☀'],[26.31,'','¿LLEGASTE BIEN?']];
function tuyo(t,o={}){chibi(270,1640,1.9,{mx:.6,my:-.5,boca:.6,resp:osc(t,.3),manoD:[104,-262],...o});G(270+104*1.9,1640-262*1.9-40,.12,.62,()=>tel(0,0,1,0,()=>{for(let i=0;i<4;i++)RR(-10-60*(i%2)*0,-150+i*70,96,46,16,'#4f8fe0')},{luzp:.6}))}
function e8(t){const q=t<25.3?0:t<26.2?1:2;CAM(540,960,lp(1.07,1.0,sal(li(S7,24.5,t))),0,()=>{cuarto(t,()=>{fondo([[0,'#0b0d36'],[1,'#7a3f8c']],900);estrellas(90,83,t,800,1);if(t>24.2)luz(700,300,260,'255,220,170',.3)});tuyo(t,{my:-.6-.2*osc(t,.5),boca:.9});
    for(const[a,,s]of G8){const u=li(a+.42,a+1.35,t),x=lp(620,740,ent(u)),y=lp(930,330,ent(u)),k=lp(1,.10,ent(u));if(t<a||u>=1)continue;const w=.98*pop(a,t,.2)*k;chat(x,y,s,w,1,s.length>12?48:54,{cola:u>0?null:[-120,70]})}
    for(const[a]of G8){const u=(t-a-1.33)/.4;if(u>0&&u<1)destello(740,330,2.4*Math.sin(Math.PI*u),1,'#ffd0dc')}})}
// ---------- 9. un dia entero por un ok ----------
function e9(t){const d=kf(t,[[27.4,0],[29.35,1,'l']]),ok=30.02,so=(a)=>[700+330*Math.cos(Math.PI*(1-a)),760-420*Math.sin(Math.PI*a)];const luzd=Math.max(0,Math.sin(Math.PI*clamp((d-.12)/.46)));CAM(540,960,1.0+.05*ss(29.3,S9,t),0,()=>{cuarto(t,()=>{fondo([[0,mz('#0b0d36','#4fa8e8',luzd)],[1,mz('#7a3f8c','#bfe8ff',luzd)]],900);estrellas(90,83,t,800,1-luzd);const a=clamp((d-.10)/.5);if(a>0&&a<1){const p=so(a);luz(p[0],p[1],300,'255,230,150',.8);O(p[0],p[1],60,60,'#ffe14f')}const b=clamp((d-.62)/.5);if(b>0){const p=so(b);luz(p[0],p[1],200,'230,226,255',.5);O(p[0],p[1],50,50,'#f6efd6');O(p[0]+18,p[1]-8,8,8,'#dccfa8')}});c.fillStyle=`rgba(255,226,150,${.16*luzd})`;c.fillRect(-W,-H,W*3,H*3);
    const on=t>ok,tr=t>ok+.42;tuyo(t,{my:on?.2:-.35,mx:.75,ab:on?1:lp(1,.45,ss(28,29.4,t)),boca:tr?-.8:on?.8:lp(.3,-.5,d),sorpresa:on&&!tr?.9:0,cejas:tr?.9:0});if(t<29.4)for(let i=0;i<Math.floor(d*4.2);i++)G(70+i*74-(i>2?222:0),1720-(i>2?80:0),0,.9,()=>{RR(-26,-60,52,64,9,'#fffaf0');c.beginPath();c.arc(32,-30,14,-1.4,1.4);T2('#fffaf0',8)});
  });if(t>=29.36){e9b(t);return}
  if(t<29.6){const H_=Math.floor(24*kf(entero(t),[[27.4,0],[29.35,1,'l']])+.001);const k=pop(27.34,t,.2)*(1-ss(29.42,29.6,t));G(250,330,0,k,()=>reloj(0,0,120,d*TAU*2,d*TAU*24));G(250-540,0,0,1,()=>{if(k>0)texto(H_+' H',540,540,74,'#fff',{bor:'#17122b',gb:14})})}}
function e9b(t){const ok=30.02,k=sal(li(29.36,29.62,t));CAM(540,960,lp(1.12,1,k)+.10*ss(ok+.1,S9,t),.0,()=>{fondo([[0,'#1a1440'],[1,'#3a2a6e']]);luz(540,900,900,'120,170,255',.35);RR(130,150,820,1700,96,'#0d0b26');RR(160,180,760,1640,70,'#eef4ff');RR(420,204,240,40,20,'#0d0b26');RR(160,262,760,120,0,'#dbe7fb');O(250,322,42,42,'#ffd0dc');corazon(250,328,.42);RR(320,298,220,22,11,'#8fa6d0');RR(320,336,130,16,8,'#b4c4e2');
    const m=(y,w,s)=>{RR(890-w,y,w,104,40,'#4f8fe0');texto(s,890-w/2,y+68,46,'#fff')};m(440,240,'¡Hola!');m(570,400,'Buenos días ☀');m(700,430,'¿Llegaste bien?');texto('hace 24 horas',880,850,32,'#8fa6d0',{al:'right',w:700});
    if(t<ok){const a=pop(29.6,t,.2);G(290,960,0,a,()=>{RR(-90,-50,180,100,46,'#fff');for(let i=0;i<3;i++)O(-44+i*44,-10*Math.max(0,osc(t,2.4,-i*.16)),13,13,'#8fa6d0')})}else{const a=pop(ok,t,.22);G(270,960,0,a,()=>{RR(-80,-54,190,108,44,'#fff');texto('ok.',12,18,56,'#17122b')})}
    c.fillStyle=`rgba(13,11,46,${.45*ss(ok+.2,S9,t)})`;c.fillRect(-W,-H,W*3,H*3);if(t>ok+.12){G(270,960,0,1,()=>{RR(-80,-54,190,108,44,'#fff');texto('ok.',12,18,56,'#17122b')})}})}
// ---------- 10. ella ya va muy lejos ----------
const EL=[770,430];
function e10(t){const cy=kf(t,[[S9,960],[31.25,820],[32.3,-1500,'s'],[33.3,-1600]]),z=kf(t,[[S9,1.05],[31.2,1],[32.4,1.0],[33.3,.93]]);CAM(540,cy,z,0,()=>{fondo([[0,'#0b0d36'],[.6,'#2a2170'],[1,'#7a3f8c']],1500);c.fillStyle=grad(0,-2600,0,500,[[0,'#04051a'],[.7,'#0d0b34'],[1,'rgba(13,11,52,0)']]);c.fillRect(-W,-4200,W*3,4700);c.save();c.translate(0,-2700);estrellas(330,71,t,3900,1);c.restore();
    PLA.marte(250,-120,54);PLA.jupi(900,-420,150);PLA.satu(230,-820,86);PLA.nept(880,-1080,60);
    camino('M540,1100 Q420,200 560,-500 T700,-1700',t*3,.65);
    RR(-W,1330,W*3,1200,0,'#3a2a5c');RR(-W,1330,W*3,30,0,'#6a5296');chicoEspalda(540,1360,1.5,t);const u=ss(30.95,32.35,t);if(t<33.2){const x=lp(540,lp(470,690,u),ss(0,.3,u)),y=lp(760,-1590,u);sobre(x,y,lp(.9,.62,u),.1*osc(t,1.2),t,{mx:.2,my:-.9,boca:lp(.7,-.4,ss(32,32.8,t)),ab:lp(1,.6,ss(32.3,33,t))})}
    const e=ss(32.0,33.25,t),x=lp(720,800,e),y=lp(-1800,-2030,e),s=lp(.62,.30,e);luz(x,y-130*s,340*s+60,'255,236,200',.65);chibi(x,y,s,{ella:1,dir:1,mx:.95,my:-.2,boca:.2,paso:t*7,anda:1})})}
function negro(t){c.fillStyle='#000';c.fillRect(0,0,W,H);const k=1-li(CORTE,CORTE+.24,t);if(k>0){luz(782,520,150*k,'255,236,200',.9*k);O(782,520,7*k+1,7*k+1,'#fff6d8')}}
const ESC=[[0,S1,e1],[S1,S2,e2],[S2,S3,e3],[S3,S4,e4],[S4,S5,e5],[S5,S6,e6],[S6,S7,e7],[S7,S8,e8],[S8,S9,e9],[S9,CORTE,e10]];
const RAP=[[0,.4],[1.5,2.8],[6.9,8.4],[9.5,13.2],[31,32.5]];
const BARR=[[S3,1],[S6,1],[S7,1]];
