// Lo que comparten todos los videos de la serie: tiempos, personas, efectos de dibujo, el clip final y el reparto de escenas.
// Cada video define SUB (subtitulos), ESC (escenas), RAP (tramos rapidos), BARR (cortes con barrido) y negro(t) (el apagado).
const FIN=45.667,CORTE=33.3,CLIP=33.85,AMOR=34.86;
// mezcla de dos colores #rrggbb
const _hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mz=(a,b,k)=>{const p=_hx(a),q=_hx(b);k=clamp(k);return'#'+p.map((v,i)=>Math.round(lp(v,q[i],k)).toString(16).padStart(2,'0')).join('')};
const entero=t=>Math.round(t*30)/30;   // el cuadro exacto: los numeros y las letras no se desenfocan
function loma2(y){c.beginPath();c.moveTo(-W,H*1.6);for(let x=-W;x<=2*W;x+=40)c.lineTo(x,y+12*Math.sin(x*.006));c.lineTo(2*W,H*1.6);c.closePath();c.fill()}
// polvo de luz alrededor del foco
function polvo(x,y,r,n,t,a,s=9){for(let i=0;i<n;i++){const q=az(i,s)*TAU+t*(.1+.2*az(i,s+1)),d=r*(.25+.75*az(i,s+2));c.globalAlpha=a*(.3+.5*az(i,s+3))*(.6+.4*osc(t,.5,az(i,s+4)));O(x+Math.cos(q)*d,y+Math.sin(q)*d*.9+30*osc(t,.07,az(i,s+5)),2.2+2.6*az(i,s+6),2.2+2.6*az(i,s+6),'#ffe9b0')}c.globalAlpha=1}
// fase de aleteo continua (vueltas de ala) a partir de una velocidad por tramos
const aleteo=(t,p)=>{let f=0,d=1/120;for(let z=p[0][0];z<t;z+=d)f+=kf(z,p)*d;return f};
// chispa de golpe
function chispa(x,y,t,t0,s=1,col='#fff3c4'){const k=(t-t0)/.3;if(k<0||k>1)return;for(let i=0;i<9;i++){const a=i/9*TAU+.3,r0=(30+90*sal(k))*s,r1=(48+120*sal(k))*s;c.globalAlpha=1-k;T(`M${x+Math.cos(a)*r0},${y+Math.sin(a)*r0} L${x+Math.cos(a)*r1},${y+Math.sin(a)*r1}`,col,8*s*(1-k)+1)}c.globalAlpha=1}
function cientifico(x,y,s,mir,canas,t,p=0){G(x,y+4*osc(t,.5,p),0,s,()=>{F('M-78,300 L-78,92 C-78,36 -40,20 0,20 C40,20 78,36 78,92 L78,300Z','#f3f4ff');F('M30,300 L30,30 C58,36 78,52 78,92 L78,300Z','#d9dcf2');T('M0,40 L0,300','#cfd3ec',5);F('M-24,24 L0,66 L24,24Z','#5aa0d8');RR(-18,-10,36,44,14,'#e0a57e');O(0,-54,60,62,'#f4c39c');
  F(canas?'M-62,-56 C-70,-128 -30,-140 2,-138 C40,-138 70,-118 62,-54 C52,-80 30,-92 0,-92 C-30,-92 -52,-80 -62,-56Z':'M-62,-50 C-72,-130 -20,-146 14,-140 C52,-136 72,-106 62,-50 C54,-78 44,-86 16,-88 C-10,-78 -40,-84 -62,-50Z',canas?'#c9c7d6':'#4b2e22');
  for(const i of[-1,1]){O(i*25,-50,21,21,'#fff');O(i*25+mir[0]*8,-50+mir[1]*8,8.5,8.5,'#17122b');c.beginPath();c.arc(i*25,-50,23,0,TAU);T2('#2a2340',5.5)}T('M-3,-50 L3,-50','#2a2340',6);T(canas?'M-14,-12 q14,8 28,0':'M-12,-12 L12,-12','#9a4f3a',5);if(canas)F('M-26,-20 q26,-20 52,0 q-26,-4 -52,0Z','#c9c7d6')})}
