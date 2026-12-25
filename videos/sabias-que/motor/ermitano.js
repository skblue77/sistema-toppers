// EL CANGREJO ERMITANO. SUB y FR (tiempos de la voz) vienen de voz_ermitano.js
const S1=4.58,S2=7.72,S3=9.76,S4=11.7,S5=13.3,S6=16.08,S7=19.32,S8=22.15,S9=24.48,S10=28.2,S11=30.22;
const CO={r:['#e8707f','#b9465a','#ffd3c4'],a:['#5aa7d8','#2f78ad','#d3efff'],v:['#58b98a','#2f8a62','#d6f7e2'],m:['#a77bd6','#7549ab','#ecdcff'],n:['#f0a14a','#c97420','#ffe6bd'],g:['#d9c9a8','#ad9a74','#fff6df']};
// ---------- concha: el suelo queda en y=95; la boca mira a la derecha ----------
function concha(x,y,s,k,{vacia=0,rot=0,dir=1,boca=1}={}){const[a,b,d]=CO[k];G(x,y-95*(typeof s=='number'?s:s[1]),rot,typeof s=='number'?[s*dir,s]:[s[0]*dir,s[1]],()=>{F('M84,62 C122,-10 84,-104 -6,-108 C-70,-110 -118,-78 -176,-92 C-168,-28 -136,52 -62,84 C-10,106 60,102 84,62Z',a);F('M84,62 C60,102 -10,106 -62,84 C-136,52 -168,-28 -176,-92 C-150,-30 -100,30 -40,48 C10,62 60,66 100,10 C98,30 94,46 84,62Z',b);
  T('M-10,-108 C-64,-60 -64,30 -20,95 M-72,-98 C-112,-60 -112,10 -88,68 M-122,-88 C-144,-62 -146,-30 -134,8',d,9);T('M20,-88 C50,-80 70,-56 76,-28','rgba(255,255,255,.55)',11);
  if(boca){O(62,34,46,60,d,-.18);O(66,36,35,49,vacia?'#2a1a3e':b,-.18)}})}
// ---------- cangrejo ermitano: y es el suelo ----------
function ermi(x,y,s,t,{k='r',ks=1,desnudo=0,dir=1,anda=0,mx=.3,my=0,boca=.7,ab=1,sorp=0,cejas=0,salto=0,num=0,lupa=0,maleta=0,adentro=0,apretado=0,ph=0,brazo=0}={}){G(x,y-salto,0,[s*dir,s],()=>{const c1='#f2703a',c2='#d1522a',p=anda?t*anda+ph:0,b=anda?6*Math.abs(Math.sin(p)):4*osc(t,.45,ph);
  if(!desnudo)concha(0-(apretado?6:0),-b*.6,ks,k,{rot:-.03*osc(t,.45,ph)});else{F('M70,-66 C20,-110 -70,-90 -96,-40 C-108,-14 -84,0 -60,-10 C-30,-24 20,-10 70,-20Z','#ffb39a');T('M-6,-92 Q-20,-56 -6,-22 M-46,-82 Q-60,-50 -50,-18','rgba(190,70,50,.35)',6)}
  const q=ks*62*(desnudo?0:1)+(desnudo?70:0),cy=-60*Math.min(1.15,Math.max(.8,ks));
  G(q,cy-b*.6,0,1+.0*sorp,()=>{const e=1-adentro*.45;for(let i=0;i<3;i++){const w=anda?16*Math.sin(p+i*2.1):0,up=anda?Math.max(0,10*Math.cos(p+i*2.1)):0;T(`M${8+i*17},24 Q${24+i*24+w*.5},${20-up} ${20+i*30+w},${-cy-3-up+b*.6}`,c2,12)}
    if(apretado){O(30,14,58,50,c1);T('M-6,46 Q30,66 66,46','#ffb39a',9)}
    O(36,4,50*e,42*e,c1);O(36,14,36*e,26*e,'#ff8f5c');
    for(const i of[-1,1]){const ex=36+i*21,ey=-66+(sorp?-10:0);T(`M${36+i*13},-26 L${ex},${ey+14}`,c1,11);O(ex,ey,21*(1+.2*sorp),23*(1+.2*sorp)*Math.max(.12,ab),'#fff');if(ab>.25){O(ex+mx*8,ey+my*8,10,11,'#17122b');O(ex+mx*8+3,ey+my*8-4,3.4,3.4,'#fff')}if(cejas)T(`M${ex-16},${ey-30+(i<0?1:-1)*cejas*8} L${ex+16},${ey-30-(i<0?1:-1)*cejas*8}`,'#7a2a14',6)}
    if(sorp>.5)O(38,16,8,10,'#7a2418');else T(`M22,${14-boca*4} Q38,${14+boca*16} 54,${14-boca*4}`,'#7a2418',6);for(const i of[-1,1])O(36+i*32,8,8,5,'rgba(220,40,50,.45)');
    // pinza
    G(76,20,-.25-.12*osc(t,.9,ph)-brazo,1,()=>{T('M-10,6 L24,8',c2,14);F('M20,-12 C40,-44 86,-40 96,-12 C80,-10 66,-6 58,4 C70,8 84,14 92,22 C70,44 26,38 20,14Z',c1);
      if(num)G(70,-6,.25+brazo,[dir,1],()=>{RR(-34,-86,68,80,10,'#fffaf0','#d8c7a4',4);texto(String(num),0,-28,54,'#c9263f')});
      if(lupa)G(74,-6,.2,1,()=>{T('M0,8 L0,-20','#7a4a2a',12);O(0,-60,42,42,'#5b6286');O(0,-60,32,32,'rgba(190,235,255,.95)');T('M-14,-74 Q0,-86 14,-74','#fff',6)})})});
  if(maleta)G(-132*ks-20,0,0,1,()=>{RR(-46,-66,92,66,12,'#8a5a34');RR(-46,-42,92,10,2,'#6a4224');T('M-18,-66 Q0,-90 18,-66','#6a4224',9);O(-20,-26,9,9,'#ffd34f');O(18,-22,9,9,'#5ec8e8')})})}
