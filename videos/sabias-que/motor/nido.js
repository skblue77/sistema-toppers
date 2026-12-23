// EL NIDO. SUB y FR (tiempos de la voz) vienen de voz_nido.js
// ---------- el juncal: h = hora (0 amanece, 1 mediodia, 2 atardecer, 3 noche) ----------
const HORAS=[['#7cc7e8','#c9ecf0','#ffe6b8','#8fd0d8','#a8cf92','#6bb065','#2f8450','#fff6d8'],['#3fa9e6','#9adcf2','#eaf8dc','#5fbcd6','#93cb7e','#52a559','#25764a','#fffbe2'],['#6a4296','#ee7a80','#ffc873','#de8480','#b8687a','#7d4a6a','#4a2c56','#ffe9a8'],['#120d3a','#3a2272','#8f4f92','#2c1e60','#3a2c70','#271c56','#17113d','#f4f1dc']];
const hora=h=>{h=clamp(h,0,3);const i=Math.min(2,Math.floor(h));return HORAS[i].map((v,j)=>mz(v,HORAS[i+1][j],h-i))};
function junco(x,y,h,w,col,t,p,esp){const v=osc(t,.17,p)*.05*h,lx=x+v+h*.04*(az(p*97,1)-.5)*4;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+v*.25,y-h*.55,lx,y-h);T2(col,w);const hj=(k,g)=>{const X=lp(x,lx,k*k),Y=y-h*k,l=h*(.20+.10*az(p*53,g+2));c.beginPath();c.moveTo(X,Y);c.quadraticCurveTo(X+g*l*.34,Y-l*.75,X+g*l*.85+v*.4,Y-l*.55);c.quadraticCurveTo(X+g*l*.30,Y-l*.45,X,Y+w*1.6);c.closePath();c.fillStyle=col;c.fill()};hj(.42,1);hj(.6,-1);hj(.76,1);if(esp)G(lx,y-h,v*.002,1,()=>RR(-w*1.25,-w*8,w*2.5,w*10,w*1.2,'#8a5230'))}
function juncos(n,s,y,h,w,col,t,cam=0,esp=0){for(let i=0;i<n;i++){const x=((az(i,s)*1700-cam)%1700+1700)%1700-310;junco(x,y+30*az(i,s+1),h*(.7+.5*az(i,s+2)),w*(.8+.5*az(i,s+3)),mz(col,'#ffffff',.10*az(i,s+4)),t,az(i,s+5),esp&&i%4==0)}}
function juncal(t,h=.4,{sol=[800,430],cam=0,lej=1}={}){const q=hora(h);c.fillStyle=grad(0,-200,0,1480,[[0,q[0]],[.55,q[1]],[1,q[2]]]);c.fillRect(-W,-H,W*3,H*3);if(h>2.2)estrellas(120,23,t,1100,ss(2.2,3,h));
  if(sol){luz(sol[0],sol[1],640,h>2.5?'214,226,255':'255,236,180',.62);O(sol[0],sol[1],92,92,q[7]);if(h<2.6)haces(sol[0],sol[1],14,1700,.13,t,4,'255,240,200')}
  for(let i=0;i<5;i++){const x=((az(i,111)*1700+t*9-cam*.1)%1700+1700)%1700-300,y=260+az(i,112)*560,s=.7+.7*az(i,113);c.globalAlpha=.55-.12*Math.max(0,h-1);G(x,y,0,s,()=>{for(const[a,b,r]of[[-70,10,44],[-16,-14,62],[52,0,50],[100,14,32]])O(a,b,r,r*.72,mz('#ffffff',q[1],.25));RR(-112,8,244,34,17,mz('#ffffff',q[1],.25))});c.globalAlpha=1}
  if(lej){juncos(26,121,1500,620,9,q[4],t,cam*.3,1);juncos(22,131,1530,760,13,q[5],t,cam*.6,1)}
  c.fillStyle=grad(0,1470,0,1950,[[0,mz(q[3],'#ffffff',.25)],[.12,q[3]],[1,mz(q[3],q[6],.75)]]);c.fillRect(-W,1480,W*3,1600);if(sol)luz(sol[0],1500,420,h>2.5?'214,226,255':'255,240,190',.4);
  for(let i=0;i<34;i++){const y=1496+Math.pow(az(i,141),1.4)*440,x=((az(i,142)*1500+t*16*(i%2?1:-1)-cam)%1500+1500)%1500-210,l=40+150*az(i,143)*(y-1400)/500;c.globalAlpha=.16+.3*az(i,144)*(.6+.4*osc(t,.4,az(i,145)));RR(x,y,l,5+4*(y-1490)/450,4,'#ffffff')}c.globalAlpha=1;
  for(let i=0;i<4;i++){const x=((i*430+90-cam)%1720+1720)%1720-300,y=1610+az(i,146)*230;G(x,y,0,1+.5*(y-1600)/300,()=>{c.beginPath();c.ellipse(0,0,86,24,0,.25,TAU-.12);c.lineTo(0,0);c.closePath();c.fillStyle=mz(q[5],q[3],.18);c.fill();if(i%2==0)for(let j=-2;j<=2;j++)G(16,-6,j*.45,1,()=>O(0,-24,10,24,h>2.5?'#b88ad0':'#ffd0e2'))})}}
