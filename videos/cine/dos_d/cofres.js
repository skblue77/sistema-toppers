// «El proximo si»: cofres de diseno propio (ciruela con bandas crema y cerradura redonda) y Nilo. Tiempos segun fortnite.wav.
const cofre=(x,y,s,ab=0,o={})=>G(x,y,o.r||0,s,()=>{const a=o.col||'#6a3f7c',b=o.col2||'#482a5a',cr='#f3dfb8',z=ab;
 if(!o.sinSombra)O(0,6,128,16,'rgba(10,6,28,.40)');
 if(z>.02){G(0,-96-70*z,0,1,()=>{c.scale(1,1-.55*z);F('M-112,6 L-112,-34 C-112,-88 -70,-104 0,-104 C70,-104 112,-88 112,-34 L112,6Z',b);F('M-96,6 L-96,-30 C-96,-76 -60,-90 0,-90 C60,-90 96,-76 96,-30 L96,6Z',mz(b,'#120820',.5));for(const e of[-1,1])R(e*78-10,-84,20,90,4,mz(cr,'#6a4a5a',.4))});
  F('M-112,-96 L112,-96 L96,-150 L-96,-150Z',mz(b,'#0a0414',.6));if(o.luz!==0){const l=o.luz??1;luz(0,-130,300*z,o.brillo||'255,214,120',.8*l*z);c.save();c.globalCompositeOperation='screen';c.fillStyle=gl(0,-96,0,-420,[[0,`rgba(${o.brillo||'255,226,150'},${.6*l*z})`],[1,`rgba(${o.brillo||'255,226,150'},0)`]]);c.beginPath();c.moveTo(-96,-100);c.lineTo(96,-100);c.lineTo(190,-420);c.lineTo(-190,-420);c.fill();c.restore()}}
 R(-116,-104,232,106,16,a);R(-116,-104,232,20,8,mz(a,'#ffffff',.18));R(-116,-22,232,24,12,b);for(const e of[-1,1])R(e*80-12,-104,24,106,4,cr);
 if(z<=.02){F('M-116,-98 L-116,-134 C-116,-186 -72,-200 0,-200 C72,-200 116,-186 116,-134 L116,-98Z',a);T('M-84,-168 C-60,-184 -30,-188 6,-188',mz(a,'#ffffff',.35),7);for(const e of[-1,1])F(`M${e*80-12},-98 L${e*80-12},-184 L${e*80+12},-178 L${e*80+12},-98Z`,cr);R(-116,-108,232,14,4,b)}
 O(0,-88,24,24,cr);O(0,-88,15,15,'#c9272f');O(0,-91,5,5,'#2a1020');R(-2.5,-90,5,12,2,'#2a1020')});
const moneda=(x,y,s,t)=>G(x,y,0,s,()=>{const k=Math.cos(t*3),w=Math.max(.12,Math.abs(k));luz(0,0,220,'255,214,110',.7);c.save();c.scale(w,1);O(0,0,70,70,'#c98a22');O(0,-3,64,64,'#ffd35a');O(0,-3,50,50,'#eeb23a');F('M0,-36 L9,-12 L34,-10 L15,6 L21,30 L0,17 L-21,30 L-15,6 L-34,-10 L-9,-12Z','#fff0b0');c.restore()});
const globo=(x,y,s,tx,mio)=>G(x,y,0,s,()=>{c.font='800 44px Montserrat';const w=c.measureText(tx).width+72;R(-w/2,-52,w,96,34,mio?'#c9272f':'#fff8ee');F(mio?`M${w/2-54},30 L${w/2-6},66 L${w/2-14},16Z`:`M${-w/2+54},30 L${-w/2+6},66 L${-w/2+14},16Z`,mio?'#c9272f':'#fff8ee');c.fillStyle=mio?'#fff':'#251a30';c.textAlign='center';c.fillText(tx,0,13);c.textAlign='left'});
const PN=[[[-34,-6],[-36,60],[-36,122]],[[34,-6],[36,60],[36,122]]];
// 1. un cofre entre miles
function muro(t,d){const k=t/d,e=ss(0,1,k);CAM={x:540,y:lp(1090,960,e),z:lp(1.5,1.0,e),r:lp(.02,-.008,k)};
 capa(.1,0,()=>{LL(0,0,0,H,[[0,'#0d0f2e'],[.5,'#1e1c52'],[1,'#120c2c']]);luz(540,700,900,'110,90,220',.35)});
 for(const [p,b,s,f,op] of [[.35,5,.26,0,.55],[.55,2,.40,1,.8]])capa(p,b,()=>{c.globalAlpha=op;const dx=232*s*1.32,dy=200*s*1.55,n=Math.ceil(1700/dx);for(let j=0;j*dy<1500;j++){const y=150+j*dy;R(-400,y+2,1900,10*s+4,2,'#2a2560');for(let i=0;i<n;i++)cofre(-300+i*dx+(j%2)*dx*.5,y,s,0,{sinSombra:1,col:mz('#4b3a7c','#6a3f7c',rn(i*7+j*3+f)),col2:'#2f2454'})}});
 capa(1,0,()=>{LL(0,1420,0,H,[[0,'#2c2358'],[1,'#0c0820']],-600,1500,2400,800);R(-600,1494,2400,12,0,'#6a55b0');
  O(540,1700,300,34,'rgba(4,2,20,.5)');
  conLuz(()=>G(540,1560,0,1.10,()=>persona('nilo',{t,espalda:1,cab:.03*osc(t,.3),piernas:PN,brazos:[[[-66,-168],[-106,-90],[-88,-6]],[[66,-168],[106,-90],[88,-6]]]})),{amb:'#a49ad8',luces:[[720,800,700,'255,214,120',.3]],bordes:[[7,8,'#ffe2a0',.9,4],[-6,3,'#7f8cff',.6,4]]})});
 capa(.8,0,()=>{const b=.6+.4*osc(t,.8);G(772,770,0,1,()=>{luz(0,-60,340,'255,214,120',.5+.3*b);cofre(0,0,.62,0,{sinSombra:1,col:'#d99a2e',col2:'#a86a1c'})})});
 capa(1.3,1,()=>polvo(t,34,'255,220,150',300,1700));return{brillo:.6,vin:.7,tono:['#7a6ad8','#5a3a6a']}}
