// pz_punch.js: personajes y objetos propios de punch; HEROE es quien lleva el visor en el final
// ---------- el peluche: un orangutan naranja; se sienta en y=0 (alto 290 a escala 1) ----------
const pelu=(x,y,s,{t=0,rot=0,mI,mD,a=1,dir=1,cab=0}={})=>G(x,y,rot,[s*dir,s],()=>{const C='#ef8a35',D='#c4651d',L='#ffb066',K='#f8dcb4';
  for(const e of[-1,1]){T(`M${e*34},-34 Q${e*92},-54 ${e*98},-18`,D,40);O(e*102,-20,25,31,K,e*.2);T(`M${e*102-9},-30 v14 M${e*102+9},-30 v14`,'rgba(150,80,40,.45)',4)}
  F('M-66,-14 C-84,-90 -56,-158 0,-158 C56,-158 84,-90 66,-14 C40,8 -40,8 -66,-14Z',C);O(0,-66,42,50,L);corazon(0,-74,.36);for(const e of[-1,1])T(`M${e*58},-60 q${e*6},16 0,30`,D,4);
  for(const[e,m]of[[-1,mI],[1,mD]]){const[hx,hy]=m||[e*112,-22];T(`M${e*50},-132 Q${(e*50+hx)/2+e*36},${(hy-132)/2-6} ${hx},${hy}`,C,31);O(hx,hy,18,18,K)}
  G(0,-150,cab,1,()=>{for(const e of[-1,1])O(e*74,-58,19,23,K);O(0,-64,80,76,C);for(let i=0;i<5;i++)T(`M${(i-2)*13},-126 q${(i-2)*9},-20 ${(i-2)*17},-26`,C,14);F('M0,2 C-52,2 -58,-30 -48,-46 C-70,-84 -30,-108 0,-86 C30,-108 70,-84 48,-46 C58,-30 52,2 0,2Z',K);for(const e of[-1,1]){O(e*26,-62,12,13,'#2a1a1e');O(e*26-4,-67,4.4,4.4,'#fff')}O(0,-42,9,6,'#a8683c');T('M-20,-28 Q0,-8 20,-28','#8a4a2a',6);O(-44,-36,10,6,'rgba(240,110,80,.45)');O(44,-36,10,6,'rgba(240,110,80,.45)')})},{a});
// ---------- cara de macaco, centrada; ad = adulto (mas roja y seria) ----------
const carM=({t=0,mx=.2,my=0,ab=1,cejas=0,boca=1,amor=0,ad=0,luzo=0,co='#d2b78e'})=>{const R=ad?'#ec8d80':'#f9bcab',M=ad?'#f6b3a4':'#ffd9ca',N=ad?'#9a3a34':'#b0584c';
  F('M0,82 C-46,82 -66,48 -62,22 C-98,14 -98,-56 -50,-62 C-24,-64 -8,-52 0,-42 C8,-52 24,-64 50,-62 C98,-56 98,14 62,22 C66,48 46,82 0,82Z',R);O(0,44,46,34,M);
  O(-66,26,18,11,ad?'rgba(210,60,60,.28)':'rgba(255,110,110,.42)');O(66,26,18,11,ad?'rgba(210,60,60,.28)':'rgba(255,110,110,.42)');
  mirada(0,-12,ad?37:41,ad?25:33,{mx,my,ab,cejas,amor,piel:R,luzo,t});for(const e of[-1,1])O(e*7,24,4.5,3.4,N);boquita(0,45,ad?20:17,boca,N,6)};
const cabM=(o)=>{const co=o.co||'#d2b78e',D=mz(co,'#4a2c1c',.3),L=mz(co,'#fff8e8',.45);for(const e of[-1,1]){O(e*112,2,28,31,D);O(e*113,3,17,20,'#f3a394')}O(0,-4,118,105,co);
  for(const e of[-1,1])F(`M${e*92},-54 Q${e*132},30 ${e*112},62 Q${e*104},58 ${e*98},84 Q${e*80},76 ${e*66},98 L${e*30},60Z`,L);if(o.ad)F('M-70,-86 C-40,-118 40,-118 70,-86 C40,-78 -40,-78 -70,-86Z',D);else for(let i=0;i<5;i++)T(`M${(i-2)*11},-98 q${(i-2)*7},-24 ${(i-2)*17+7},-33`,co,13);G(0,6,0,o.ad?1:1.04,()=>carM(o))};