function frente(t,h=.4,claro=0){const q=hora(h);if(claro){for(const[x,hh,w,p]of[[-70,900,24,.1],[10,600,19,.4],[1070,600,19,.7],[1150,900,24,.25]])junco(x,1990,hh,w,mz(q[6],q[5],p*.35),t,p,0);return}for(const[x,hh,w,p]of[[-30,1500,24,.1],[46,1180,20,.4],[128,820,17,.7],[1112,1560,25,.25],[1040,1220,21,.55],[960,860,17,.85]])junco(x,1990,hh,w,mz(q[6],q[5],p*.35),t,p,p==.4||p==.55)}
// ---------- el nido ----------
function nido(x,y,s,t,dentro,{h=.4,cana=1,rot=0,ancho=1}={}){const q=hora(h),n=clamp((h-1.4)/1.6),m=v=>mz(v,q[6],.42*n);if(cana)for(const[dx,hh,w,p]of[[-178,1150,19,.2],[150,1240,20,.5]])junco(x+dx*s*ancho,1560,hh,w,m('#6d9c4c'),t,p,0);G(x,y,rot+.006*osc(t,.3),[s*ancho,s],()=>{O(0,0,236,54,m('#5a3a22'));O(0,8,205,40,m('#3e2616'));dentro&&dentro();
    const B='M-240,-8 C-226,62 226,62 240,-8 C262,120 160,236 0,238 C-160,236 -262,120 -240,-8Z';F(B,m('#a8743c'));c.save();c.clip(P(B));for(let i=0;i<46;i++){const X=-260+az(i,151)*470,Y=10+az(i,152)*220,l=90+110*az(i,153);T(`M${X},${Y} q${l*.5},${26+20*az(i,154)} ${l},${-14+20*az(i,155)}`,m(['#c89352','#8a5a2c','#e0b472','#75491f'][i%4]),7+5*az(i,156))}O(0,236,250,80,'rgba(50,24,20,.28)');c.restore();
    for(let i=0;i<13;i++){const a=-1.45+i*.242,X=Math.sin(a)*238,Y=4+Math.cos(a)*46;T(`M${X},${Y} l${(az(i,157)-.5)*70+X*.12},${-14-26*az(i,158)}`,m(['#c89352','#e0b472','#8a5a2c'][i%3]),7)}
    T('M-238,-4 C-220,64 220,64 238,-4',m('#d3a05e'),17);T('M-232,4 C-214,72 214,72 232,4',m('#8a5a2c'),6);if(cana)for(const dx of[-178,150])T(`M${dx-26},${dx<0?70:80} q26,24 52,-2`,m('#e0b472'),12)})}
function rama(x,y,h){const q=hora(h);F(`M-200,${y+2} C${x*.3},${y-10} ${x*.7},${y+10} ${x},${y+4} C${x+40},${y+8} ${x+50},${y+22} ${x+10},${y+28} C${x*.7},${y+44} ${x*.3},${y+40} -200,${y+66}Z`,mz('#7a4a2b',q[6],.45));T(`M-200,${y+8} C${x*.3},${y-2} ${x*.7},${y+16} ${x},${y+10}`,mz('#c08a55',q[6],.35),7)}
// ---------- huevos ----------
const HU='M0,-50 C27,-50 38,-10 36,10 C34,36 15,46 0,46 C-15,46 -34,36 -36,10 C-38,-10 -27,-50 0,-50Z';
function huevo(x,y,s,rot=0,{dif=0,sd=1,a=1,gr=0}={}){G(x,y,rot,s*(1+.13*dif),()=>{F(HU,dif?'#d8dcb4':'#cfe3cb');c.save();c.clip(P(HU));for(let i=0;i<20;i++)O((az(i,sd)-.5)*76,(az(i,sd+7)-.55)*92,3+7*az(i,sd+3),3+5*az(i,sd+4),['#8a7a52','#6d6a4a','#a89a6a'][i%3]);O(18,18,34,46,'rgba(40,50,60,.14)');O(-13,-20,9,15,'rgba(255,255,255,.55)',.3);c.restore();if(gr>0)T(['M-34,2 L-18,-8 L-8,6 L6,-8 L18,4 L34,-6','M-8,6 L-14,22 M6,-8 L10,-26'][0],'#4a3a30',4*gr)},{a})}
// ---------- el pajarito (mira a la derecha, las patas en y=0) ----------
function pajarito(x,y,s,{t=0,dir=1,mx=.4,my=0,ab=1,triste=0,tipo='',boca=0,vuelo=0,com=0,rot=0,canse=0,estira=0,suda=0,pat=1}={}){const a='#b9824a',b='#8a5a30',d='#fdeecb';G(x,y,rot,[s*dir,s],()=>{const w=vuelo?Math.sin(vuelo*TAU):0,e=estira;
    if(pat){T('M-4,-34 L-10,0 l-14,2 M-10,0 l16,2 M22,-32 L20,0 l-14,2 M20,0 l16,2','#c98a5a',7)}else T('M-6,-26 l-16,16 M16,-26 l-12,18','#c98a5a',7);
    G(0,-e*8,-.12*e,1,()=>{
    if(vuelo)G(-2,-84,-w*.9,1,()=>F('M-22,10 C-70,-60 -96,-120 -70,-150 C-20,-140 26,-70 26,4Z',b));
    G(-46,-58,.10*w-.1*canse,1,()=>{F('M14,-22 L-104,2 L-108,26 L10,18Z',b);T('M0,-6 L-96,10','#6d4522',5)});
    O(0,-64,70,48,a,-.28);c.save();c.beginPath();c.ellipse(0,-64,70,48,-.28,0,TAU);c.clip();O(24,-36,66,40,d,-.28);c.restore();
    G(50,-112+10*canse,0,1,()=>{const H0=e*14;G(H0*.7,-H0,0,1,()=>{F('M-34,34 C-30,60 30,60 34,30Z',d);O(0,0,42,40,a);c.save();c.beginPath();c.arc(0,0,41,0,TAU);c.clip();O(14,30,38,26,d);c.restore();T('M-26,-16 Q-4,-34 22,-26',d,6);
      const q=boca*.5;G(36,-2,-q*.55-.25*e,1,()=>F('M-2,-10 L44,0 L-2,6Z','#5a4632'));G(36,2,q*.55-.25*e,1,()=>F('M-2,-2 L38,2 L-2,9Z','#7a6248'));
      if(com)G(72,4-8*e,.2,1,()=>{T(`M-4,-22 q14,10 2,22 q-12,12 4,${24+4*osc(t,3)}`,'#7ccf4a',13);O(-4,-24,8,8,'#5aa832')});
      ojos(-2,-8,15,{mx,my,tipo,ab,triste,t,lid:a,lid2:a});if(canse>.3)T('M-10,12 q8,5 16,2',b,4)});if(suda)for(let i=0;i<3;i++){const k=(t*1.3+i/3)%1;G(-24-44*k,-34-20*Math.sin(k*3)+34*k,-.5,.65,()=>F('M0,-16 C10,-1 11,11 0,12 C-11,11 -10,-1 0,-16Z','#8fd8ff'),{a:suda*(1-k)})}});
    if(vuelo)G(6,-88,w*.9-.2,1,()=>{F('M-24,10 C-66,-66 -84,-130 -56,-158 C-6,-144 34,-70 28,6Z','#a06c3a');T('M-10,-10 L-50,-126 M4,-10 L-30,-122',b,5)});else G(-6,-72,.10*canse,1,()=>{F('M30,-22 C6,-34 -40,-22 -78,26 C-40,34 14,30 34,4Z','#a06c3a');T('M10,-4 L-52,18 M20,8 L-26,22',b,5)})})})}