// 8. los cofres traen mensajes de esa persona
function mensajes(t,d){const k=t/d;CAM={x:lp(505,575,ss(0,1,k)),y:lp(980,950,k),z:lp(.98,1.05,k),r:lp(-.012,.010,k)};const M=[[.1,285,690,'buenos días','255,190,200'],[1.6,835,730,'','150,220,255'],[2.9,560,470,'te extraño…','255,170,180']];
 capa(.15,0,()=>{LL(0,0,0,H,[[0,'#1a1238'],[.5,'#3a1f52'],[1,'#160c28']]);for(const [t0,x,y,,co] of M){const u=ss(t0,t0+.5,t);luz(x,y,700,co,.30*u)}});
 capa(.4,7,()=>{for(let i=0;i<16;i++)cofre((i%4)*330+30+(i%8>3?160:0),420+Math.floor(i/4)*250,.7,0,{col:'#3c2a5c',col2:'#261a40',sinSombra:1})});
 capa(.85,0,()=>{LL(0,1200,0,H,[[0,'#3a2456'],[1,'#120a22']],-600,1290,2400,1000);R(-600,1284,2400,10,0,'#8a62a8')});
 capa(1,0,()=>{const cs=[[185,1330],[895,1330],[540,1300]];M.forEach(([t0,x,y,tx,co],i)=>{const a=ss(t0,t0+.35,t),[cx,cy]=cs[i];cofre(cx,cy,i==2?.95:1.12,a,{brillo:co});if(a>0){const u=ss(t0+.1,t0+.7,t),yy=lp(cy-150,y,u)+10*osc(t,.35,i);c.save();c.globalAlpha*=u;if(tx)globo(x,yy,lp(.4,1.12,u),tx);else G(x,yy,.05,lp(.4,1,u),()=>{R(-128,-150,256,290,14,'#fff8ee');c.save();c.beginPath();c.rect(-108,-130,216,206);c.clip();LL(0,-130,0,80,[[0,'#ff9a7a'],[1,'#ffd9a0']],-108,-130,216,210);O(30,-30,36,36,'#fff3c8');F('M-108,40 C-50,0 10,50 108,20 L108,80 L-108,80Z','#7a4a8a');F('M-54,80 C-54,24 -42,6 -28,6 C-14,6 -2,24 -2,80Z','#3a2350');O(-28,-14,21,23,'#3a2350');c.restore();R(-60,96,120,12,6,'#d8c4b0')});c.restore()}});
  const m=t<1.6?[-.7,.1]:t<2.9?[.75,-.05]:[.05,-.8];O(540,1672,250,28,'rgba(6,2,18,.5)');
  conLuz(()=>G(540,1520,0,1.16,()=>persona('nilo',{t,mira:m,cara:m[0]*.7,boca:t>2.9?'oh':'sonrie',alza:.9,cejas:-.2,rubor:.6,ab:1.08,cab:m[0]*.05,piernas:PN,brazos:[[[-66,-168],[-116,-90],[-60,-70]],[[66,-168],[116,-90],[60,-70]]],encima:[0,1]})),{amb:'#c8b0e0',luces:[[540,1100,700,t<1.6?'255,190,200':t<2.9?'150,220,255':'255,170,180',.36]],bordes:[[0,10,'#ffe0d0',.9,4],[m[0]*9||6,3,'#ffb8c8',.7,4]]})});
 capa(1.3,1,()=>polvo(t,24,'255,200,210',400,1700));return{brillo:.65,vin:.65,tono:['#c86a9a','#4a2a6a']}}
// 11. adentro nunca hubo nada
function adentro(t,d){const k=t/d,e=ss(0,.95,k);CAM={x:540,y:960,z:1,r:.05*osc(t,.12)};
 capa(0,0,()=>{c.fillStyle='#07040f';c.fillRect(-900,-900,3000,4000)});
 capa(0,0,()=>{for(let i=11;i>=0;i--){const q=(i-e*1.6+.2),s=1/Math.max(.12,q*.42+.22),w=470*s,h=640*s,a=cl(1-q/11,0,1);if(q<-.35)continue;c.save();c.translate(540+30*Math.sin(i*.7+t*.3)*q*.3,900);c.strokeStyle=mz('#0d0820',i%2?'#7a4a8e':'#5a3872',a);c.lineWidth=64*s*.42;c.beginPath();c.roundRect(-w,-h,w*2,h*2,60*s);c.stroke();c.strokeStyle=`rgba(243,223,184,${.75*a*a})`;c.lineWidth=7*s*.5;c.beginPath();c.roundRect(-w*.93,-h*.93,w*1.86,h*1.86,54*s);c.stroke();c.restore()}luz(540,900,420,'150,120,220',.22)});
 capa(.2,0,()=>{const s=lp(.62,.78,e);O(540,1010+212*s,150*s,16*s,'rgba(0,0,0,.6)');conLuz(()=>G(540,1010+80*s,0,s,()=>persona('nilo',{t,mira:[.1*osc(t,.3),.35],baja:.4,boca:'triste',cejas:-.6,alza:.4,ab:.9,cab:.05,piernas:PN,brazos:[[[-66,-168],[-108,-90],[-92,-4]],[[66,-168],[108,-90],[92,-4]]]})),{amb:'#b0a0dc',luces:[[540,700,500,'243,223,184',.35]],bordes:[[0,8,'#f3dfb8',1,3]]})});
 capa(.6,1,()=>{for(let i=0;i<5;i++){const u=(t*.12+rn(i))%1;G(260+rn(i*3)*560,lp(300,1500,u),t*.8+i*2,.7+.5*rn(i),()=>{c.globalAlpha*=.7*Math.sin(u*Math.PI);R(-34,-22,68,44,12,'#fff8ee');T('M-18,-4 L18,-4 M-18,9 L6,9','#c9b0b8',5)})}});
 return{brillo:.5,vin:.9,tono:['#6a5ac8','#3a2a5a']}}