// ---------- el monito bebe; pies en y=0 (alto 390). hug: abraza al peluche a su derecha; esp: lo lleva a la espalda ----------
const MP='#f3a595';
const maca=(x,y,s,o={})=>{const{t=0,rot=0,a=1,p=0,mI,mD,dir=1,esp=0,hug=0,fr,paso=0,anda=0,sent=0,cab=0,co='#d2b78e'}=o;G(x,y,rot,[s*dir,s],()=>{const D=mz(co,'#4a2c1c',.26),L=mz(co,'#fff8e8',.55),w=5*Math.sin(t*2.2+p),bo=-9*Math.abs(Math.cos(paso))*anda,se=sent||hug;
  G(0,bo,0,1,()=>{if(esp)pelu(-104,-62,.86,{rot:-.30+.02*Math.sin(t*3),mD:[70,-60],mI:[-70,-30]});T('M-48,-46 q-46,2 -52,-34',D,20)});
  for(const e of[-1,1]){if(se){T(`M${e*34},-42 Q${e*86},-66 ${e*88},-22`,D,38);O(e*92,-20,23,29,MP,e*.25);for(const q of[-9,0,9])T(`M${e*92+q},-42 v9`,'#d87f72',4)}else{const f=e*Math.sin(paso)*26*anda,l=Math.max(0,e*Math.cos(paso))*20*anda;T(`M${e*28},-60 L${e*32+f},${-20-l}`,D,36);O(e*32+f+7,-13-l,30,14,MP)}}
  G(0,bo,0,1,()=>{F('M-66,-30 C-82,-110 -52,-182 0,-182 C52,-182 82,-110 66,-30 C44,-8 -44,-8 -66,-30Z',co);O(4,-82,42,58,L);if(fr)fr();
    if(esp){T('M-66,-138 Q-20,-104 22,-112','#ef8a35',25);O(24,-112,15,15,'#f8dcb4');}
    G(0,-168,cab||(hug?.07:0),1,()=>G(0,-108,0,1,()=>cabM({...o,co})));
    if(hug)pelu(112,2,.98,{t,rot:.10+.02*Math.sin(t*2),mI:[-92,-128],mD:[96,-16]});
    const br=(e,m)=>{const[hx,hy]=m;T(`M${e*54},-146 Q${(e*54+hx)/2+e*(hug?0:26)},${(hy-146)/2+(hug?26:18)} ${hx},${hy}`,co,31);O(hx,hy,18,18,MP);for(const q of[-1,0,1])O(hx+q*9,hy+(hy<-190?-15:13),6.5,8,MP)};
    if(hug){br(-1,mI||[104,-62]);G(0,0,0,1,()=>{for(const q of[0,1,2])O(172+q*3,-124+q*15,13,8,MP,-.2)})}else{br(-1,mI||[-88,-78+w]);br(1,mD||[88,-78-w])}})},{a})};
// ---------- macaco grande, sentado en y=0 (alto 560); fr se dibuja delante del pecho y sus brazos encima ----------
const macA=(x,y,s,o={})=>{const{t=0,rot=0,a=1,p=0,mI,mD,dir=1,fr,cab=0,sinI=0,co='#a8937a'}=o;G(x,y,rot,[s*dir,s],()=>{const D=mz(co,'#3a241c',.28),L=mz(co,'#fff4e0',.45),w=5*Math.sin(t*2+p);
  F('M-140,-30 C-176,-170 -130,-344 0,-344 C130,-344 176,-170 140,-30 C90,14 -90,14 -140,-30Z',co);O(0,-150,86,116,L);for(let i=0;i<5;i++)T(`M${-60+i*30},${-96+12*(i%2)} q6,16 0,28`,mz(co,'#fff4e0',.2),6);
  for(const e of[-1,1]){T(`M${e*66},-40 Q${e*178},-96 ${e*146},-20`,D,62);O(e*150,-14,44,20,'#e08a80')}
  G(0,-330,cab,1,()=>G(0,-100+2*Math.sin(t*2+p),0,1,()=>cabM({...o,co,ad:1})));const brz=(e,m)=>{const[hx,hy]=m;T(`M${e*112},-268 Q${(e*112+hx)/2+e*58},${(hy-268)/2+20} ${hx},${hy}`,D,50);O(hx,hy,27,27,'#e08a80');for(const q of[-1,0,1])O(hx+q*14,hy+(hy<-330?-22:19),9.5,12,'#e08a80')};if(sinI)brz(-1,mI);if(fr)fr();if(!sinI)brz(-1,mI||[-112,-66+w]);brz(1,mD||[112,-66-w])},{a})};
