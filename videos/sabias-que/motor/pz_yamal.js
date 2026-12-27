// pz_yamal.js: personajes y objetos propios de yamal; HEROE es el bebe en su tina
const PY='#cf9a70',PYS='#a8714c';
// franjas azul y granate sin escudo (dentro de la camiseta del chibi)
const FRAN=(a,b)=>()=>{c.save();c.beginPath();c.roundRect(-88,158,176,222,[66,66,40,40]);c.clip();for(let i=0;i<5;i++)c.fillStyle=i%2?b:a,c.fillRect(-88+i*36,150,36,240);c.restore();T('M-34,152 Q0,178 34,152',b,10)};
// Messi en 2007: 20 anos, pelo largo y oscuro
const MELE=()=>{F('M-114,-10 C-128,-104 -92,-160 -26,-164 C40,-172 110,-150 116,-60 C118,-30 116,0 112,30 C104,0 100,-34 86,-60 C40,-50 -8,-66 -30,-96 C-44,-62 -80,-50 -92,-36 C-104,-16 -106,14 -110,34 C-118,20 -116,4 -114,-10Z','#33211a');for(const e of[-1,1])F(`M${e*98},-40 C${e*138},10 ${e*132},90 ${e*142},134 C${e*118},134 ${e*100},118 ${e*96},84 C${e*92},50 ${e*106},20 ${e*98},-40Z`,'#33211a');T('M-30,-150 C-60,-140 -84,-116 -92,-84 M10,-150 C50,-146 78,-124 90,-92','rgba(255,220,180,.16)',7)};
const MES07={ro:'#2c4ca8',ro2:'#8f2446',pant:'#25367a',pelo:'#33211a',deco:()=>{FRAN('#2c4ca8','#a02a4e')();MELE()},tras:()=>F('M-128,-20 C-146,60 -140,130 -122,162 L122,162 C140,130 146,60 128,-20Z','#281912')};
// Yamal joven: rizos cortos
const RIZ=()=>{F('M-108,-22 C-120,-110 -84,-160 0,-164 C84,-160 120,-110 108,-22 C98,-50 92,-66 80,-76 L-80,-76 C-92,-66 -98,-50 -108,-22Z','#1d1413');for(let i=0;i<11;i++){const A=Math.PI*(1.06+.088*i);O(104*Math.cos(A)*.94,-62+100*Math.sin(A)*.98,21,20,'#1d1413')}for(let i=0;i<7;i++){O(-78+i*26,-88+6*(i%2),19,17,'#241918');c.beginPath();c.arc(-78+i*26,-108-10*Math.sin(i/6*Math.PI),11,0,4.4);T2('rgba(255,220,190,.17)',5)}};
const YAM={piel:PY,ro:'#d8283c',ro2:'#a81c30',pant:'#26346e',pelo:'#1d1413',deco:()=>{T('M-34,152 Q0,178 34,152','#ffd34f',9);RIZ()}};
const YAMC={...YAM,ro:'#2c4ca8',ro2:'#8f2446',deco:()=>{FRAN('#2c4ca8','#a02a4e')();RIZ()}};
const YAMN=(ro,ro2)=>({...YAM,ro,ro2,deco:RIZ});
const YNI=[YAMN('#5ab87a','#3f8a58'),YAMN('#f0a03a','#c07a20'),YAMN('#5a7ad8','#4058a8')];
const MAMY={ella:1,piel:'#96633f',ro:'#e8b03a',ro2:'#b8842a',pelo:'#1d1413',deco:()=>{for(let i=0;i<12;i++){const A=Math.PI*(1+i/11);O(118*Math.cos(A),-40+112*Math.sin(A),32,32,'#1d1413')}}},PAPY={piel:'#c8946a',ro:'#3a9a8a',ro2:'#2a7468',pelo:'#1d1413',deco:()=>F('M-98,40 C-92,112 -50,152 0,152 C50,152 92,112 98,40 C84,70 60,84 36,76 C16,68 -16,68 -36,76 C-60,84 -84,70 -98,40Z','#2a1c18')};
const FOTG={ro:'#4a4a62',ro2:'#34344a',pelo:'#a8765a'};
// patito de hule, espuma, pompas
const patY=(x,y,s,r=0)=>G(x,y,r,s,()=>{F('M-66,-6 C-86,-36 -96,-56 -84,-62 C-64,-52 -44,-54 -20,-54 C20,-56 62,-46 62,-8 C62,22 -48,24 -66,-6Z','#ffcf3a');O(30,-78,40,38,'#ffcf3a');F('M62,-86 Q100,-80 96,-66 Q76,-58 60,-64Z','#ff8a3a');O(42,-86,7,8,'#2a1a1e');O(44,-89,2.6,2.6,'#fff');F('M-34,-34 Q6,-46 22,-22 Q-4,2 -34,-34Z','#f0b020')});
const espY=(x,y,w,s=1,t=0,sd=0)=>{const n=Math.max(4,Math.round(w/(44*s)));for(let i=0;i<=n;i++){const X=x-w/2+w*i/n,r=(26+20*az(i,sd))*s;O(X,y-6*az(i,sd+1)*s+2*Math.sin(t*2+i),r,r*.86,'#e4f2ff')}for(let i=0;i<=n;i++){const X=x-w/2+w*i/n,r=(23+18*az(i,sd))*s;O(X-3,y-8-6*az(i,sd+1)*s+2*Math.sin(t*2+i),r*.9,r*.76,'#ffffff')}};
const pomp=(x,y,r,a=1)=>{if(r<=0||a<=0)return;G(x,y,0,r/50,()=>{O(0,0,50,50,'rgba(200,236,255,.22)');c.beginPath();c.arc(0,0,48,0,TAU);T2('rgba(255,255,255,.75)',4);c.beginPath();c.arc(0,0,38,-2.7,-1.7);T2('rgba(255,255,255,.95)',8);c.beginPath();c.arc(0,0,40,.4,1.2);T2('rgba(255,180,230,.7)',5);O(-26,-20,5,5,'#fff')},{a})};
const pompas=(t,n,sd=0,a=.9,x0=0,x1=1080,y0=1900,h=1900,r=46)=>{for(let i=0;i<n;i++){const u=(t*(.10+.10*az(i,sd))+az(i,sd+1))%1;pomp(lp(x0,x1,az(i,sd+2))+40*Math.sin(u*9+i),y0-h*u,r*(.35+.75*az(i,sd+3)),a*Math.min(1,(1-u)*8,u*8))}};
// ---------- el bebe en su tina; base en y=0 (alto 480) ----------
const bebT=(x,y,s,o={})=>{const{t=0,mx=.2,my=0,ab=1,cejas=0,boca=1.3,rot=0,a=1,p=0,mI,mD,dir=1,amor=0,luzo=0,est=0,pato=1,cab=0,esp=1}=o;G(x,y,rot,[s*dir,s],()=>{const w=6*Math.sin(t*3+p);
  F('M-222,-176 C-222,-214 222,-214 222,-176Z','#5aa8d8');O(0,-178,220,34,'#8ad4f4');
  F('M-74,-150 C-84,-230 -50,-262 0,-262 C50,-262 84,-230 74,-150Z',PY);for(const e of[-1,1])O(e*34,-196,6,5,PYS);
  G(0,-250,cab,1,()=>{for(const e of[-1,1]){O(e*112,-76,23,28,PY);O(e*113,-74,12,16,PYS)}O(0,-88,114,104,PY);O(0,-54,104,72,PY);F('M-106,-104 C-108,-176 -50,-204 0,-204 C50,-204 108,-176 106,-104 C84,-140 50,-150 14,-146 C-26,-152 -78,-144 -106,-104Z','#2a1c18');for(let i=0;i<7;i++){c.beginPath();c.arc(-66+i*22,-164-14*Math.sin(i/6*Math.PI),12,.6,5.2);T2('#3e2a24',7)}T('M4,-196 q-14,-34 12,-36 q18,4 6,20','#2a1c18',9);
    if(esp){O(-20,-206,34,24,'#fff');O(14,-212,38,28,'#fff');O(-2,-228,26,22,'#f4faff')}
    O(-66,-46,22,14,'rgba(255,100,90,.36)');O(66,-46,22,14,'rgba(255,100,90,.36)');mirada(0,-78,46,34,{mx,my,ab,cejas,amor,piel:PY,luzo,t});T('M-8,-46 q8,8 16,0',PYS,6);boquita(0,-26,24,boca,'#7a3a34',7);if(boca>1.05)RR(-9,-26,17,11,3,'#fffaf0')});
  for(const[e,m]of[[-1,mI||[-120,-206+w]],[1,mD||[120,-206-w]]]){const[hx,hy]=m;T(`M${e*62},-226 Q${(e*62+hx)/2+e*20},${(hy-226)/2+24} ${hx},${hy}`,PY,38);O(hx,hy,24,23,PY)}
  if(esp)espY(0,-172,400,1,t,3);
  F('M-236,-176 C-236,-60 -190,-14 -120,-10 L120,-10 C190,-14 236,-60 236,-176Z','#f4f8ff');F('M130,-176 L236,-176 C236,-60 190,-14 120,-10 L60,-10 C110,-40 134,-90 130,-176Z','rgba(90,130,200,.22)');RR(-252,-194,504,34,17,'#5ab0e8');RR(-252,-194,504,12,6,'#9ad4f8');for(const e of[-1,1]){T(`M${e*150},-14 l${e*14},18`,'#e8b03a',20)}
  if(est)F('M0,-142 L16,-108 L52,-104 L25,-80 L33,-44 L0,-62 L-33,-44 L-25,-80 L-52,-104 L-16,-108Z','#ffc83a');else for(let i=0;i<3;i++)O(-90+i*90,-92+12*(i%2),20,20,['#ffd0dc','#ffe08a','#bfe8ff'][i]);
  if(pato)patY(150,-190+4*Math.sin(t*2.4),.62,.06*Math.sin(t*2.4))},{a})};