function camara2(x,y,s,t){G(x,y,0,s,()=>{T('M0,40 L-86,330 M0,40 L86,330 M0,40 L0,330','#2a2350',15);RR(-150,20,300,26,10,'#3a3170');for(const i of[-1,1])G(i*86,0,0,1,()=>{RR(-74,-62,148,92,18,'#f7b52c','#b97a10',7);RR(-74,-62,148,20,[18,18,0,0],'rgba(255,255,255,.28)');O(0,-14,40,40,'#17203f');O(0,-14,30,30,'#33599a');O(0,-14,18,18,'#14264f');O(-11,-25,8,6,'#d8ecff');O(58,-46,8,8,osc(t,1.6)>0?'#ff3b46':'#8d2230')})})}
const cieloR=(t,e=1)=>{c.fillStyle=grad(0,-200,0,1500,[[0,'#0b0a2c'],[.45,'#221750'],[.8,'#4d2b6e'],[1,'#8a4a72']]);c.fillRect(-W,-H,W*3,H*2.6);c.save();c.globalCompositeOperation='screen';c.globalAlpha=.4;c.translate(700,700);c.rotate(-.7);c.scale(1,.22);c.fillStyle=rad(0,0,1200,[[0,'rgba(190,110,210,.8)'],[.5,'rgba(130,70,170,.35)'],[1,'rgba(90,50,140,0)']]);c.fillRect(-1300,-1300,2600,2600);c.restore();estrellas(130,17,t,1200,e)};
const mini=(t,s=.36,o={})=>busto(0,-8,s,{ella:1,mx:.7*osc(t,.23),my:.1,boca:.5,cejas:-.1,resp:osc(t,.3),...o});
function corredor(x,y,rot,s,f,dir=1){const az2='#4f8fe0',o='#3569b0';G(x,y,rot,[s*dir,s],()=>{const p=TAU*f,pi=(a,co)=>{const h=Math.sin(a)*.95,r=.35+.75*Math.max(0,Math.cos(a));G(-4,2,-h,1,()=>{T('M0,0 L0,46',co,26);G(0,46,r,1,()=>T('M0,0 L0,44 L14,46',co,21))})},br=(a,co)=>G(2,-62,Math.sin(a)*.9,1,()=>{T('M0,0 L0,36',co,19);G(0,36,-1.35,1,()=>T('M0,0 L0,34',co,17))});
  pi(p+Math.PI,o);br(p,o);G(0,-4*Math.abs(Math.sin(p)),.12,1,()=>{RR(-29,-84,56,96,26,az2);O(-6,-92,34,17,o);O(8,-120,34,36,'#efb48c');F('M-28,-112 C-36,-166 38,-174 44,-128 C28,-144 2,-140 -8,-126 C-12,-112 -20,-104 -28,-112Z','#2b1b2c');for(const i of[14,32]){O(i,-120,7,8,'#fff');O(i+2,-122,4,4.6,'#17122b')}T('M18,-102 q8,6 16,0','#8f3f3a',4)});pi(p,az2);br(p+Math.PI,'#6aa5ee')})}
function telefono(x,y,s,t,k){G(x,y,0,s,()=>{RR(-118,-10,236,440,34,'#07091d','#232a57',7);O(0,30,16,16,'#141a3a');O(0,30,8,8,'#2f4c8c')})}
function dedos(lado){for(let i=0;i<4;i++)RR(lado<0?-172:96,1.0*(70+i*62),78,50,25,'#efb48c')}
function chicoEspalda(x,y,s,t){G(x,y,0,s,()=>{T('M-20,0 L-22,-74 M20,0 L22,-74','#1d2347',30);RR(-58,-190,116,136,46,'#3f78c4');RR(-58,-190,40,136,[46,0,0,46],'rgba(10,14,50,.22)');T('M-54,-160 C-84,-140 -84,-100 -76,-70 M54,-160 C84,-140 84,-100 76,-70','#3667ab',28);O(0,-190,52,24,'#2d5c9f');O(0,-240,47,51,'#2b1b2c');T('M-8,-288 q-4,-16 10,-20 M8,-290 q6,-12 20,-10','#2b1b2c',9);T('M-22,-268 q16,-14 34,-10','rgba(255,230,190,.35)',7);O(-46,-232,9,14,'#e0a07a');O(46,-232,9,14,'#e0a07a');T('M-28,-160 C-10,-146 10,-146 28,-160','#2d5c9f',8)})}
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
let TF=null;   // tiempo del cuadro: decide la escena, para que el desenfoque nunca mezcle dos escenas en un corte
function escena(t){const f=TF==null?t:TF;if(f>=CORTE-1e-6){negro(Math.max(t,CORTE));return}const e=ESC.find(q=>f>=q[0]-1e-6&&f<q[1]-1e-6);t=clamp(t,e[0],e[1]-1e-4);let dx=0;for(const [z,s] of BARR)if(s){if(t<z&&t>z-.13)dx=-W*.55*Math.pow((t-z+.13)/.13,3);if(t>=z&&t<z+.2)dx=W*.5*Math.pow(1-(t-z)/.2,3)}
  if(dx){todo('#120c30')}c.save();if(dx)c.translate(dx,0);e[2](t);if(dx){c.restore();c.save()}c.restore()}