// ---------- la cria del cuco (mira a la derecha, el fondo en y=0) ----------
function cria(x,y,s,{t=0,dir=1,boca=.8,mx=.5,my=-.1,ab=1,alas=1,rot=0,ancho=1,grit=0,cab=[0,0,0,1]}={}){const a='#837b98',b='#5c5572',d='#ece4ee';G(x,y,rot,[s*dir*ancho,s],()=>{const v=osc(t,grit?9:5)*.10*alas,bob=(grit?5:3)*osc(t,grit?8:2.4);
    c.beginPath();for(let i=0;i<=90;i++){const q=i/90*TAU,r=1+.035*Math.abs(Math.sin(q*11));c.lineTo(Math.cos(q)*176*r,-168+Math.sin(q)*186*r)}c.closePath();c.fillStyle=a;c.fill();c.save();c.clip();O(70,-120,140,170,d);for(let i=0;i<8;i++)T(`M-30,${-250+i*36} q100,30 230,-4`,b,9);c.restore();
    G(-118,-210,.35+v,1,()=>{F('M0,-50 C-70,-30 -92,70 -64,150 C-20,120 30,40 34,-30Z',b);for(let i=0;i<4;i++)T(`M${-46+i*8},${106-i*36} q18,-4 34,-22`,d,6)});
    G(26+cab[0],-352+bob+cab[1],cab[2],[cab[3],1],()=>{c.beginPath();for(let i=0;i<=70;i++){const q=i/70*TAU,r=1+.035*Math.abs(Math.sin(q*9));c.lineTo(Math.cos(q)*112*r,Math.sin(q)*104*r)}c.closePath();c.fillStyle=a;c.fill();O(-62,-58,30,20,d,-.7);for(let i=0;i<4;i++)T(`M${-86+i*18},${30+i*9} q12,12 26,6`,b,7);
      const bk=Math.min(1,boca*2.2),h0=lp(24,52,bk),g=.03+.69*boca+(grit?.10*Math.abs(osc(t,8)):0);G(70,12,0,1,()=>{const A=(r,k)=>[Math.cos(k)*r,Math.sin(k)*r],u=A(lp(112,150,bk),-g-.05*bk),l=A(lp(100,136,bk),g+.05*bk);F(`M-14,${-h0} L${u[0]},${u[1]-8*bk} Q${64},0 ${l[0]},${l[1]+6*bk} L-14,${h0}Z`,mz('#f0a838','#ff5f34',bk));if(bk>.3)O(20,0,24+16*boca,10+34*boca,'#c22a1c');if(boca>.2)F(`M10,${26*boca+8} Q60,${34*boca+6} ${l[0]*.72},${l[1]*.8} Q50,${40*boca+16} 10,${40*boca+8}Z`,'#ff8f6a');T(`M-14,${-h0} Q60,${u[1]*.62-34*bk-10*(1-bk)} ${u[0]},${u[1]-8*bk}`,'#ffc44a',17);T(`M-14,${h0} Q56,${l[1]*.62+32*bk+10*(1-bk)} ${l[0]},${l[1]+6*bk}`,'#f0a838',17)});
      ojos(-2,-42,24,{mx,my,ab,t,lid:a,lid2:a})})})}
// ---------- cuco adulto (mira a la derecha) ----------
function cuco(x,y,s,{t=0,dir=1,vuelo=0,mx=.5,my=.2,ab=1,rot=0,antifaz=1}={}){const a='#7d8bab',b='#56617f',d='#f3f1f6';G(x,y,rot,[s*dir,s],()=>{const w=vuelo?Math.sin(vuelo*TAU):0;if(vuelo)G(0,-30,-w*.85,1,()=>F('M-40,10 C-110,-90 -120,-190 -84,-226 C-10,-190 44,-90 40,6Z',b));
    G(-90,10,.12+.05*w,1,()=>{F('M30,-34 L-190,-6 C-206,10 -200,26 -184,30 L30,34Z',b);for(let i=0;i<5;i++)O(-150+i*34,14,7,7,d)});
    O(0,0,120,74,a,-.18);c.save();c.beginPath();c.ellipse(0,0,120,74,-.18,0,TAU);c.clip();O(34,48,120,62,d,-.18);for(let i=0;i<8;i++)T(`M${-70+i*24},14 q16,34 4,74`,b,7);c.restore();T('M-6,68 L-12,104 l-14,6 M-12,104 l16,6 M26,64 L26,102 l-14,6 M26,102 l16,6','#ffc23c',9);
    G(98,-66,0,1,()=>{O(0,0,62,56,a);F('M46,-14 L104,8 L46,20Z','#3a3f55');F('M46,10 L92,12 L46,24Z','#ffc23c');if(antifaz){F('M-62,-34 C-30,-44 30,-46 62,-30 C64,-6 40,8 6,6 C-20,8 -52,4 -62,-34Z','#17122b');T('M-58,-22 L-92,-40 M-58,-18 L-94,-14','#17122b',10)}ojos(-10,-16,17,{mx,my,ab,t,lid:antifaz?'#17122b':a,lid2:antifaz?'#17122b':a})});
    if(vuelo)G(10,-34,w*.85-.1,1,()=>{F('M-44,10 C-104,-96 -104,-206 -62,-236 C14,-196 56,-90 46,6Z','#6b7898');T('M-24,-20 L-66,-190 M0,-20 L-34,-190',b,7)});else F('M44,-34 C0,-60 -90,-30 -150,20 C-90,44 10,40 52,4Z','#6b7898')})}