function playa(t,{tarde=0,noche=0,mar=1040,arena=1240}={}){const h=(a,b,c_)=>mz(mz(a,b,tarde),c_,noche);fondo([[0,h('#4db8ee','#5a4ba0','#0b0d36')],[.5,h('#a5e2f7','#f08a7a','#2a2170')],[.62,h('#dff5f7','#ffc88a','#4d3a8c')]],1700);
  const sx=lp(840,300,tarde),sy=lp(300,860,tarde);if(noche<1){luz(sx,sy,460,'255,244,190',.7*(1-noche));O(sx,sy,84,84,h('#fff6c9','#ffe08a','#ffffff'))}
  if(noche>0){c.save();c.globalAlpha=noche;estrellas(80,59,t,900,1);O(820,320,64,64,'#fdf3cf');c.restore()}
  if(tarde<.6&&noche<.5)for(const[x,y,s,v]of[[220,360,.9,9],[700,520,.6,14],[1100,250,.7,6]]){const X=((x+t*v+300)%1700)-300;c.globalAlpha=(1-tarde)*(1-noche);O(X,y,90*s,34*s,'#fff');O(X-50*s,y+8*s,60*s,28*s,'#fff');O(X+60*s,y+10*s,64*s,26*s,'#fff');O(X,y-24*s,46*s,34*s,'#fff');c.globalAlpha=1}
  c.fillStyle=grad(0,mar,0,arena+60,[[0,h('#1f8fc9','#5a5ab0','#141a5a')],[1,h('#59cbe0','#d98a9a','#2a3a8c')]]);c.fillRect(-W*2,mar,W*5,arena-mar+90);for(let i=0;i<14;i++){const y=mar+14+az(i,401)*150,x=((az(i,402)*1500+t*(14+20*az(i,403)))%1500)-200;RR(x,y,60+90*az(i,404),5,3,'rgba(255,255,255,.4)')}
  c.fillStyle=h('#f6dca6','#e8b088','#4d4080');c.beginPath();c.moveTo(-W,2600);const o=26*osc(t,.16);for(let x=-W;x<=2*W;x+=30)c.lineTo(x,arena+16*Math.sin(x*.006+1)+o*.5);c.lineTo(2*W,2600);c.fill();c.beginPath();for(let x=-W;x<=2*W;x+=30)c.lineTo(x,arena-6+16*Math.sin(x*.006+1)+o*.5);T2(`rgba(255,255,255,${.85-.4*noche})`,13);
  for(let i=0;i<34;i++)O(az(i,411)*1500-200,arena+70+az(i,412)*620,3+3*az(i,413),2+2*az(i,413),h('#e2bf80','#cf9270','#3d3270'))}