const BR=(a,b)=>[[[-66,-168],...a],[[66,-168],...b]],QUIETO=BR([[-108,-90],[-90,-6]],[[108,-90],[90,-6]]);
const SEN=[[[-34,-6],[-84,8],[-96,64]],[[34,-6],[84,8],[96,64]]];
// 2. la tienda
function tienda(t,d){const k=t/d;CAM={x:lp(430,650,ss(0,1,k)),y:lp(1010,930,k),z:lp(1.0,1.14,k),r:lp(-.02,.015,k)};
 capa(.12,0,()=>{LL(0,0,0,H,[[0,'#1b1546'],[.6,'#3a2a78'],[1,'#160e30']]);luz(540,620,900,'255,200,110',.28)});
 const cosas=[()=>{F('M-50,-60 L-20,-74 Q0,-58 20,-74 L50,-60 L70,-14 L46,-4 L42,60 L-42,60 L-46,-4 L-70,-14Z','#3fa7a0');T('M-18,-6 L18,-6 M-18,14 L10,14','#d8fff4',7)},()=>{F('M-60,20 C-60,-50 60,-50 60,20Z','#e0563f');F('M30,14 L104,26 L98,40 L20,32Z','#a83a2c');O(0,-36,8,6,'#ffd9a0')},()=>{R(-46,-54,92,112,26,'#5a78d8');R(-32,2,64,44,12,'#3c56ac');T('M-24,-54 C-24,-88 24,-88 24,-54','#3c56ac',10)},()=>{O(-36,0,32,30,'#251a40');O(36,0,32,30,'#251a40');T('M-6,-4 Q0,-12 6,-4 M-66,-6 L-86,-14 M66,-6 L86,-14','#ffd35a',9);O(-44,-10,9,7,'#fff');O(28,-10,9,7,'#fff')}];
 capa(.6,1.5,()=>{for(let j=0;j<3;j++)for(let i=0;i<6;i++){const x=-250+i*300,y=330+j*340,n=i+j*2,on=ss(.35+n*.16,.6+n*.16,t);R(x-116,y-130,232,280,24,mz('#1c1440','#6a4ea8',on));R(x-102,y-116,204,214,16,mz('#120c2c','#fff0cc',on*.92));if(on>0)luz(x,y,230,'255,226,150',.32*on);G(x,y-4,.06*osc(t,.5,n),.92,cosas[(i*3+j)%4],.25+.75*on);R(x-60,y+108,120,32,16,mz('#2a2058','#c9272f',on));c.fillStyle=`rgba(255,250,240,${on})`;c.font='900 26px Montserrat';c.textAlign='center';c.fillText('GRATIS',x,y+133);c.textAlign='left'}});
 capa(1,0,()=>{LL(0,1360,0,H,[[0,'#2c1f5a'],[1,'#0e081f']],-600,1430,2400,800);R(-600,1424,2400,10,0,'#a07ad0');O(540,1690,250,28,'rgba(6,2,18,.5)');
  conLuz(()=>G(540,1540,0,1.16,()=>persona('nilo',{t,mira:[.1*osc(t,.5),-.85],boca:'feliz',alza:1,cejas:.1,rubor:.7,ab:1.12,cab:.03*osc(t,.7),piernas:PN,brazos:BR([[-150,-140],[-140,-250+8*osc(t,1.2)]],[[150,-140],[140,-250+8*osc(t,1.2,1)]])})),{amb:'#c8b4ec',luces:[[540,760,760,'255,214,120',.5]],bordes:[[0,11,'#ffe6a8',1,4]]});
  moneda(540,lp(700,740,ss(0,.3,k))+14*osc(t,.6),lp(.4,1.7,ss(0,.18,k)),t+.2)});
 capa(1.3,1,()=>polvo(t,40,'255,226,140',300,1700));return{brillo:.75,vin:.6,tono:['#d8a060','#5a3a8a']}}