// recien nacido, sin plumas, con el hueco en la espalda
function recien(x,y,s,{t=0,rot=0,paso=0,dir=1}={}){G(x,y,rot,[s*dir,s],()=>{const a='#f2a48f',b='#d97f70';T(`M-30,-16 L${-52+8*Math.sin(paso)},4 M24,-14 L${36-8*Math.sin(paso)},4`,b,13);O(0,-40,62,40,a);O(-4,-72,34,13,b);O(8,-22,46,18,'rgba(255,230,215,.5)');G(34,-62,.6+.3*Math.sin(paso),1,()=>RR(-8,-4,16,46,8,b));G(62,-66,0,1,()=>{O(0,0,34,31,a);O(8,-6,17,15,'#8a4f6a');T('M-6,-6 q14,10 28,0','#5a2a45',5);F('M28,-4 L54,4 L28,12Z','#ffc44a')})})}
function pluma(x,y,rot,s,a=1){G(x,y,rot,s,()=>{F('M0,70 C-40,30 -36,-50 6,-90 C40,-50 36,30 0,70Z','#8b84a6');T('M2,-78 L0,104','#ece4ee',5);for(let i=0;i<4;i++)T(`M0,${40-i*30} l-20,-14 M0,${40-i*30} l20,-14`,'#5c5572',4)},{a})}
const vuel=(t,f)=>t*f;
// ---------- tiempos ----------
const S1=3.6,S2=6.02,S3=8.2,S4=10.95,S5=13.85,S6=17.08,S7=19.08,S8=22.2,S9=25.5,S10=27.18,S11=29.5,S12=31.95;
const NX=640,NY=1130;
// ---------- 1. gancho ----------
function e1(t){const lle=sal(li(.05,.55,t)),cel=ss(1.15,1.45,t),ir=0,z=lp(lp(1.32,1.0,ss(.7,1.6,t)),1.10,ss(2.6,3.5,t));CAM(lp(520,540,ss(.7,1.6,t)),lp(900,960,ss(.7,1.6,t)),z,.012*osc(t,.3),()=>{juncal(t,.35);const come=t>.62&&t<.95,baj=1-ss(.92,1.3,t);nido(NX,NY,1.12,t,()=>cria(44,96,1.22,{t,dir:-1,cab:[54*baj,104*baj,.42*baj,1],boca:t<.6?1:t<.95?.15:kf(t,[[1.0,.1],[1.25,1]]),mx:.8,my:t>2.7?-.1:.5,grit:t>1.2&&t<2.6?1:0}),{h:.35});
    const px=lp(-160,318,lle),py=lp(720,1112,lle);if(t<.52)pajarito(px,py,1.25,{t,vuelo:t*7,com:1,rot:.12,pat:0});else pajarito(318,1112,1.25,{t,mx:.7,my:-.8,com:t<.68?1:0,boca:come?0:.3,estira:come||t<.7?1:0,canse:cel,suda:cel,triste:.9*cel,ab:t>1.9&&t<2.05?.1:lp(1,.55,cel)});
    if(t>2.72){const k=pop(2.76,t,.25);G(190,800,.10*osc(t,1.2),k,()=>{c.font=MON(190,900);c.textAlign='center';c.lineWidth=22;c.strokeStyle='#17122b';c.strokeText('?',0,60);c.fillStyle='#ffe14f';c.fillText('?',0,60)})}frente(t,.35)});
  pastilla('¿SABÍAS QUE…?',290,pop(-.12,t,.35))}
// ---------- 2. el cuco deja su huevo ----------
const TH=5.02;
function e2(t){const mira=ss(3.62,3.85,t)*(1-ss(4.2,4.32,t)),baja=ss(4.28,4.62,t),va=li(5.38,5.95,t),z=lp(1.0,1.12,ss(4.2,5.0,t))-.08*va;CAM(lp(560,600,baja),lp(960,1000,baja),z,0,()=>{juncal(t,.7);const n=t>TH;
    if(t<4.3)cuco(lp(1240,905,mira),760,1.25,{t,dir:-1,mx:t<4.0?.9*osc(t,2.4):.2,my:.3,ab:1});
    const X=lp(lp(905,610,baja),1500,ent(va)),Y=lp(lp(760,1010,baja),300,ent(va)),vu=t<4.62||va>0;
    if(t>=4.3)cuco(X,Y-(vu?0:14*Math.abs(Math.sin((t-4.7)*16))*(t<TH?1:.2)),1.25,{t,dir:va>0?1:-1,vuelo:vu?t*6:0,mx:va>0?.7:.8*osc(t,1.8),my:va>0?-.2:.3,ab:t>TH-.08&&t<TH+.12?.2:1,rot:va>0?-.25:0});
    nido(NX,NY,1.12,t,()=>{huevo(-104,-16,1.12,-.25,{sd:1});huevo(6,-28,1.12,.12,{sd:2});huevo(104,-12,1.12,.3,{sd:3});if(n){const k=rebote(li(TH,TH+.3,t));huevo(-48,lp(-150,-8,k),1.12,-.05,{dif:1,sd:4})}},{h:.7});if(n&&t<TH+.5){const k=pop(TH,t,.2)*(1-li(TH+.3,TH+.5,t));G(NX-54,NY-150,0,k,()=>{for(let i=-2;i<=2;i++)G(0,60,i*.5,1,()=>T('M0,-66 L0,-104','#ffe14f',11))})}frente(t,.7)});
  if(t<4.3)pastilla('CUCO',330,pop(3.8,t,.25)*(1-ss(4.18,4.3,t)),'#56617f')}