const palma=(x,y,s,t)=>G(x,y,0,s,()=>{T('M0,0 C-10,-160 30,-320 90,-440','#a8743f',40);T('M-14,-60 l30,8 M-8,-140 l32,8 M4,-220 l32,10 M26,-300 l30,12','#8a5a2c',7);for(let i=0;i<6;i++)G(92,-440,-2.7+i*.62+.05*osc(t,.3,i*.2),1,()=>F('M0,0 C80,-60 190,-50 250,40 C170,10 80,20 0,0Z',i%2?'#3fae62':'#2f9350'))});
const poste=(x,y,s=1)=>G(x,y,0,s,()=>{O(0,0,34,10,'#8a6a1c');RR(-7,-170,14,170,5,'#e0a92e');O(0,-176,15,15,'#ffd34f')}),soga=(x0,x1,y,s=1)=>T(`M${x0},${y-160*s} Q${(x0+x1)/2},${y-90*s} ${x1},${y-160*s}`,'#c9263f',14*s);
const renta=(x,y,s,rot,txt='SE RENTA',k=1)=>{if(k>0)G(x,y,rot,s*k,()=>{RR(-8,0,16,120,3,'#8a5a34');RR(-118,-70,236,84,12,'#fffaf0','#c9263f',8);texto(txt,0,-14,40,'#c9263f')})};
const FILA=[['r',1.12,1],['a',.88,2],['v',.68,3],['m',.52,4]];
// ---------- 1. una fila... para cambiar de casa ----------
function e1(t){const X=kf(t,[[0,1560],[.9,1440],[2.8,240],[3.45,-60],[4.6,-80]]),q=sacude(t,3.25,8,8);CAM(540+q[0],1120+q[1],1.0,0,()=>{G(-X*.0,0,0,1,()=>playa(t));const d=-X+0;palma(1500+d*.8,1300,1.1,t);
    // la casa nueva, al frente de la fila
    const hx=250+d*1-(-80)*1-60;concha(hx,1420,2.15,'n',{vacia:1,dir:1});renta(hx-40,860,1.35,-.04,'SE RENTA',pop(3.2,t,.25));
    FILA.forEach(([k,s,n],i)=>{const x=hx+[480,960,1370,1700][i],j=t>2.0&&t<2.9?26*Math.max(0,Math.sin((t-2-.12*i)*9)):0;ermi(x,1430,s*1.5,t,{k,num:n,dir:-1,ph:i*.7,salto:j,mx:.5,my:-.1,boca:.8})});
    for(let i=0;i<6;i++)poste(hx+290+i*300,1520);for(let i=0;i<5;i++)soga(hx+290+i*300,hx+590+i*300,1520)});
  const n=t<.95?4:t<1.5?3:t<2.1?2:1;G(800,470,0,pop(.9,t,.25)*(1-ss(3.15,3.3,t)),()=>{RR(-190,-110,380,220,26,'#17122b','#5b6286',8);texto('TURNO',0,-40,48,'#ffd34f');texto(String(n),0,82,120,'#7dffb8')});
  pastilla('¿SABÍAS QUE…?',250,pop(-.12,t,.35)*(1-ss(2.3,2.5,t)))}
// ---------- 2. concha prestada ----------
function e2(t){const k=pop(6.2,t,.28);CAM(540,1120,lp(1.1,1,sal(li(S1,5.1,t))),0,()=>{playa(t);palma(60,1290,1.0,t);const w=ss(S1,5.5,t);ermi(lp(200,480,w),1370,2.0,t,{k:'r',anda:t<5.5?14:0,mx:.5,my:t>6.2?-.1:0,boca:1,ab:(t>5.75&&t<5.85)||(t>7.2&&t<7.3)?.1:1,brazo:t>5.6?.25+.2*osc(t,2):0});
    if(k>0)G(420,1000,.25+.12*Math.sin((t-6.2)*7)*Math.exp(-(t-6.2)*1.6),k,()=>{T('M0,-60 L0,0','#5b4a5e',6);RR(-160,0,320,118,18,'#ffd34f','#fffaf0',7);O(0,22,9,9,'#5b4a5e');texto('PRESTADA',0,86,50,'#7a1f38')})})}