// 3. y otro, y otro
function otro(t,d){const k=t/d,A=[.3,1.62,2.72],n=t<1.35?0:t<2.45?1:2,am=ss(.5,1,k),cc=(a,b)=>mz(a,b,am);CAM={x:lp(500,590,k),y:lp(970,950,k),z:lp(1.0,1.16,ss(0,1,k)),r:lp(.012,-.014,k)};
 capa(.12,0,()=>{LL(0,250,0,1000,[[0,cc('#0a1034','#4a6ab0')],[.6,cc('#22307a','#e0a090')],[1,cc('#3a4a9a','#ffd9a0')]]);for(let i=0;i<40;i++)O(560+rn(i)*460,300+rn(i*3)*420,2.5,2.5,`rgba(255,255,255,${.8*(1-am)})`);G(830,lp(470,1000,ss(0,.55,k)),0,1,()=>O(0,0,46,46,'#fdf6dc'));G(760,lp(1080,800,ss(.6,1,k)),0,1,()=>{O(0,0,60,60,'#fff0c0');luz(0,0,420,'255,214,130',.7*am)})});
 capa(.5,0,()=>{c.save();c.beginPath();c.rect(-800,-400,2800,3000);c.roundRect(600,330,390,520,16);c.clip('evenodd');LL(0,0,0,H,[[0,cc('#1f1a48','#4a3a6a')],[1,cc('#141030','#2c2048')]],-800,-400,2800,3000);c.restore();const m=cc('#46387e','#8a6a90');for(const [x,y,w,h] of[[586,316,418,22],[586,842,418,30],[586,316,22,540],[982,316,22,540],[786,330,16,520]])R(x,y,w,h,5,m);
  G(270,520,0,1,()=>{O(0,0,96,96,'#120d2c');O(0,0,80,80,cc('#c8c0ea','#fff2d8'));for(let i=0;i<12;i++)G(0,0,i*TAU/12,1,()=>R(-3,-72,6,14,2,'#2a2040'));G(0,0,t*1.1,1,()=>R(-5,-42,10,50,5,'#2a2040'));G(0,0,t*13,1,()=>R(-3.5,-64,7,74,4,'#2a2040'));O(0,0,8,8,'#c9272f')})});
 capa(1,0,()=>{LL(0,1240,0,H,[[0,cc('#2a2060','#5a4070')],[1,'#0e0a22']],-600,1340,2400,900);const go=A.map(a=>ss(a,a+.18,t)*(1-ss(a+.72,a+.95,t))),b=Math.max(...go),ca=[.0,.35,.8][n];
  O(540,1650,260,28,'rgba(6,2,18,.5)');
  conLuz(()=>G(540,1470,0,1.22,()=>persona('nilo',{t,mira:[0,.75],baja:.5,boca:n==0?'sonrie':n==1?'recta':'triste',cejas:[.1,-.2,-.6][n],alza:1-ca,ab:[1.1,.9,.58][n]*(n==2&&Math.abs(t-3.9)<.1?.1:1),rubor:.4,cab:.06*ca+.02*osc(t,.6),piernas:PN,brazos:BR([[-120,-80],[-70,-26-26*b]],[[120,-80],[70,-26-26*b]]),encima:[0,1]})),{amb:cc('#a8a0e0','#e0c0c8'),luces:[[540,1500,560,'255,214,120',.55*b]],bordes:[[0,-9,'#ffe2a0',b,5],[8,4,cc('#8fa0ff','#ffc890'),.7,4]]});
  A.forEach((a,i)=>{const e=ss(a-.32,a-.04,t),s=ss(a+.92,a+1.2,t),x=lp(lp(1300,540,e),-260,i<2?s:0);if(t>a-.34&&x>-250){cofre(x,1640,1.22,ss(a,a+.18,t),{r:.05*(1-e),luz:1-ss(a+.35,a+.7,t)});const u=(t-a-.3)/1.1;if(u>0&&u<1)for(let q=0;q<7;q++)O(x+(rn(q+i)-.5)*190,1470-u*170*(.5+rn(q*3)),12+26*u,12+26*u,`rgba(200,190,220,${.20*(1-u)})`)}})});
 capa(1.3,1,()=>polvo(t,20,'220,210,255',400,1700));return{brillo:.6,vin:.6,tono:[am>.5?'#ffb890':'#6a6ad8','#4a3a7a']}}
// 4. el proximo si
function ojos(t,d){const k=t/d,p=.7+.3*osc(t,1.4);CAM={x:540,y:lp(985,955,k),z:lp(1.0,1.22,ss(0,1,k)),r:lp(.02,-.01,k)};
 capa(.2,0,()=>{LL(0,0,0,H,[[0,'#140e34'],[1,'#3a2140']]);luz(540,1700,1100,'255,190,90',.5*p)});
 capa(.4,14,()=>{for(let i=0;i<10;i++)cofre(60+(i%5)*250,360+Math.floor(i/5)*330,.8,0,{sinSombra:1,col:'#4b3a7c',col2:'#2f2454'})});
 capa(1,0,()=>{conLuz(()=>G(540,2010,0,3.7,()=>persona('nilo',{t,mira:[.05*osc(t,1.7),.25],boca:'oh',ab:1.14,alza:1,cejas:-.25,rubor:.3,brazos:QUIETO})),{amb:'#9a88cc',luces:[[540,1750,1100,'255,204,110',.62*p]],bordes:[[-12,0,'#ffe0a0',.7*p,7],[12,0,'#ffe0a0',.7*p,7]]});
  // el cofre reflejado en los ojos
  const y0=2010-306*3.7+6*3.7;for(const e of[-1,1])G(540+e*46*3.7,y0+16,0,.30,()=>{c.globalCompositeOperation='screen';cofre(0,60,1,.7,{sinSombra:1,col:'#c88a2e',col2:'#7a4a14'})},.85)});
 capa(1.5,8,()=>{for(let i=0;i<16;i++){const u=(rn(i*3.7)+t*.22)%1;O(rn(i*8.3)*1100,lp(2000,300,u),8+12*rn(i),8+12*rn(i),`rgba(255,214,120,${.4*Math.sin(u*Math.PI)})`)}});return{brillo:.7,vin:.75,tono:['#6a4ac8','#c87a3a']}}