// ---------- 3. casi igual a los demas ----------
function e3(t){const r=ss(7.28,7.45,t),z=lp(1.0,1.07,ss(S2,S3,t));CAM(540,960,z,0,()=>{juncal(t,.8);nido(540,1010,2.05,t,()=>{const P=[[-138,-20,-.30,1],[-44,-34,-.06,2],[50,-32,.10,4],[142,-16,.32,3]];P.forEach(([x,y,a,sd],i)=>{const m=t<7.28?.10*Math.sin(t*18)*(Math.floor((t-6.1)/.30)%4==i?1:0):0,e=i==2;huevo(x,y-(e?14*r:0),1.12+(e?.10*r:0),a+m,{dif:e?1:0,sd:sd,a:e?1:lp(1,.5,r)})})},{h:.8});
    // lupa que va probando huevo por huevo
    if(t<7.4){const f=kf(t,[[6.05,-160],[6.25,-138],[6.45,-138],[6.58,-44],[6.76,-44],[6.88,142],[7.06,142],[7.2,50],[7.4,50]]);const x=540+f*2.05,y=970+8*osc(t,2);T(`M${x+78},${y+84} L${x+160},${y+176}`,'#7a4a2b',34);c.beginPath();c.arc(x,y,116,0,TAU);c.fillStyle='rgba(210,240,255,.20)';c.fill();T2('#f3f6ff',20);c.beginPath();c.arc(x,y,128,0,TAU);T2('#3a3170',9)}
    if(r>0){const x=540+50*2.05,y=1010-48*2.05,k=pop(7.3,t,.25);c.beginPath();c.ellipse(x,y+8,112*k,130*k,.1,0,TAU);c.setLineDash([]);T2('#e8263e',15)}frente(t,.8)});
  if(t<7.28)pastilla('¿CUÁL ES EL SUYO?',330,pop(6.2,t,.25)*(1-ss(7.14,7.26,t)));else pastilla('ES ESTE',330,pop(7.32,t,.25),'#c9263f')}
// ---------- 4. nace y tira los demas huevos ----------
const CA=[9.42,9.86,10.28];   // cuando cae cada huevo
function e4(t){const nac=ss(8.62,8.8,t),i=t<CA[0]?0:t<CA[1]?1:t<CA[2]?2:3,z=lp(1.12,1.0,ss(S3,9.0,t));CAM(540,lp(1040,960,ss(S3,9,t)),z,0,()=>{juncal(t,1);const nx=470,ny=900,s=1.5;
    const T0=[8.95,9.5,9.94],bx=(k)=>lp(40,214,k),X=t<T0[0]?40:i<3?lp(40,214,ss(T0[i],CA[i],t))*(t<T0[i]?0:1)+(t<T0[i]?lp(214,40,ss(CA[i-1],T0[i],t)):0):lp(214,70,ss(CA[2]+.1,10.7,t));
    nido(nx,ny,s,t,()=>{const q=[[-128,-14,-.3,1],[-60,-26,-.1,2],[-150,6,.2,3]];q.forEach(([x,y,a,sd],j)=>{if(j>i||(j==i&&t<T0[i]))huevo(x,y,1.0,a,{sd})});
      if(t<8.62)huevo(40+3*Math.sin(t*60),-16,1.12,.05*Math.sin(t*50),{dif:1,sd:4,gr:ss(8.36,8.5,t)});else if(t<9.1){for(const g of[-1,1])G(40+g*70*sal(li(8.62,8.9,t)),-14-70*Math.sin(3.1*li(8.62,8.95,t))+30*li(8.62,8.95,t),g*1.6*li(8.62,8.95,t),1.12,()=>{c.save();c.beginPath();c.rect(-60,g<0?-80:-2,120,g<0?78:80);c.clip();F(HU,'#d8dcb4');c.restore()},{a:1-li(8.95,9.1,t)})}
      if(nac>0){const sube=i<3&&t>=T0[i]?ss(T0[i],CA[i],t):0;recien(X,-2-26*sube,1.15*nac,{t,rot:-.35*sube,paso:t*22,dir:t<T0[0]||(i<3&&t<T0[i])?-1:1});if(sube>0&&i<3)huevo(X-6,-96-30*sube,1.0,.3*sube,{sd:i+1})}},{h:1});
    // caen al agua
    CA.forEach((a,j)=>{if(t<a)return;const q=t-a,x=nx+214*s+q*120,y=ny-126*s+q*q*2300-q*160;if(y<1560)huevo(x,y,s,q*7,{sd:j+1});else{const tc=(160+Math.sqrt(160*160+4*2300*(1560-ny+126*s)))/(2*2300),k=clamp((q-tc)/.5),xx=nx+214*s+tc*120;if(k<1){for(const r of[1,.6]){c.beginPath();c.ellipse(xx,1566,170*k*r,34*k*r,0,0,TAU);T2(`rgba(255,255,255,${.9*(1-k)})`,8*(1-k)+1)}for(let m=0;m<7;m++){const w=-1.2+m*.4;O(xx+Math.sin(w)*150*k,1560-Math.cos(w)*230*k+300*k*k,10*(1-k)+1,12*(1-k)+1,'#f3fdff')}}}});frente(t,1)})}