// ---------- 3. crece y busca otra ----------
function e3(t){if(t<8.76){const g=kf(t,[[7.85,1],[8.1,1.14],[8.2,1.12],[8.4,1.3],[8.7,1.32]]),q=sacude(t,8.4,8,9);CAM(540+q[0],1110+q[1],1.06,0,()=>{playa(t);G(430,1370,0,2.0,()=>{concha(0,0,1,'r',{});if(t>8.38)T('M-30,-190 L-10,-150 L-34,-120 L-14,-84','#7a2438',7);G(0,0,0,1,()=>0)});G(430+2*(62-62*g*.62-24),1370,0,1,()=>ermi(0,0,2.0*g,t,{k:'r',ks:.001,apretado:1,mx:.2,my:.3,boca:-.6,sorp:t>8.4?1:0,cejas:.7,ab:t>8.1&&t<8.4?.35:1}));});
      if(t>8.4)letrero('NO CABE',760,820,.06,pop(8.42,t,.2),0,'#c9263f');return}
    const X=lp(0,520,ss(8.85,9.7,t));CAM(540,1100,1,0,()=>{playa(t);[['a',.75,420],['v',1.0,760],['g',.62,1090],['n',1.5,1420]].forEach(([k,s,x],i)=>{concha(x-X+60,1300,s*1.25,k,{vacia:1});renta(x-X+60,1300-254*s-66,.8,.05*(i%2?1:-1),'SE RENTA')});ermi(330+20*osc(t,1),1480,1.45,t,{desnudo:0,ks:.72,k:'r',anda:16,lupa:1,brazo:.35,mx:.8,my:-.3,boca:.3})})}
// ---------- 4. muy grande ----------
function e4(t){const e=ss(9.95,10.35,t),d=t>10.45,q=sacude(t,10.78,10,8);CAM(540+q[0],1080+q[1],lp(1.04,1.1,ss(10.7,S4,t)),0,()=>{playa(t);concha(470,1390,3.6,'n',{vacia:1,rot:d&&t<10.8?.03*Math.sin(t*30):0});
    if(!d)ermi(lp(1000,790,e),1400-0,.85,t,{desnudo:1,dir:-1,anda:t<10.35?18:0,mx:.4,my:-.6,boca:1,salto:120*Math.sin(Math.PI*ss(10.2,10.45,t))});
    else{for(const i of[-1,1]){const bx=705+i*34,by=1190+6*osc(t,1.1,i*.1),ab=t>11.1&&t<11.2?.1:1;T(`M${705+i*18},1290 L${bx},${by+20}`,'#f2703a',13);O(bx,by,28,31*ab,'#fff');if(ab>.5)O(bx+6*osc(t,.9),by+3,13,14,'#17122b')}T('M690,1300 Q705,1290 722,1300','#7a2418',7);for(let i=0;i<3;i++){const u=((t*1.2+i/3)%1);c.beginPath();c.arc(700,1240,90+90*u,-.9,.6);T2(`rgba(255,255,255,${.5*(1-u)})`,7)}}});
  if(t>10.7)letrero('¡MUY GRANDE!',540,470,-.04,pop(10.78,t,.22),0,'#c97420')}
// ---------- 5. espera ----------
function e5(t){const v=li(12.3,13.25,t),ta=ss(12.4,13.2,t);CAM(540,1130,lp(1.0,1.08,ss(S4,S5,t)),0,()=>{playa(t,{tarde:ta});palma(960,1270,1.1,t);concha(300,1360,2.3,'n',{vacia:1});ermi(700,1470,1.35,t,{k:'r',ks:.85,maleta:1,mx:t<12.3?-.6:.2+.5*osc(t,.7),my:-.2,boca:t<12.4?.2:-.1,ab:t>12.95?.5:1});
    G(860,820,0,1.0*pop(12.2,t,.22),()=>reloj(0,0,120,TAU*(.12+v*.75),TAU*v*9))});letrero('ESPERA',330,520,-.05,pop(12.12,t,.22),0,'#2f78ad')}