function textos(t){const s=SUB.find(q=>t>=q.a&&t<q.b);if(s&&t<CORTE)subtitulo(s,t)}
// ---------- persona de cuerpo entero (los pies en y=0) ----------
function chibi(x,y,s,{ella=0,dir=1,paso=0,anda=0,manoI,manoD,ro,ro2,pant,sent=0,...o}={}){const R=ro||(ella?'#c9425e':'#3f78c4'),pi=ella?'#f6bf98':'#efb48c',pa=pant||(ella?'#3b2a5e':'#27305f'),cx=()=>({ella,ro:R,...o});
  G(x,y,0,[s*dir,s],()=>{const sw=Math.sin(paso)*36*anda,bob=-Math.abs(Math.cos(paso))*9*anda;
    for(const i of[-1,1]){const fx=i*25+i*sw+(sent?70:0),lf=Math.max(0,i*Math.cos(paso))*24*anda;T(sent?`M${i*22},-60 Q${60+i*10},-96 ${fx},-18`:`M${i*23},-122 L${fx},${-20-lf}`,pa,40);RR(fx-22,-28-lf,60,28,14,'#f4f4fb')}
    G(0,bob+(sent?62:0),0,1,()=>{if(ella)busto(0,-376,.72,{...cx(),parte:'pelo'});const br=(sg,m,far)=>{const[hx,hy]=m||[sg*88,-122],mx=(sg*56+hx)/2+sg*(m?6:22),my=(-226+hy)/2+(m?34:0);T(`M${sg*52},-226 Q${mx},${my} ${hx},${hy}`,far?(ro2||(ella?'#a42f4b':'#2d5c9f')):R,34);O(hx,hy,21,21,pi)};
      br(-1,manoI,1);RR(-64,-262,128,160,50,R);RR(-64,-262,42,160,[50,0,0,50],'rgba(10,14,50,.16)');if(ella)F('M-62,-150 L62,-150 L96,-72 L-96,-72Z',R);busto(0,-376,.72,{...cx(),parte:'cabeza'});br(1,manoD,0)})})}
// ficha redonda con visto o equis
function ficha(x,y,ok,k,r=46){if(k<=0)return;G(x,y,0,k*r/46,()=>{c.shadowColor='rgba(10,6,30,.3)';c.shadowBlur=12;c.shadowOffsetY=5;O(0,0,46,46,'#fff');c.shadowColor='transparent';O(0,0,39,39,ok?'#1fa35b':'#d8324a');T(ok?'M-17,1 L-5,14 L18,-13':'M-14,-14 L14,14 M14,-14 L-14,14','#fff',10)})}
// bocadillo de pensamiento
function nube(x,y,s,k,f,col='#fffaf0'){if(k<=0)return;G(x,y,0,s*k,()=>{c.shadowColor='rgba(10,6,30,.25)';c.shadowBlur=16;c.beginPath();for(const[a,b,r]of[[-80,0,62],[0,-38,78],[82,-4,64],[40,38,58],[-42,40,56]]){c.moveTo(a+r,b);c.arc(a,b,r,0,TAU)}c.fillStyle=col;c.fill();c.shadowColor='transparent';f()})}
function negro(t){c.fillStyle='#000';c.fillRect(0,0,W,H)}