// ---------- 5. grita como un nido entero ----------
function e5(t){const f=ss(12.2,12.55,t),z=lp(1.0,1.08,ss(S4,S5,t))+.006*osc(t,8);CAM(540,960,z,0,()=>{juncal(t,1.1);haces(660,900,18,1500,.22,t*3,9,'255,240,180');nido(620,1130,1.2,t,()=>{
      if(f>0){const g=[[-262,-70],[-222,-250],[-86,-372],[96,-384],[214,-236],[262,-60]];g.forEach(([x,y],i)=>{const k=pop(12.22+i*.07,t,.25);c.save();c.globalAlpha=.62*Math.min(1,k);cria(x,y,.40*k,{t:t+i*.17,dir:x>0?1:-1,boca:1,grit:1});c.restore()})}
      cria(0,50,.86,{t,dir:-1,boca:1,grit:1,mx:.3,ab:.9})},{h:1.1});
    // PI PI PI
    const n=Math.floor((t-11.0)/.075);for(let i=Math.max(0,n-13);i<=n;i++){const a=11.0+i*.075,k=(t-a)/1.0;if(k<0||k>1||a>13.6)continue;const w=-2.75+az(i,3)*2.0,r=(f>.5?330:230)+330*k,x=500+Math.cos(w)*r*(.95),y=770+Math.sin(w)*r*.8;G(x,y,(az(i,4)-.5)*.5,.7+.5*az(i,5),()=>{c.font=MON(74,900);c.textAlign='center';c.lineJoin='round';c.lineWidth=15;c.strokeStyle=['#c9263f','#d0673a','#7a3aa8'][i%3];c.strokeText('PI',0,0);c.fillStyle='#fff';c.fillText('PI',0,0)},{a:Math.sin(Math.PI*Math.sqrt(k))})}
    pajarito(212,1118,1.12,{t,mx:.8,my:-.6,tipo:'susto',boca:.6,suda:1,rot:.03*osc(t,6)});frente(t,1.1)});
  const p=pop(12.95,t,.3);if(p>0)letrero('1 CRÍA = RUIDO DE UN NIDO',540,330,-.02,p*.98,0,'#c9263f')}
// ---------- 6. vuela todo el dia ----------
const VIA=t=>kf(t,[[13.9,0],[14.8,1.5],[17.05,8.5,'l']]);
function e6(t){const k=li(S5,16.95,t),h=lp(.05,2.25,k),a=lp(Math.PI*1.02,-.02,k),sx=540+Math.cos(a)*470,sy=1120-Math.sin(a)*760,v=VIA(t),f=v-Math.floor(v),ida=f<.5,q=ida?f*2:2-f*2,c0=ss(14.4,16.8,t);CAM(540,960,1.0,0,()=>{juncal(t,h,{sol:[sx,sy]});nido(730,1150,1.0,t,()=>cria(10,70,lp(.74,.86,k),{t,dir:-1,boca:1,grit:1}),{h});
    // viene con comida (de izquierda a derecha) y vuelve por mas
{const x=lp(-190,452,q),y=lp(720,1010,q)-150*Math.sin(q*Math.PI)*(ida?1:1.6)+c0*20*Math.sin(t*9);pajarito(x,y,1.2,{t,dir:ida?1:-1,vuelo:t*lp(5,7,k),com:ida?1:0,pat:0,rot:ida?.12:-.10,canse:c0,triste:.8*c0,ab:lp(1,.55,c0),suda:c0})}
    frente(t,h)});
  numero((n=>n>=99?'+99':String(n))(Math.round(kf(entero(t),[[14.0,1],[14.8,6],[16.7,99,'i']]))),'VIAJES','#fff6c9',400,pop(14.05,t,.28),1+.05*Math.max(0,osc(t,4)))}
// ---------- 7. mas grande que el ----------
function e7(t){const e=t<17.62?0:t<18.12?1:2,tt0=[17.1,17.62,18.12][e],S=[.40,.80,1.42],s0=e?S[e-1]:.40,s=lp(s0,S[e],pop(tt0,t,.32)),z=lp(1.08,1.0,ss(17.6,18.3,t));CAM(540,960,z,(e==2?.012*Math.sin((t-18.12)*50)*Math.exp(-(t-18.12)*7):0),()=>{juncal(t,1.2);const an=lp(1,1.22,ss(17.5,18.4,t));nido(640,1150,1.05,t,()=>cria(0,lp(20,110,(s-.4)/1.02),s/1.05,{t,dir:-1,boca:e==2?.9:.6,mx:.6,my:.7,ancho:1/an}),{h:1.2,ancho:an,rot:e==2?.03*osc(t,1.2):0});pajarito(222,1140,1.12,{t,mx:.7,my:lp(-.1,-.95,(s-.4)/1.02),com:1,estira:e==2?.4:0,tipo:e==2?'susto':'',canse:.3});frente(t,1.2)});
  pastilla(['DÍA 1','DÍA 7','DÍA 17'][e],320,lp(.8,1,pop(tt0,t,.2)),['#2f8450','#d0673a','#c9263f'][e])}
// ---------- 8. se para en su espalda ----------
function e8(t){const va=ss(19.12,19.72,t),z=lp(lp(1.0,1.30,ss(20.1,21.3,t)),1.36,ss(21.3,22.1,t)),es=ss(20.35,21.2,t),da=t>21.56;CAM(lp(540,570,ss(20.1,21.3,t)),lp(960,800,ss(20.1,21.3,t)),z,0,()=>{juncal(t,1.4,{sol:[210,420]});nido(520,1290,1.2,t,()=>cria(0,110,1.36,{t,dir:1,cab:[96,34,.98,-1],boca:da?lp(.95,.02,ss(21.72,21.86,t)):.95,mx:.7,my:.1,ab:t>20.0&&t<20.1?.1:1}),{h:1.4,ancho:1.12});
    // el pajarito aterriza en la espalda y se estira hasta la boca
    const x=lp(-150,428,va),y=lp(520,864,va)-160*Math.sin(va*3.1);const vib=es*3*Math.sin(t*46)*(da?0:1);if(va<1)pajarito(x,y,1.2,{t,vuelo:t*7,com:1,pat:0,rot:.15});else pajarito(x+vib+14*es,y-2*es,1.2,{t,com:da?0:1,estira:es*1.5,rot:.20*es,mx:.9,my:-.2,suda:es,ab:da?.15:lp(1,.8,es),triste:.5*es,boca:da?.3:0});
    if(t>21.56&&t<21.75){const k=li(21.56,21.75,t);T(`M${lp(606,668,k)},${lp(706,800,k)} q14,10 2,24 q-12,12 4,22`,'#7ccf4a',15)}if(t>21.75&&t<22.05)chispa(630,760,t,21.75,1.2,'#fff3c4');frente(t,1.4,1)})}