// ---------- 6. llegan otros, por tamaño ----------
const LL=[['m',.52,3,13.45],['a',1.0,0,13.85],['g',.40,4,14.2],['v',.76,1,14.5],['n',.64,2,14.8]],PX=[405,625,795,935,1045];
function e6(t){const o=ss(15.2,15.7,t);CAM(540,1120,1,0,()=>{playa(t);concha(60,1330,2.5,'n',{vacia:1});ermi(230,1420,1.3,t,{k:'r',num:1,dir:-1,mx:t>13.6&&t<14.6?-.9:.4,my:0});LL.map((q,i)=>[...q,i]).sort((a,b)=>b[1]-a[1]).forEach(([k,s,p,t0,i])=>{const a=PX[i]+10,b=PX[p],u=sal(li(t0,t0+.55,t)),x=lp(1300,lp(a,b,o),u),mv=(t<t0+.55)||(o>0&&o<1);ermi(x,1430+(i-2)*0,s*1.2,t,{k,dir:-1,anda:mv?22:0,ph:i,num:t>15.65?p+2:0,salto:Math.abs(b-a)>30?120*Math.sin(Math.PI*o)*(i%2?1:.5):0,mx:.5,boca:.8})});
    if(t>15.68){const k=ss(15.68,15.95,t);c.save();c.setLineDash([22,16]);T(`M250,${1030} L${lp(250,1080,k)},${lp(1030,1290,k)}`,'#c9263f',10);c.restore()}});
  if(t>15.2)letrero('POR TAMAÑO',640,820,.14,pop(15.36,t,.22),0,'#1fa35b')}
// ---------- 7. se cambia el primero, se cambian todos ----------
const TS=[17.1,18.05,18.27,18.49,18.71,18.93],GR=[['n',1.55],['r',1.18],['a',.96],['v',.76],['m',.58],['g',.44]];   // conchas, de mayor a menor
const XC=[130,470,700,870,1000,1100];
function e7(t){const ap=li(16.2,17.0,t),q=[0,0];for(const z of TS){const s=sacude(t,z+.2,7,13);q[0]+=s[0];q[1]+=s[1]}CAM(540+q[0],1120+q[1],t<17.0?lp(1.35,1.3,ap):lp(1.3,.94,ss(17.35,17.8,t)),0,()=>{const cx=t<17.8?lp(-170,0,ss(17.35,17.8,t)):0;G(-cx,t<17.8?-60*(1-ss(17.35,17.8,t)):0,0,1,()=>{playa(t);GR.forEach(([k,s],i)=>{const done=i<6&&t>=TS[i]+.2;concha(XC[i],1430,s*1.2,k,{vacia:1,dir:i?-1:1})});
      for(let j=0;j<6;j++){const u=li(TS[j],TS[j]+.2,t),s=GR[Math.min(5,j+1)][1]*1.2,sN=GR[j][1]*1.2,x0=j<5?XC[j+1]:1190,x=lp(x0,XC[j],u),jj=150*Math.sin(Math.PI*u);const ks=u>=1?GR[j]:j<5?GR[j+1]:null;const sc=lp(j<5?s:sN*.8,sN,u);if(j==5&&t<TS[5]-.3)continue;if(u>0&&u<1)ermi(x,1430,sc*.95,t,{desnudo:1,dir:-1,salto:jj,sorp:1});else if(ks)ermi(x,1430,ks[1]*1.2,t,{k:ks[0],dir:j==0&&u>=1?1:-1,mx:.5,boca:u>=1?1.1:.5,cejas:0,ph:j,salto:u>=1?18*Math.abs(Math.sin((t-TS[j])*9))*Math.exp(-(t-TS[j]-.2)*3):0});else ermi(lp(1250,x0,ss(TS[5]-.3,TS[5],t)),1430,.42,t,{desnudo:1,dir:-1,anda:24});if(t>TS[j]+.2)chispa(XC[j]+20,1300-60*GR[j][1],t,TS[j]+.2,1.0+GR[j][1]*.6,'#fff3c4')}
      })});
  for(let j=0;j<6;j++){const a=t-TS[j]-.16;if(a>0&&a<.34)G(XC[j]*.86+90,960-90*(j%2)-120*a,-.1+.08*j,pop(TS[j]+.16,t,.12)*(1-ss(.24,.34,a)),()=>texto('¡CLAC!',0,0,j?84:130,'#ffd34f',{bor:'#17122b',gb:22}))}}