// el abrazo: un macaco grande sentado con el monito en brazos
const macAb=(x,y,s,o={},b={})=>macA(x,y,s,{mI:[34,-50],mD:[-30,-92],...o,fr:()=>maca(0,-34,.78,{t:o.t,sent:1,mx:.1,my:-.2,boca:1.4,luzo:1,mI:[-96,-60],mD:[96,-60],...b})});
// de espaldas
const macB=(x,y,s,{t=0,co='#a8937a',rot=0,cab=0}={})=>G(x,y,rot,s,()=>{const D=mz(co,'#3a241c',.28),L=mz(co,'#fff4e0',.25);F('M-140,-20 C-186,-170 -134,-352 0,-352 C134,-352 186,-170 140,-20 C90,20 -90,20 -140,-20Z',co);F('M-96,-300 C-150,-210 -156,-90 -132,-22 C-120,-2 -92,4 -70,6 C-110,-100 -110,-210 -96,-300Z',L);T('M0,-20 q34,16 52,-20',D,26);for(let i=0;i<7;i++)T(`M${-70+i*24},${-230+50*(i%3)} q5,18 -2,34`,D,6);G(0,-340,cab,1,()=>{for(const e of[-1,1])O(e*108,-86,28,30,D);O(0,-94,114,104,co);O(-26,-124,50,34,L);for(let i=0;i<5;i++)T(`M${-44+i*22},${-70+10*(i%2)} q4,16 -2,28`,D,6)})});
// corriendo en cuatro patas hacia la derecha; suelo en y=0; f = fase
const macR=(x,y,s,o={})=>{const{f=0,dir=1,rot=0,co='#a8937a',ad=1}=o;G(x,y,rot,[s*dir,s],()=>{const D=mz(co,'#3a241c',.3),L=mz(co,'#fff4e0',.45),b=-16*Math.abs(Math.sin(f)),pt=(X,Y,q,cl)=>{const A=Math.sin(q)*62,l=Math.max(0,Math.cos(q))*38;T(`M${X},${Y+b} Q${X+A*.2-10},${-70} ${X+A},${-18-l}`,cl,36);O(X+A+12,-12-l,27,13,'#d87f72')};
  pt(-84,-120,f+2.6,D);pt(74,-120,f+.6,D);T(`M-128,${-170+b} q-52,-10 -44,-58`,D,24);G(0,b,-.05+.07*Math.sin(f),1,()=>{F('M-142,-150 C-146,-226 -60,-232 0,-214 C60,-232 124,-214 118,-150 C110,-88 60,-84 0,-92 C-70,-76 -134,-84 -142,-150Z',co);F('M-110,-110 C-60,-84 60,-84 100,-116 C60,-70 -70,-66 -110,-110Z',L)});pt(-96,-120,f,co);pt(86,-120,f+3.4,co);G(142,-226+b*1.3,.05*Math.sin(f),ad?.86:1.02,()=>cabM({...o,co,ad}))})};