// ---------- 9. un dia se va volando ----------
function e9(t){const s=li(23.0,24.7,t),h=lp(1.7,2.15,ss(S8,S9,t)),des=ss(22.75,22.95,t),z=lp(1.0,1.06,ss(S8,S9,t));CAM(540,960,z,0,()=>{juncal(t,h,{sol:[815,lp(700,900,ss(S8,S9,t))]});const fx=lp(520,1010,Math.pow(s,.8)),fy=lp(860,330,Math.pow(s,.75))-40*Math.sin(s*9)*(1-s),fs=lp(1.25,.20,Math.pow(s,.62));
    if(t<23.0){nido(520,1210,1.2,t,()=>cria(0,110-26*des*Math.abs(osc(t,2.5)),1.30,{t,dir:1,boca:.05,mx:.7,my:-.5,alas:1+4*des}),{h,ancho:1.1})}else{nido(520,1210,1.2,t,null,{h,ancho:1.1,rot:.05*Math.exp(-(t-23)*3)*Math.sin((t-23)*14)})}
    pajarito(262,1192,1.2,{t,mx:t<23?.8:.9,my:lp(-.6,-.9,s),com:t<24.75?1:0,triste:ss(23.6,24.3,t),canse:.3+.5*ss(24,24.6,t),ab:t>24.1&&t<24.2?.1:1,boca:t>23.2&&t<23.9?.8*Math.max(0,osc(t,3)):0});
    if(t>=23.0)cuco(fx,fy,fs*1.15,{t,vuelo:t*4.2,mx:.8,my:-.3,antifaz:0,rot:-.30});
    if(t>23.05)for(let i=0;i<4;i++){const q=t-23.05-i*.12;if(q<0)continue;pluma(540+[-60,60,130,-10][i]+50*Math.sin(q*2.4+i),930+q*170+[0,-40,20,-90][i],.6*Math.sin(q*2.4+i+1),.42,1-ss(1.6,2.4,q))}
    if(t>=24.75){const q=t-24.75;T(`M${352+q*20},${1086+q*q*1500} q14,10 2,22 q-12,12 4,22`,'#7ccf4a',14)}frente(t,h,1)})}
// ---------- 10. tu tambien le diste todo ----------
const hasta=(y,f)=>{c.save();c.beginPath();c.rect(-900,-2400,1800,2400+y);c.clip();f();c.restore()};
const ellaN=(t,o={},s=1.62)=>hasta(110,()=>chibi(24,268,s,{ella:1,mx:-.5,my:.35,boca:.35,resp:osc(t,.3),...o}));
function e10(t){const k=ss(S9,26.3,t);CAM(lp(480,540,k),960,lp(1.14,1.0,k),0,()=>{juncal(t,2.75,{sol:[850,400]});nido(NX,NY,1.12,t,()=>ellaN(t,{ab:t>26.2&&t<26.3?.1:1,manoI:[-128,-250],manoD:[92,-190],boca:.8}),{h:2.75});rama(330,1118,2.75);chibi(262,1120,.66,{mx:.7,my:-.7,boca:.6,cejas:-.2,manoD:[96,-330],manoI:[64,-322]});const y=1118-392*.66-30+8*osc(t,1.2);luz(330,y,150,'255,120,150',.6);corazon(330,y,.62);frente(t,2.75,1)})}
// ---------- 11. tu tiempo, tu paz, tu corazon ----------
const reloj=(t)=>{O(0,0,86,86,'#ffd34f');O(0,0,70,70,'#fffaf0');for(let i=0;i<12;i++)G(0,0,i*TAU/12,1,()=>T('M0,-60 L0,-52','#17122b',6));G(0,0,t*5,1,()=>T('M0,6 L0,-46','#d8324a',8));G(0,0,t*.7,1,()=>T('M0,6 L0,-32','#17122b',10));O(0,0,9,9,'#17122b')};
const paz=(t)=>{G(0,0,0,1.0,()=>{G(-10,-14,.5*osc(t,2.4),1,()=>F('M-24,8 C-50,-50 -40,-90 -10,-96 C24,-66 30,-20 22,10Z','#e4ecff'));F('M-92,10 C-60,-10 -44,-20 -10,-22 C16,-46 58,-52 70,-24 C66,16 26,42 -14,36 C-44,34 -62,26 -92,10Z','#fff');F('M66,-26 L94,-16 L66,-12Z','#ffb03c');O(52,-28,6,6,'#17122b');T('M84,-14 q20,14 14,40','#5aa84a',5);O(102,14,9,5,'#5aa84a',.6);O(90,24,9,5,'#5aa84a',-.6)})};
const DAR=[[27.27,reloj,'TIEMPO','#d08a1c'],[27.84,paz,'PAZ','#2f86c9'],[28.46,()=>corazon(0,0,1.25),'CORAZÓN','#c9263f']];
function e11(t){const n=DAR.filter(d=>t>=d[0]).length,gr=[0,.25,.55,1][n],z=lp(1.02,1.12,ss(S10,S11,t));CAM(540,lp(960,930,ss(S10,S11,t)),z,0,()=>{juncal(t,2.85,{sol:null});luz(300,820,560,'255,190,150',.30*(1-.6*gr));nido(700,1240,1.3,t,()=>hasta(110,()=>{chibi(30,250,1.62,{ella:1,mx:-.6,my:t>28.9?-.1:.2,boca:.5,manoI:[-134,lp(-226,-250,osc(t,1))],manoD:[86,-176]});}),{h:2.85});rama(360,1318,2.85);
    // lo que ya le dio se queda amontonado en el nido
    chibi(236,1318,1.36,{ro:mz('#3f78c4','#6d7284',gr),ro2:mz('#2d5c9f','#4d5266',gr),mx:.7,my:-.1,boca:lp(.9,-.9,gr),cejas:lp(-.2,1,gr),ab:lp(1,.62,gr),manoD:[116,-262],manoI:[-84,-130],resp:osc(t,.3)});
    if(n==3){const a=ss(28.5,28.7,t);G(236+6,1318-196*1.36,0,.62*a,()=>{F(COR,'#1c1836');c.save();c.setLineDash([10,9]);T(COR,'#cfd3ec',5);c.restore()})}
    DAR.forEach(([a,f],i)=>{const k=li(a+.16,a+.50,t),p=pop(a-.04,t,.18);if(p<=0||t>a+1.05&&k>=1&&false)return;const x0=i==2?242:236+150*1.36,y0=i==2?1052:1318-300*1.36,x1=[560,700,640][i],y1=[1170,1150,1090][i],q=k*k*(3-2*k);if(k>=1){G(x1,y1+4*osc(t,1,i*.3),[-.3,.15,.1][i],.66,()=>f(t))}else G(lp(x0,x1,q),lp(y0,y1,q)-260*Math.sin(q*Math.PI),q*.8*(i%2?-1:1),p*lp(1.0,.66,q),()=>f(t))});frente(t,2.85,1)});
  DAR.forEach(([a,,s,co],i)=>{const b=i<2?DAR[i+1][0]:S11;pastilla('TU '+s,320,pop(a,t,.2)*(1-ss(b-.08,b-.01,t)),co)})}