// ---------- 8. la ultima, vacia ----------
function e8(t){const z=kf(t,[[S7,2.0],[20.9,1.55],[S8,1.0]]);CAM(540,lp(1290,1020,ss(20.6,S8,t)),z,0,()=>{playa(t,{tarde:ss(19.4,21,t)});for(let i=0;i<9;i++)O(600+i*70,1452+8*(i%2),9,5,'rgba(120,80,60,.35)');concha(540,1430,.62,'g',{vacia:1,rot:.02*osc(t,.3)});
    if(t>20.6){const u=li(20.6,22.2,t),x=lp(-250,1300,u);G(x,1400-70*Math.abs(Math.sin(u*9)),u*16,.8,()=>{for(let i=0;i<9;i++)G(0,0,i*.7,1,()=>T(`M-60,${-20+i*4} Q0,${-60+i*13} 60,${20-i*4}`,'#8a6a3c',6))})}});letrero('VACÍA',540,560,-.03,pop(21.1,t,.24),0,'#7a5a3c')}
// ---------- 9. no se fue de un dia para otro ----------
function e9(t){const r=ss(23.25,23.9,t),z=lp(1.04,1.16,ss(22.9,S9,t));CAM(540,900,z,0,()=>{fondo([[0,'#3a2f6e'],[1,'#5a4a94']]);for(let i=0;i<9;i++)RR(-60+i*150,-200,70,2400,0,'rgba(255,255,255,.035)');luz(540,820,900,'255,226,160',.30);G(540,850,-.015,1,()=>{RR(-360,-460,720,900,20,'#a8743f');RR(-330,-430,660,840,10,'#7a5030');c.save();c.beginPath();c.rect(-300,-400,600,780);c.clip();fondo([[0,'#8fd3f5'],[1,'#ffe3c4']],500);O(-180,-270,56,56,'#fff6c9');c.fillStyle='#6fc27e';c.fillRect(-300,190,600,300);
      G(0,390,0,1,()=>{chibi(-85,0,1.16,{mx:.4,boca:1,manoD:[110,-150]});chibi(90,0,1.12,{ella:1,dir:-1,mx:lp(.4,-1,r),boca:lp(1,.3,r)})});
      // reflejo del vidrio: la fila
      if(r>0){c.save();c.globalAlpha=.62*r;c.fillStyle='rgba(20,14,60,.62)';c.fillRect(-300,-400,600,300);c.globalAlpha=r;for(let i=0;i<4;i++){const x=-215+i*140;G(x,-128,0,.60,()=>{chibi(0,0,1,i==1?{ella:1,dir:-1,mx:.4,boca:.6,manoD:[80,-230]}:{ro:'#8d93ab',dir:-1,mx:.3,boca:.2});RR(-36,-172,72,66,10,'#fffaf0');texto(String(i+1),0,-122,50,i==1?'#c9263f':'#5b6286')})}c.restore()}
      F('M-300,-400 L-60,-400 L-300,-40Z','rgba(255,255,255,.13)');F('M300,380 L300,120 L120,380Z','rgba(255,255,255,.10)');c.restore();O(0,-476,16,16,'#ffd34f')})});if(t>23.9)letrero('¿TURNO 2?',760,1270,.05,pop(23.92,t,.2),0,'#c9263f')}