// 5. lo quitaron
function quitaron(t,d){const k=t/d,q=1.68,u=cl((t-q)/1.2);CAM={x:lp(560,520,k),y:lp(900,980,ss(0,1,k)),z:lp(1.20,1.02,ss(0,1,k)),r:lp(-.012,.01,k)};
 capa(.15,0,()=>{LL(0,0,0,H,[[0,'#17133c'],[1,'#2a1c48']]);luz(540,560,800,'180,170,255',.25)});
 capa(.7,0,()=>{for(let i=0;i<9;i++)R(-300+i*220,-200,3,1700,0,'rgba(140,130,220,.10)');R(-600,1400,2400,14,0,'#4a3f8a');
  const hoja=(num,mes,rojo)=>{R(-230,-250,460,520,20,'#fffaf0');R(-230,-250,460,120,20,rojo);R(-230,-160,460,30,0,rojo);c.textAlign='center';c.fillStyle='#fff';c.font='900 62px Montserrat';c.fillText(mes,0,-168);c.fillStyle='#241a38';c.font='900 270px Montserrat';c.fillText(num,0,150);c.textAlign='left'};
  G(546,628,0,1,()=>R(-230,-250,460,520,20,'rgba(6,2,20,.45)'));G(540,610,0,1,()=>{hoja('6','DICIEMBRE','#6a5a9a');for(const e of[-120,120]){R(e-9,-292,18,70,9,'#c8c0e0')}});
  if(u<1)G(540+240*u*u+40*Math.sin(u*7),610+1100*u*u,u*1.4+.05*Math.sin(u*9),[1,1-.35*Math.sin(u*Math.PI)],()=>hoja('5','DICIEMBRE','#c9272f'),1-ss(.8,1,u))});
 capa(1,0,()=>{LL(0,1380,0,H,[[0,'#2a2058'],[1,'#0c081e']],-600,1440,2400,800);
  O(540,1690,250,28,'rgba(6,2,18,.5)');
  conLuz(()=>G(540,1540,0,1.16,()=>persona('nilo',{t,espalda:t<q+.3?1:0,mira:[0,-.4],boca:'oh',cejas:-.7,alza:1,ab:1.15,piernas:PN,cab:.02*osc(t,.4),brazos:t<q+.3?BR([[-108,-90],[-90,-6]],[[150,-150],[128,-262]]):QUIETO})),{amb:'#a8a0dc',luces:[[660,1150,420,'255,214,120',.4*(1-u)]],bordes:[[0,10,'#d8d0ff',.8,4]]});
  // la moneda se vuelve polvo
  const x=690,y=1190;if(u<=0)moneda(x,y+6*osc(t,.8),.62,t);else for(let i=0;i<70;i++){const a=rn(i)*TAU,r=44*Math.sqrt(rn(i*3)),v=ss(0,1,u);O(x+Math.cos(a)*r+v*(120+240*rn(i*5)),y+Math.sin(a)*r-v*(60+260*rn(i*7))+30*osc(t,.6,i),5*(1-v*.6),5*(1-v*.6),`rgba(255,214,110,${1-v})`)}});
 return{brillo:.55,vin:.7,tono:['#6a60c8','#3a2a6a']}}
// 6. y no te toco
function sentado(t,d){const k=t/d;CAM={x:lp(570,520,k),y:lp(1120,1000,ss(0,1,k)),z:lp(1.5,1.02,ss(0,1,k)),r:lp(.02,-.006,k)};
 capa(.15,0,()=>{LL(0,0,0,H,[[0,'#101a40'],[.6,'#24305e'],[1,'#0c1024']]);c.save();c.globalCompositeOperation='screen';c.fillStyle=gl(300,0,560,1700,[[0,'rgba(170,200,255,.30)'],[1,'rgba(170,200,255,.02)']]);c.beginPath();c.moveTo(200,-100);c.lineTo(460,-100);c.lineTo(980,1800);c.lineTo(160,1800);c.fill();c.restore()});
 const V=(x,y,s,r,i)=>cofre(x,y,s,.92,{r,luz:0,col:mz('#4a4478','#5a3f78',rn(i)),col2:'#2c2650'});
 capa(.6,4,()=>{for(let i=0;i<8;i++)V(-120+i*190,1240+30*rn(i),.72,(rn(i*3)-.5)*.3,i)});
 capa(1,0,()=>{LL(0,1240,0,H,[[0,'#2a3462'],[1,'#0a0c1e']],-700,1300,2600,900);V(130,1500,1.0,-.10,1);V(950,1480,1.0,.12,2);V(310,1400,.8,.05,3);V(780,1390,.8,-.06,4);O(540,1640,270,34,'rgba(4,4,16,.55)');
  conLuz(()=>G(540,1560,0,1.24,()=>persona('nilo',{t,mira:[-.1,.8],baja:.7,boca:'triste',cejas:-.8,alza:.2,ab:.72,cab:.10+.02*osc(t,.3),piernas:SEN,brazos:BR([[-112,-80],[-66,-10]],[[112,-80],[66,-10]]),encima:[0,1]})),{amb:'#9aa8dc',luces:[[420,900,700,'190,214,255',.35]],bordes:[[7,9,'#d0e0ff',.9,4]]})});
 capa(1.45,9,()=>{V(40,1900,1.5,.12,6);V(1050,1930,1.5,-.1,7)});capa(1.2,1,()=>polvo(t,24,'200,220,255',300,1700));return{brillo:.5,vin:.7,tono:['#5a78d8','#2a2a5a']}}
// 7. el cofre era un telefono
function telefono(t,d){const k=t/d,m=ss(.30,.85,t);CAM={x:540,y:960,z:lp(1.0,1.12,k),r:lp(-.03,.02,k)};
 capa(.15,0,()=>{LL(0,0,0,H,[[0,'#24123e'],[.5,'#5a2a5e'],[1,'#1a0c2a']]);luz(540,900,900,'255,150,170',.35*m)});
 capa(.4,10,()=>bokeh([[150,420,60,'255,170,190',.3],[900,560,80,'255,200,150',.28],[220,1450,70,'200,150,255',.3],[930,1380,56,'255,170,190',.3]]));
 capa(1,0,()=>{if(m<1)G(540,lp(1090,1000,m),0,[lp(1.9,1.0,m),lp(1.9,2.6,m)],()=>cofre(0,0,1,.25*ss(0,.3,t),{sinSombra:1,brillo:'255,190,200'}),1-ss(.5,1,m));
  if(m>0)G(540,900+8*osc(t,.4),.02*osc(t,.3),[lp(1.25,1,m),lp(.5,1,m)],()=>{luz(0,0,640,'255,190,200',.5);R(-262,-500,524,1000,70,'#1b1230');R(-242,-478,484,956,54,'#2c1c44');c.save();c.beginPath();c.roundRect(-242,-478,484,956,54);c.clip();LL(0,-478,0,478,[[0,'#4a2a5c'],[1,'#7a3f66']],-242,-478,484,956);R(-242,-478,484,150,0,'#3a2150');O(-160,-396,42,42,'#c98aa8');F('M-196,-374 C-190,-398 -130,-398 -124,-374 C-134,-352 -186,-352 -196,-374Z','#fff0f0');O(-160,-410,17,18,'#fff0f0');R(-96,-418,190,20,10,'rgba(255,240,240,.85)');R(-96,-386,110,13,7,'rgba(255,240,240,.45)');
   for(const [y,w,s] of[[-290,250,0],[-206,190,1],[-122,300,0],[-38,230,1],[46,170,1]])R(s?206-w:-206,y,w,62,28,s?'#c9272f':'rgba(255,248,238,.9)');const e=ss(1.0,1.2,t);G(-130,176,0,e,()=>{R(-76,-34,152,68,32,'#fff8ee');for(let i=0;i<3;i++)O(-32+i*32,-8*Math.max(0,osc(t,1.6,-i*.8)),10,10,'#b08a9a')});c.restore();
   R(-206,300,330,66,33,'rgba(255,240,240,.16)');O(172,333,33,33,'#c9272f');F('M160,318 L188,333 L160,348Z','#fff');R(-60,-456,120,22,11,'#120a22');O(0,452,0,0,'#fff');T('M-246,-420 L-246,380','rgba(255,220,230,.35)',5)},m)});
 capa(1.3,1,()=>polvo(t,26,'255,200,210',400,1700));return{brillo:.7,vin:.65,tono:['#d86a8a','#4a2a6a']}}