// ---------- 12. se fue ----------
function alasE(t,k){for(const g of[-1,1])G(g*44,-232,g*(.35+.55*Math.sin(t*TAU*2.6))*k,[g*k,k],()=>{F('M-6,10 C60,-110 190,-190 270,-170 C286,-120 220,-20 120,26 C70,46 20,40 -6,10Z','#6b7898');F('M10,14 C70,-20 150,-40 236,-52 C200,-10 150,20 110,30 C70,42 30,36 10,14Z','#56617f');for(let i=0;i<4;i++)O(70+i*42,-34-i*20,8,8,'#f3f1f6')})}
function e12(t){const w=ss(29.95,30.4,t),s=ent(li(30.5,31.8,t)),m=li(30.5,31.8,t),z=lp(1.0,1.05,ss(S11,S12,t));CAM(540,960,z,0,()=>{juncal(t,2.9,{sol:[870,360]});const X=lp(720,1010,m*m),Y=lp(1424,560,Math.pow(m,1.25)),S=lp(1.45,.42,Math.pow(m,.8)),el=()=>{G(X,Y,.12*m,S,()=>alasE(t,w));chibi(X,Y,S,{ella:1,mx:t<30.0?-.5:.8,my:t<30?.2:-.4,boca:t<30?-.1:.6,cejas:t<30?.3:-.2,manoI:t>29.7&&t<30.3?[-60+30*osc(t,4),-170]:[-104,-190],manoD:t>29.7&&t<30.3?[60-30*osc(t,4),-176]:[108,-210]})};
    if(Y>1225){nido(700,1240,1.3,t,()=>hasta(110,()=>G(0,0,0,1/1.3,()=>{c.translate(-700,-1240);el()})),{h:2.9,rot:m>0?.04*Math.exp(-(t-30.5)*3)*Math.sin((t-30.5)*14):0})}else{nido(700,1240,1.3,t,null,{h:2.9,rot:.04*Math.exp(-(t-30.5)*3)*Math.sin((t-30.5)*14)});el()}
    rama(360,1318,2.9);chibi(236,1318,1.36,{ro:'#6d7284',ro2:'#4d5266',mx:.8,my:lp(0,-.9,m),boca:-.9,cejas:1,ab:.8,manoD:[lp(110,140,w),lp(-200,-372,m)],manoI:[-84,-130],resp:osc(t,.3)});G(242,1318-196*1.36,0,.62,()=>{F(COR,'#1c1836');c.save();c.setLineDash([10,9]);T(COR,'#cfd3ec',5);c.restore()});
    if(m>0)for(let i=0;i<5;i++){const q=t-30.52-i*.11;if(q<0)continue;pluma(720+[-40,50,110,0,-90][i]+50*Math.sin(q*2.4+i),1010+q*190-[0,60,20,110,40][i],.6*Math.sin(q*2.4+i+1),.42,1-ss(1.2,1.9,q))}frente(t,2.9,1)})}
// ---------- 13. nunca fue tuya ----------
const SL=t=>[540,kf(t,[[S12,930],[32.75,1090],[33.3,1720,'i']])];
function e13(t){const k=ss(S12,33.2,t),z=lp(1.0,1.13,k),h=lp(2.35,2.9,k);CAM(540,lp(960,1010,k),z,0,()=>{juncal(t,h,{sol:null,lej:0});const[sx,sy]=SL(t);c.save();c.beginPath();c.rect(-W,-H,W*3,H+1480);c.clip();luz(sx,sy,900,'255,190,110',.8);O(sx,sy,235,235,'#ffd98a');haces(sx,sy,18,1700,.16,t,6,'255,200,140',Math.PI,TAU);c.restore();for(let i=0;i<9;i++){const w=(170-i*15)*(1-.5*k);RR(sx-w+14*osc(t,.8,i*.2),1494+i*26,2*w,10,5,`rgba(255,217,138,${(.75-.07*i)*(1-.4*k)})`)}
    const q=hora(h);juncos(14,161,1530,560,13,q[6],t,0,1);nido(540,1180,1.25,t,()=>chicoEspalda(0,78,1.06,t),{h:Math.max(h,2.6)});const y=lp(620,1130,Math.pow(li(S12,33.1,t),.9));pluma(300+70*osc(t,.55),y,.7*osc(t,.55,.25),.62);frente(t,3)})}
function negro(t){c.fillStyle='#000';c.fillRect(0,0,W,H);const k=1-li(CORTE,CORTE+.18,t);if(k>0){RR(540-190*k,1470,380*k,7*k+1,4,'#ffd98a');luz(540,1472,230*k,'255,190,110',.5*k)}}
const ESC=[[0,S1,e1],[S1,S2,e2],[S2,S3,e3],[S3,S4,e4],[S4,S5,e5],[S5,S6,e6],[S6,S7,e7],[S7,S8,e8],[S8,S9,e9],[S9,S10,e10],[S10,S11,e11],[S11,S12,e12],[S12,CORTE,e13]];
const RAP=[[0,.6],[4.2,4.7],[5.3,6.02],[9,10.7],[13.85,17.08],[19.1,19.8],[22.7,24.4],[27.2,29],[29.9,31.95]];
const BARR=[[S4,1],[S7,1],[S10,1]];