// ---------- 10. ya estaba en la fila ----------
function e10(t){const a=ss(24.95,25.6,t)*(1-ss(26.55,27.2,t)),cx=lp(540,330,a),cy=lp(960,1140,a),z=lp(1.0,2.05,a);CAM(cx,cy,z,0,()=>{fondo([[0,'#c2557a'],[.6,'#f08a7a'],[1,'#ffc88a']],1500);luz(540,800,900,'255,240,200',.4);RR(-W,1540,W*3,900,0,'#7a3f5e');RR(-W,1540,W*3,16,0,'#a85a74');
    // brazo de ella, que pasa por detras
    T('M610,1210 Q430,1170 285,1190','#f6bf98',40);
    chibi(650,1660,1.7,{ella:1,dir:-1,mx:t<26.9?.7:-.6,my:t<26.9?0:-.1,boca:t>27.4?.9:.6,rot:-.05,tipo:t<24.9?'':'',cejas:t<26.9?0:-.3,manoI:[60,-120],ab:1});
    chibi(400,1660,1.8,{ella:0,mx:.4,my:0,boca:1,ab:.12,rot:.08,manoD:[126,-150],resp:osc(t,.3)});
    O(268,1192,26,26,'#f6bf98');G(232,1150,-.16+.03*osc(t,.6),1,()=>{RR(-86,-96,172,130,14,'#fffaf0','#d8c7a4',5);for(let i=0;i<5;i++)O(-86,-80+i*25,7,7,'#c2557a');texto('TURNO',0,-48,36,'#17122b');texto('2',0,24,72,'#c9263f')});for(let i=0;i<4;i++){O(262+i*2,1172+i*13,17,8,'#f6bf98')}});
  if(t>27.4){const k=pop(27.46,t,.24);globoT(700,470,'TE AMO',k*1.15,{px:78,ct:'#c9263f',cola:[-30,120]});for(let i=0;i<4;i++){const u=li(27.55+i*.1,28.4+i*.1,t);if(u>0)corazon(300+i*150,420-150*u,.4*Math.sin(Math.PI*Math.min(1,u*1.4+.05)))}}}
// ---------- 11. eras su hogar ----------
function casa(x,y,s,t,{l=1,techo=0,rotT=0,...o}={}){G(x,y,0,s,()=>{chibi(0,0,1,o);
  G(0,-178,0,1,()=>{for(const i of[-1,1]){RR(i*30-20,18,40,44,6,'#7a4a2a');RR(i*30-15,23,30,34,3,mz('#26305e','#ffe28a',l));T(`M${i*30},23 L${i*30},57 M${i*30-15},40 L${i*30+15},40`,'#7a4a2a',4);if(l>.3)luz(i*30,40,70,'255,220,120',.55*l)}RR(-17,74,34,50,[14,14,0,0],'#7a4a2a')});
  G(0,-412+techo,rotT,.92,()=>{RR(44,-104,30,70,3,'#a85a4a');F('M-132,34 L0,-96 L132,34Z','#d8573f');F('M0,-96 L132,34 L40,34Z','#b9432f');T('M-138,36 L138,36','#8a2f22',12);if(l>.6)for(let i=0;i<3;i++){const u=(t*.5+i/3)%1;c.globalAlpha*=1;O(60+26*u*Math.sin(i+t),-116-110*u,12+16*u,12+16*u,`rgba(255,255,255,${.6*(1-u)})`)}})})}
function e11(t){const l=ss(29.0,29.15,t)*(t<29.3?(Math.sin(t*50)>-.2?1:.9):1);CAM(540,960,lp(1,1.07,ss(S10,S11,t)),0,()=>{fondo([[0,'#141a4a'],[.7,'#3a2f7a'],[1,'#6a4a94']],1700);estrellas(80,61,t,1100,1);loma(1350,22,.6,'#2a3a5e');loma(1420,16,2.1,'#1f2c4a');if(l>0)luz(430,920,760,'255,214,120',.5*l);casa(400,1500,2.0,t,{l,techo:-900*(1-rebote(li(28.3,28.75,t))),mx:.7,my:0,boca:1,cejas:-.3,manoD:t>29.2?[96,-210+10*osc(t,2)]:undefined});
    chibi(860,1500,1.42,{ella:1,dir:-1,mx:.5,boca:.8,anda:0,resp:osc(t,.3)});RR(700,1492,330,42,10,'#c9263f');texto('BIENVENIDA',865,1525,34,'#ffe28a')});if(t>29.25)letrero('SU HOGAR',800,560,-.03,pop(29.3,t,.22),0,'#c97420')}