// 9. lo justo para otro cofre
function mano(t,d){const k=t/d,e=ss(.05,1.75,t),ab=ss(2.55,2.95,t),v=ss(3.0,3.6,t);CAM={x:lp(560,480,ss(0,.8,k)),y:lp(1000,985,k),z:lp(1.04,1.16,k),r:lp(.012,-.012,k)};
 capa(.15,0,()=>{LL(0,0,0,H,[[0,'#1c1036'],[.6,'#43204e'],[1,'#14091f']]);luz(860,900,760,'255,120,140',.22)});
 capa(.45,8,()=>{for(let i=0;i<14;i++)cofre(-60+(i%7)*210+(i>6?90:0),i>6?900:1180,.8,.92,{luz:0,col:'#3c2a5c',col2:'#261a40',r:(rn(i)-.5)*.2})});
 capa(1,0,()=>{LL(0,1260,0,H,[[0,'#3a2050'],[1,'#0e0718']],-700,1330,2600,900);O(300,1640,240,28,'rgba(4,2,16,.5)');
  conLuz(()=>G(300,1480,0,1.2,()=>persona('nilo',{t,mira:[.9,lp(-.3,.5,e)],cara:.65,boca:ab>.5?'sonrie':'recta',cejas:lp(-.5,.1,e),alza:lp(.2,1,e),ab:lp(.8,1.12,e),rubor:.6*e,cab:.05,piernas:PN,brazos:BR([[-108,-90],[-90,-6]],[[lp(108,140,e),-90],[lp(90,196,ss(1.9,2.6,t)),lp(-6,-60,ss(1.9,2.6,t))]])})),{amb:'#b89ad0',luces:[[620,1400,520,'255,190,150',.2+.5*ab]],bordes:[[9,4,'#ffc0b0',.8,4]]});
  const x=lp(1080,650,e);cofre(x,1640,1.12,ab*.8,{brillo:'255,170,180',luz:1-v*.8});T(`M${x-110},1585 L${x+110},1585`,'#ff8fa6',16);G(x,1530-60*ab,0,1-ab,()=>{F('M0,0 C-50,-50 -86,-20 -70,6 C-56,26 -20,14 0,0 C50,-50 86,-20 70,6 C56,26 20,14 0,0Z','#ff8fa6');O(0,0,13,13,'#d8506e')});
  if(v>0)G(x,lp(1500,1210,v),.03*osc(t,.6),v,()=>globo(0,0,.95,'hola :)'))
  // la mano en la sombra
  const h=lp(x+150,1500,ss(2.3,3.3,t));conLuz(()=>{T(`M${h+620},1240 C${h+400},1330 ${h+220},1420 ${h+60},1540`,'#5a2f66',150);T(`M${h+110},1500 L${h+40},1552`,'#7a4680',112);for(let i=0;i<4;i++)T(`M${h+30},${1520+i*26} L${h-22+i*5},${1512+i*28}`,'#8a5490',34);T(`M${h+70},1500 L${h+16},1474`,'#8a5490',36)},{bordes:[[-6,8,'#ff9ab0',.7,4]]})});
 capa(1.3,1,()=>polvo(t,22,'255,190,200',400,1700));return{brillo:.6,vin:.7,tono:['#c85a8a','#3a1f5a']}}
// 10. no tenias mala suerte
function mirada(t,d){const k=t/d,u=ss(.35,1.1,t);CAM={x:540,y:lp(1000,960,k),z:lp(1.0,1.2,ss(0,1,k)),r:lp(-.015,0,k)};
 capa(.15,0,()=>{LL(0,0,0,H,[[0,'#120e30'],[.6,'#30224e'],[1,'#0c0718']]);luz(540,1700,900,'255,170,150',.45*(1-u));luz(540,560,800,'170,180,255',.3*u)});
 capa(.45,11,()=>{for(let i=0;i<8;i++)cofre(20+(i%4)*340,640+Math.floor(i/4)*420,.95,.9,{luz:0,col:'#3c2f64',col2:'#261d42',sinSombra:1})});
 capa(1,0,()=>conLuz(()=>G(540,1660,0,2.15,()=>persona('nilo',{t,mira:[0,lp(.8,-.02,u)],baja:lp(.7,0,u),boca:'recta',cejas:lp(-.6,-.35,u),alza:.4*u,ab:lp(.6,1.02,u)*(Math.abs(t-.42)<.07?.05:1),rubor:.2,cab:lp(.08,0,u),brazos:QUIETO})),{amb:mz('#c8a0b8','#a8a8e0',u),luces:[[540,1600,800,'255,190,150',.5*(1-u)],[540,700,900,'190,200,255',.3*u]],bordes:[[0,14,'#d0d4ff',.4+.5*u,6]]}));
 capa(1.4,3,()=>polvo(t,22,'210,210,255',300,1800));return{brillo:.55,vin:.75,tono:['#6a6ad0','#3a2550']}}