// trofeo inventado: copa dorada con una estrella encima; base en y=0 (alto 300)
const ESTR='M0,-50 L15,-17 L50,-14 L24,10 L32,45 L0,27 L-32,45 L-24,10 L-50,-14 L-15,-17Z';
const copaY=(x,y,s,r=0,t=0)=>G(x,y,r,s,()=>{RR(-62,-36,124,36,8,'#3a5a9a');RR(-46,-58,92,26,8,'#e0a020');RR(-15,-116,30,64,6,'#ffc83a');for(const e of[-1,1])T(`M${e*62},-206 C${e*130},-216 ${e*116},-126 ${e*42},-124`,'#e8ac2a',15);F('M-80,-226 L80,-226 C80,-140 44,-104 0,-100 C-44,-104 -80,-140 -80,-226Z','#ffcf3a');F('M26,-226 L80,-226 C80,-140 44,-104 10,-101Z','rgba(170,90,0,.22)');T('M-56,-208 C-54,-160 -42,-140 -28,-126','rgba(255,255,255,.75)',11);RR(-90,-240,180,22,11,'#ffe08a');G(0,-288,.05*Math.sin(t*3),1.05,()=>{F(ESTR,'#ffd84a');T(ESTR,'#fff3b8',5)})});
// persona vista desde arriba
const arriY=(x,y,rot,s,{pelo='#33211a',ro='#3f78c4',piel='#efb48c',largo=0,cam=0,mI=[-60,-120],mD=[60,-120]}={})=>G(x,y,rot,s,()=>{O(12,16,130,84,'rgba(20,20,60,.22)');if(cam){RR(-46,-150,92,66,12,'#23233a');RR(-26,-186,52,44,10,'#3a3a56');O(0,-186,24,12,'#8ac8ff')}for(const[e,[hx,hy]]of[[-1,mI],[1,mD]]){T(`M${e*92},0 Q${e*112},-70 ${hx},${hy}`,ro,42);O(hx,hy,23,23,piel)}O(0,0,126,66,ro);O(0,-8,largo?84:72,largo?88:76,pelo);O(0,-72,16,14,piel);T('M-30,-40 Q0,-66 34,-36 M-44,-6 Q0,-34 46,-4','rgba(255,230,200,.18)',7)});
// marco de foto instantanea
const polar=(x,y,s,r,dib,tx)=>G(x,y,r,s,()=>{c.shadowColor='rgba(10,6,30,.4)';c.shadowBlur=26;c.shadowOffsetY=10;RR(-300,-340,600,700,10,'#fffaf2');c.shadowColor='transparent';c.save();c.beginPath();c.rect(-266,-306,532,530);c.clip();dib();c.restore();if(tx)texto(tx,0,316,70,'#3a3450',{w:900})});
// la foto: Messi bañando al bebe
const fotoY=(t,o={})=>{fondo([[0,'#5ac0d8'],[1,'#d8f4f4']],300);RR(-400,190,800,200,0,'#e8c090');chibi(-140,440,1.18,{...MES07,mx:.7,my:.6,boca:1.1,cejas:-.1,manoD:[150,-250]});bebT(80,226,.74,{t,mx:-.5,my:-.4,boca:1.5,pato:1,...o});};
const HEROE={f:o=>bebT(0,0,1,{...o,est:1}),z:.9};