// ---------- 12. eras la concha ----------
function e12(t){const m=ss(30.5,30.75,t),ca=ent(li(31.55,31.85,t)),u=li(31.75,32.35,t),off=ss(31.85,32.0,t),mar=lp(1560,1190,ss(31.7,33.3,t)),fin=ss(32.85,33.3,t);CAM(540,1170,lp(1.04,1,ss(S11,30.8,t)),0,()=>{playa(t,{tarde:1,noche:ss(31.2,32.6,t)});
    // la siguiente casa
    casa(890,1480,1.0,t,{l:1,ro:'#8d93ab',mx:-.4,boca:.6});
    G(360,1640,0,1,()=>{concha(-10,40,2.55,'r',{vacia:1,rot:.02*osc(t,.3)});if(m<1){c.save();c.globalAlpha=1-m;casa(0,20,1.75,t,{l:1,mx:.4,boca:.8});c.restore()}
      if(m>0){c.save();c.globalAlpha=m;G(155,-175,0,1,()=>{const tr=ss(31.7,32.1,t);for(const i of[-1,1]){O(i*27,0,23,25*lp(1,.72,tr),'#fff');O(i*27+lp(9,8,tr),2+4*tr,11,12,'#17122b');T(`M${i*27-18},${-36+(i<0?1:-1)*8*tr} l36,${(i<0?-1:1)*12*tr}`,'#2c1c2a',8)}T(`M-18,${46} Q0,${lp(58,34,tr)} 18,46`,'#fff',7)});G(-30,-430+620*ca,1.2*ca,lp(1.5,1.3,ca),()=>{F('M-132,34 L0,-96 L132,34Z','#d8573f');F('M0,-96 L132,34 L40,34Z','#b9432f');T('M-138,36 L138,36','#8a2f22',12)});c.restore()}});
    // ella salta a la otra
    const x=lp(700,960,u),y=lp(1600,1530,u)-330*Math.sin(Math.PI*u);if(m>.4&&u<1)G(x,y,.25*Math.sin(Math.PI*u),1,()=>{chibi(0,0,lp(1.15,.95,u),{ella:1,mx:.8,boca:.8,anda:0,manoD:u>0?[80,-300]:undefined});G(-70,-40,0,.8,()=>{RR(-46,-66,92,66,12,'#8a5a34');T('M-18,-66 Q0,-90 18,-66','#6a4224',9)})});
    if(u>=1){chispa(925,1250,t,32.35,1.6,'#ffd34f');chibi(960,1530,.95,{ella:1,mx:.7,boca:1,resp:osc(t,.4)})}
    // la marea
    c.fillStyle=`rgba(30,50,130,.72)`;c.beginPath();c.moveTo(-60,2300);for(let x=-60;x<=1140;x+=30)c.lineTo(x,mar+380+18*Math.sin(x*.012+t*2.2));c.lineTo(1140,2300);c.fill();c.beginPath();for(let x=-60;x<=1140;x+=30)c.lineTo(x,mar+380+18*Math.sin(x*.012+t*2.2));T2('rgba(255,255,255,.75)',12);
    c.fillStyle=`rgba(4,4,20,${.75*fin})`;c.fillRect(-W,-H,W*3,H*3)})}
function negro(t){c.fillStyle='#000';c.fillRect(0,0,W,H);const k=1-li(CORTE,CORTE+.26,t);if(k>0){luz(910,1300,190*k,'255,214,120',.7*k)}}
const ESC=[[0,S1,e1],[S1,S2,e2],[S2,S3,e3],[S3,S4,e4],[S4,S5,e5],[S5,S6,e6],[S6,S7,e7],[S7,S8,e8],[S8,S9,e9],[S9,S10,e10],[S10,S11,e11],[S11,CORTE,e12]];
const RAP=[[1,3.3],[10.2,10.5],[15.2,15.7],[17.1,17.8],[18.05,19.15],[24.95,25.6],[26.55,27.2],[28.3,28.8],[31.55,32.35]];
const BARR=[[S1,1],[S3,1],[S5,1],[S8,1],[S10,1]];