// 12. etiqueta al que abrio mas cofres
function monte(t,d){const k=t/d;CAM={x:lp(480,590,ss(0,1,k)),y:lp(960,950,k),z:lp(1.12,1.0,ss(0,1,k)),r:lp(.014,-.01,k)};
 capa(.12,0,()=>{LL(0,0,0,H,[[0,'#2a1a58'],[.55,'#7a3f7a'],[1,'#2a1440']]);luz(540,700,900,'255,190,150',.4)});
 capa(.55,2,()=>{for(let j=0;j<8;j++){const n=2+j*1.3|0;for(let i=0;i<=n;i++)cofre(540+(i-n/2)*176+(rn(i+j*9)-.5)*30,520+j*118,.76,rn(i*5+j)>.6?.9:0,{sinSombra:1,luz:0,r:(rn(i*3+j*7)-.5)*.34,col:mz('#6a3f7c','#8a4a78',rn(i+j)),col2:'#482a5a'})}});
 capa(1,0,()=>{LL(0,1400,0,H,[[0,'#4a2a5e'],[1,'#14091f']],-700,1450,2600,900);O(540,1700,260,28,'rgba(6,2,18,.5)');const s=ss(.7,1.1,t);
  conLuz(()=>G(540,1540,0,1.2,()=>persona('nilo',{t,mira:[0,0],boca:'sonrie',cejas:.25,alza:.7,rubor:.5,cab:.05*osc(t,.5),piernas:PN,brazos:BR([[-150,-96],[-78,-30]],[[lp(108,150,s),lp(-90,-120,s)],[lp(90,70,s),lp(-6,-110+6*osc(t,1.2),s)]]),encima:[1]})),{amb:'#dcc0dc',luces:[[540,900,800,'255,210,170',.4]],bordes:[[0,10,'#ffe0c0',.9,4],[-8,3,'#ff9ab0',.6,4]]});
  // burbuja con arroba: etiqueta
  G(815,1010+10*osc(t,.5),.05,ss(1.0,1.35,t),()=>{R(-110,-84,220,150,46,'#fff8ee');F('M-70,50 L-116,104 L-20,62Z','#fff8ee');c.fillStyle='#c9272f';c.font='900 118px Montserrat';c.textAlign='center';c.fillText('@',0,26);c.textAlign='left'})});
 capa(1.3,1,()=>polvo(t,26,'255,214,190',400,1700));return{brillo:.65,vin:.55,tono:['#e08a8a','#4a2a6a']}}