// ---------- rocas del recinto ----------
const rocP=(x,y,s,co='#9a90a0',sx=1)=>G(x,y,0,[s*sx,s],()=>{F('M-230,30 L-216,-70 L-150,-166 L-30,-206 L110,-170 L200,-84 L236,30Z',co);F('M-150,-166 L-30,-206 L110,-170 L40,-128 L-96,-112Z',mz(co,'#ffffff',.28));F('M110,-170 L200,-84 L236,30 L96,30 L40,-128Z',mz(co,'#1a1440',.22));T('M-96,-112 L-120,20 M40,-128 L30,-40','rgba(30,20,60,.18)',7)});
// recinto de rocas: n 0 dia .. 1 noche; at 0..1 = atardecer; y = suelo
const recin=(t,{n=0,at=0,y=1400,s=0,arb=1,mon=1}={})=>{const m=(d,k,q)=>mz(mz(d,k,at),q,n);fondo([[0,m('#8fd0ee','#5a4a9a','#0d1038')],[.45,m('#dff2f0','#ff9a6a','#3a2f72')],[.72,m('#fff6e0','#ffd08a','#7a4f8a')]]);
  lejos(.75,()=>{if(n>.4)estrellas(80,s+4,t,900,n);if(at>.3&&n<.7){O(790,840,120,120,mz('#fff0b8','#ffd08a',n));luz(790,840,620,'255,210,140',.75)}else if(n<.5)for(let i=0;i<3;i++){const X=((i*470+t*16+s*90)%1640)-280;for(const[p,q,r]of[[-70,0,50],[0,-24,70],[74,0,52]])O(X+p,300+i*120+q,r,r*.7,'rgba(255,255,255,.7)')}});
  if(arb)lejos(.6,()=>{for(let i=0;i<9;i++){const X=i*150-70+40*az(i,s+2),h=250+150*az(i,s+3);T(`M${X},1160 V${1160-h}`,m('#7a5a4a','#5a2f4a','#1f1c48'),20);for(const[p,q,r]of[[-46,0,66],[40,-14,70],[0,-66,74]])O(X+p,1160-h+q+4*Math.sin(t+i),r,r*.86,m(['#8ac07a','#e8a04a','#d8783c'][i%3],['#c8783a','#e88a4a','#a84a4a'][i%3],'#2a2a60'))}});
  lejos(.4,()=>{RR(-W,1070,W*3,230,0,m('#c8bcae','#b0787a','#38346c'));for(let i=0;i<22;i++)RR(-260+i*78+(i%2)*10,1080+(i%3)*66,70,58,10,m('#d8cec0','#c48a80','#433e7a'))});
  if(mon)lejos(.25,()=>{rocP(150,1330,1.5,m('#a8a0a8','#a87078','#3f3a74'));rocP(930,1340,1.7,m('#b0a6aa','#b47a7c','#443f7a'),-1);rocP(560,1330,1.0,m('#bcb2b2','#c48a84','#4c4682'))});
  RR(-W,y-90,W*3,1400,0,m('#d8c6a6','#d08a6a','#4a4280'));RR(-W,y-90,W*3,14,0,m('#ece0c4','#f0b088','#6a60a4'));for(let i=0;i<26;i++)O(az(i,s+7)*1400-160,y-40+az(i,s+8)*560,12+16*az(i,s+9),6+6*az(i,s+9),m('#c2ae8c','#b4705a','#3b3570'))};
// flores, hojas que caen, cuidador
const florP=(x,y,s,co='#ff9ab0',r=0)=>G(x,y,r,s,()=>{T('M0,0 q6,40 -4,86','#5a9a5a',8);O(12,46,18,8,'#6ab06a',-.5);for(let i=0;i<5;i++)O(18*Math.cos(i*TAU/5),18*Math.sin(i*TAU/5),14,14,co);O(0,0,11,11,'#ffe08a')});
const hojasC=(t,n,cols,sd=0,a=.9)=>{for(let i=0;i<n;i++){const y=((az(i,sd)*2100+t*110*(.6+.7*az(i,sd+1)))%2100)-90,x=az(i,sd+2)*1240-80+60*Math.sin(t*.9+i);G(x,y,t*1.2+i,1,()=>O(0,0,14,7,cols[i%cols.length]),{a})}};
const gorC=(co='#3f8a5a')=>()=>{F('M-112,-44 C-116,-172 116,-172 112,-44Z',co);F('M-20,-56 C40,-80 140,-66 160,-36 C110,-46 40,-42 -20,-40Z',mz(co,'#0a2a1a',.3))};
const CUIDA={ro:'#5aa874',ro2:'#3f8258',pelo:'#2a2024',pant:'#4a5a4a',zap:'#e8b04a',deco:gorC()};
// dos personas que se abrazan; k 0 se acercan .. 1 abrazo; pies en (x,y)
const abraC=(x,y,s,A,B,k,t=0,bx=0)=>{const d=lp(195,72,k),b=4*Math.sin(t*2.4);G(x,y,0,s,()=>{chibi(-d,0,1,{...A,rot:.13*k,...(k<.7?{manoD:[lp(88,110,k),lp(-122,-210,k)]}:{manoD:[60,-150]})});chibi(d+bx,b*.3,1,{...B,rot:-.13*k,...(k<.7?{manoI:[lp(-88,-110,k),lp(-122,-210,k)]}:{manoI:[-60,-150]})});if(k>=.7){const pi=q=>q.piel||(q.ella?'#f6bf98':'#efb48c');T(`M22,-214 Q-40,-120 ${-d-62},-158`,B.ro2||B.ro,33);O(-d-64,-160,21,21,pi(B));T(`M-22,-216 Q40,-168 ${d+60},-206`,A.ro,33);O(d+62,-208,21,21,pi(A))}})};
const HEROE={f:o=>maca(0,0,1,{...o,esp:1}),z:.92};