// 13. cierra el ultimo cofre y amanece
function cierra(t,d){const T1=2.7;if(t<T1){const k=t/T1,z=1-ss(.75,1.15,t);CAM={x:540,y:lp(1010,960,k),z:lp(1.06,1.18,k),r:lp(-.01,.008,k)};
  capa(.15,0,()=>LL(0,0,0,H,[[0,'#0d0f2e'],[.5,'#1e1c52'],[1,'#120c2c']]));
  capa(.5,2,()=>{for(let j=0;j<7;j++){const on=1-ss(1.15+(6-j)*.14,1.3+(6-j)*.14,t);R(-400,322+j*160,1900,8,2,mz('#0c0a24','#2a2560',on));for(let i=0;i<13;i++)cofre(-330+i*150+(j%2)*75,320+j*160,.5,0,{sinSombra:1,col:mz('#100d28','#5a3f8c',on),col2:mz('#0a081c','#2f2454',on)},0)}
   });
  capa(1,0,()=>{LL(0,1360,0,H,[[0,'#2c2358'],[1,'#0a0618']],-600,1430,2400,800);O(400,1680,230,26,'rgba(4,2,16,.5)');const m=ss(.55,1.1,t);
   conLuz(()=>G(400,1530,0,1.18,()=>persona('nilo',{t,mira:[lp(.6,.1,ss(1.4,1.9,t)),lp(.6,-.3,ss(1.4,1.9,t))],cara:.5*(1-ss(1.4,1.9,t)),boca:t>1.5?'sonrie':'recta',ab:1,cejas:-.1,alza:.4,cab:.03,piernas:PN,brazos:BR([[-108,-90],[-90,-6]],[[150,-130],[lp(200,206,m),lp(-150,-62,m)]]),encima:[1]})),{amb:'#a8a0dc',luces:[[700,1450,520,'255,214,120',.55*z],[540,500,900,'255,200,150',.35*ss(1.9,2.6,t)]],bordes:[[8,4,'#ffe2a0',.3+.6*z,4],[0,9,'#ffd9b0',.8*ss(1.7,2.5,t),4]]});
   cofre(690,1680,1.05,z,{col:'#d99a2e',col2:'#a86a1c'})});const f=ss(2.2,T1,t);if(f>0){c.save();c.globalCompositeOperation='screen';c.fillStyle=gr(540,700,1500,[[0,`rgba(255,240,210,${f})`],[1,`rgba(255,190,130,${f*.7})`]]);c.fillRect(0,0,W,H);c.restore()}return{brillo:.6,vin:.7,tono:['#7a6ad8','#5a3a6a']}}
 const s=t-T1,D=d-T1,k=s/D,p=s*1.35*TAU,z=26*Math.sin(p),a=k;CAM={x:lp(570,530,k),y:lp(1030,930,ss(0,1,k)),z:lp(1.12,1.0,k),r:lp(.01,0,k)};
 capa(.1,0,()=>{LL(0,0,0,1400,[[0,'#6a86c8'],[.4,'#d8a8b8'],[.75,'#ffd09a'],[1,'#ffe6b0']]);G(620,lp(1040,860,k),0,1,()=>{O(0,0,120,120,'#fffbe6');luz(0,0,1000,'255,220,150',.85)});for(let i=0;i<10;i++)O((rn(i*3)*1500+s*14)%1500-200,240+rn(i*5)*440,190+80*rn(i),16+12*rn(i+1),'rgba(255,240,230,.5)')});
 capa(.25,5,()=>{F('M-400,1180 C-60,1040 220,1120 460,1130 C760,1020 1000,1080 1500,1150 L1500,1500 L-400,1500Z','#a07aa0');F('M-400,1240 C0,1160 400,1210 700,1170 C1000,1150 1200,1190 1500,1220 L1500,1600 L-400,1600Z','#7a5a88')});
 capa(.8,0,()=>{LL(0,1250,0,H,[[0,'#8a7a6a'],[.25,'#5a5a5e'],[1,'#2a2440']],-600,1290,2400,1000);F('M470,1290 L640,1290 L900,2100 L60,2100Z','rgba(255,226,180,.36)');for(let i=0;i<70;i++){const x=rn(i*3.1)*1500-200,y=1300+rn(i*1.7)*560,q=(y-1240)/300;if(Math.abs(x-540)<60+(y-1290)*.5)continue;T(`M${x},${y} q${6*q+6*osc(s,.4,x*.01)},${-22*q} ${14*q+10*osc(s,.4,x*.01)},${-40*q}`,i%3?'#6a7a5a':'#a89a6a',4*q)}
  const S=lp(1,.66,a),x=lp(500,548,a),y=lp(1560,1330,a);G(x,y+148*S,0,S,()=>F('M-60,0 L60,0 L40,360 L-160,360Z','rgba(50,30,70,.30)'));
  conLuz(()=>G(x,y-5*Math.abs(Math.sin(p)),.012*Math.sin(p),S*1.14,()=>persona('nilo',{t,espalda:1,cab:.02*Math.sin(p),piernas:[[[-32,-6],[-34,50],[-34,112-Math.max(0,z)]],[[32,-6],[34,50],[34,112-Math.max(0,-z)]]],brazos:BR([[-108,-90],[-90+z*.4,-6]],[[108,-90],[90+z*.4,-6]])})),{amb:'#ecd4d0',luces:[[620,900,700,'255,230,180',.35]],bordes:[[0,9,'#fff4d0',1,4],[7,4,'#ffd9a0',.8,4]]})});
 capa(1.2,1.5,()=>{cofre(880,1790,1.25,0,{r:.05,col:'#8a6a5c',col2:'#5a4048'})});capa(1.3,1,()=>polvo(s,30,'255,250,220',500,1700));
 const f=1-ss(0,.5,s);if(f>0){c.save();c.globalCompositeOperation='screen';c.fillStyle=`rgba(255,226,180,${f})`;c.fillRect(0,0,W,H);c.restore()}return{brillo:.65,vin:.4,tono:['#ffc8a0','#7a5a9a']}}
// ---- el video: cortes y letras en segundos de la voz (V0 = cuando empieza la voz)
const V0=.25,FIN=47.6,COR=[[muro,0],[tienda,4.88],[otro,8.36],[ojos,13.12],[quitaron,15.82],[sentado,19.1],[telefono,21.05],[mensajes,23.36],[mano,27.6],[mirada,31.85],[adentro,33.98],[monte,37.75],[cierra,40.85]];
const SUB=[[0,3.15,'Uno en *137,500.*'],[3.2,4.86,'Esa era *tu probabilidad.*'],[4.96,6.66,'El token pirata *de Fortnite*'],[6.72,8.4,'te daba la *tienda gratis.*'],[8.48,9.86,'Y abriste *un cofre.*'],[9.92,10.74,'*Y otro.*'],[10.8,11.78,'*Y otro.*'],[11.84,13.1,'Toda *la noche.*'],[13.28,14.9,'«El *próximo sí»,*'],[14.96,15.8,'decías.'],[15.92,17.48,'El *5 de diciembre*'],[17.52,18.9,'*lo quitaron.*'],[19.28,20.9,'Y *no te tocó.*'],[21.2,23.2,'Así te tuvo *esa persona.*'],[23.44,24.86,'Un *buenos días.*'],[24.96,26.1,'Una *foto.*'],[26.24,27.6,'Un *te extraño…*'],[27.68,28.95,'de vez *en cuando.*'],[29.04,30.12,'Lo justo *para que*'],[30.16,31.8,'abrieras *otro cofre.*'],[32,33.9,'No tenías *mala suerte.*'],[34.16,35.36,'Ahí *adentro…*'],[35.44,37.6,'nunca hubo nada *para ti.*'],[37.92,38.98,'Etiqueta *al que abrió*'],[39.04,40.7,'*más cofres.*'],[41.55,43.4,'Cierra *el cofre.*']];
function escena(s){let i=COR.length-1;while(i&&s<COR[i][1]+V0)i--;const a=i?COR[i][1]+V0:0,b=i<COR.length-1?COR[i+1][1]+V0:FIN;return[COR[i][0],s-a,b-a]}
function video(n){const s=n/30,[f,t,d]=escena(s),q=SUB.find(([a,b])=>s>=a+V0-.03&&s<b+V0);TT=s;c=K;K.setTransform(1,0,0,1,0,0);K.globalAlpha=1;K.globalCompositeOperation='source-over';K.clearRect(0,0,W,H);acabado(K,n,f(t,d));if(q)letras(K,q[2],ss(-.03,.12,s-q[0]-V0));marca(K);const o=1-ss(FIN-.5,FIN-.05,s);if(o<1){K.fillStyle=`rgba(0,0,0,${1-o})`;K.fillRect(0,0,W,H)}return Q.toDataURL('image/jpeg',.96)}
