// EL PEZ DEL ABISMO. SUB y FR (tiempos de la voz) vienen de voz_pez.js
// ---------- ella: el pez abisal (mira a la izquierda) ----------
const CU='M-318,-8 C-300,-120 -190,-250 0,-262 C170,-270 290,-160 350,-50 L350,60 C300,180 180,268 20,268 C-60,268 -110,240 -140,200 C-100,150 -70,110 -62,70 C-130,60 -240,40 -318,-8Z',
  MA='M-62,62 C-52,150 -90,218 -150,230 C-250,244 -340,180 -356,72 C-350,48 -326,46 -312,66 C-270,122 -160,130 -62,62Z';
const cebo=(t)=>[-352+14*osc(t,.34),-250+16*osc(t,.27,.2)];
function ella(x,y,s,{t=0,boca=.3,on=1,mx=-.4,my=.2,ab=1,rot=0,amb=0,cor=0,sil=0,dir=1}={}){const[lx,ly]=cebo(t),br=.10+.90*on;const K=(a,b)=>sil?'#05040f':mz(a,b,.0);
  const piel=()=>{const g=rad(lx+60,ly+90,820,[[0,mz('#3a1a48','#ff9fc0',br)],[.28,mz('#2c133c','#c2508a',br)],[.62,mz('#1c0d2e','#6d2a66',br*.9+amb)],[1,mz('#10081f','#38184c',br*.9+amb)]]);return sil?'#070512':g};const osp=sil?'#070512':mz('#170b27','#57215a',br*.9+amb),bor=sil?'#070512':mz('#231039','#a8467e',br*.9+amb);
  G(x,y,rot,[s*dir,s],()=>{const w=osc(t,.8)*.16;
    // cola y aletas
    G(338,4,w,1,()=>{F('M-20,-46 C70,-150 170,-190 210,-150 C190,-70 190,70 210,160 C160,196 70,150 -20,50Z',osp);for(let i=-3;i<=3;i++)T(`M0,${i*9} Q100,${i*26} 188,${i*46}`,bor,9)});
    G(120,-236,w*.5,1,()=>{F('M-90,20 C-70,-90 40,-140 110,-96 C100,-40 110,0 130,50Z',osp);for(let i=0;i<4;i++)T(`M${-50+i*44},14 L${-26+i*42},${-58-10*Math.sin(i)}`,bor,8)});
    G(130,240,-w*.5,1,()=>{F('M-70,-20 C-60,70 40,120 100,80 C90,30 100,0 120,-50Z',osp);for(let i=0;i<4;i++)T(`M${-40+i*38},-12 L${-14+i*36},${52+8*Math.sin(i)}`,bor,8)});
    // cana con la luz
    const cana=`M-96,-232 C-120,-380 -270,-420 ${lx},${ly-46}`;T(cana,osp,17);T(cana,bor,8);
    // boca
    const rj=lp(.26,-.30,boca);c.save();c.translate(-62,80);c.rotate(rj);c.translate(62,-80);const dj=()=>{for(let i=0;i<8;i++){const k=i/7,X=lp(-322,-128,k),Y=62+34*Math.sin(k*2.6)+10,h=[64,38,86,46,70,36,56,30][i];F(`M${X-11},${Y+6} Q${X+4},${Y-h*.5} ${X+10-6*k},${Y-h} Q${X+15},${Y-h*.4} ${X+13},${Y+6}Z`,sil?'#070512':mz('#5a5574','#f2f6ff',br))}};c.restore();
    c.save();c.beginPath();c.moveTo(-40,60);c.lineTo(-300,-8);const a=rj,px=-312+62,py=66-80,ex=-62+px*Math.cos(a)-py*Math.sin(a),ey=80+px*Math.sin(a)+py*Math.cos(a);c.quadraticCurveTo(-338,(ey)/2,ex,ey);c.quadraticCurveTo(-160,ey*.55+130,-60,190);c.closePath();c.fillStyle=sil?'#070512':mz('#0a0412','#5a1030',br*.8);c.fill();if(!sil){c.clip();O(-150,130,120,60,mz('#160718','#b8305a',br*.7))}c.restore();
    G(-62,80,rj,1,()=>{c.translate(62,-80);dj();F(MA,piel());T('M-340,84 C-320,170 -250,220 -160,214',osp,10)});
    F(CU,piel());c.save();c.clip(P(CU));if(!sil){for(let i=0;i<20;i++){const X=-190+az(i,3)*520,Y=-220+az(i,4)*450,r=9+20*az(i,5);O(X,Y,r,r*.8,i%3?osp:bor)}O(60,300,360,110,'rgba(14,4,36,.35)');for(let i=0;i<3;i++)T(`M${70+i*34},${-40+i*6} q26,54 0,104`,osp,10)}c.restore();
    for(let i=0;i<9;i++){const k=i/8,X=lp(-306,-104,k),Y=lp(-2,60,k)-6*Math.sin(k*3),h=[92,48,74,40,82,44,62,36,40][i];F(`M${X-12},${Y-4} Q${X+2},${Y+h*.45} ${X+4+10*k},${Y+h} Q${X+14},${Y+h*.4} ${X+14},${Y}Z`,sil?'#070512':mz('#6a6484','#ffffff',br))}
    // aleta del costado
    G(150,96,.2+w*1.4,1,()=>{F('M-20,-34 C50,-70 130,-50 150,-6 C130,50 50,64 -16,34Z',osp);for(let i=-1;i<=1;i++)T(`M0,${i*12} L122,${i*28-4}`,bor,8)});
    // ojo con pestanas
    if(!sil){const X=-150,Y=-118;O(X,Y,50,46,osp);c.save();c.beginPath();c.ellipse(X,Y,38,36,0,0,TAU);c.clip();O(X,Y,38,36,mz('#8a7a40','#fff2a8',.3+.7*on));O(X+mx*14,Y+my*12,17,21,'#17082a');O(X+mx*14-6,Y+my*12-8,6,6,'#fff');c.fillStyle=mz('#231039','#b04a86',br);c.save();c.translate(X,Y);c.rotate(-.30);c.fillRect(-60,-70,120,lp(76,40,ab)-4);c.restore();c.restore();for(let i=0;i<3;i++)T(`M${X-36+i*22},${Y-28-i*5} l${-22+i*9},${-24-i*3}`,mz('#0d0618','#2a0d2e',br),8);O(X+70,Y+100,30,16,`rgba(255,110,150,${.35*br})`)}
    // la luz
    luz(lx,ly,520*lp(.3,1,on),cor?'255,120,170':'140,240,255',.85*on);luz(lx,ly,190,'255,255,255',.55*on);if(cor)corazon(lx,ly+4,lerpCor(on),{});else{O(lx,ly,34,38,mz('#2c4a66','#9df4ff',on));O(lx-4,ly-4,22,25,mz('#36546c','#f3ffff',on))}for(let i=-1;i<2;i++)T(`M${lx+i*14},${ly+34} q${i*8},18 ${i*12+6*osc(t,.7,i*.2)},38`,mz('#2c4a66',cor?'#ff9fc0':'#9df4ff',on),6)})}
const lerpCor=on=>lp(.8,1.05,on);
// ---------- el: el machito (mira a la derecha) ----------
function el(x,y,rot,s,{t=0,al=1,ojo=1,col=0,mx=.5,my=0,tipo='',ab=1,triste=0,boca=0,vel=1.6,a=1,luzz=0}={}){const A=mz('#58a6ff','#b0467e',col),B=mz('#2f62c4','#7a2f68',col),D=mz('#a9d8ff','#e08ab0',col),w=osc(t,vel)*.34;G(x,y,rot,s,()=>{
    if(al>.02){G(-66,0,w,[al,al],()=>{F('M8,-16 C-40,-62 -84,-66 -94,-50 C-76,-16 -76,16 -94,52 C-82,66 -38,58 8,16Z',B);for(let i=-1;i<=1;i++)T(`M-6,${i*6} L-78,${i*34}`,D,5)});
      G(-8,-44,w*.4,al,()=>{F('M-34,10 C-30,-34 14,-54 40,-34 C34,-12 38,4 40,14Z',B);T('M-10,4 L4,-26 M12,4 L24,-24',D,5)});G(-8,44,-w*.4,al,()=>{F('M-28,-8 C-20,24 16,34 34,18 C28,4 30,-4 32,-10Z',B)})}
    O(0,0,78,50,A);c.save();c.beginPath();c.ellipse(0,0,78,50,0,0,TAU);c.clip();O(6,34,84,30,'rgba(255,255,255,.24)');O(-14,-36,56,14,'rgba(255,255,255,.18)');c.restore();
    if(al>.02)G(-12,14,.5+w*1.3,al,()=>{F('M8,-14 C-22,-26 -52,-14 -54,2 C-46,22 -14,22 8,10Z',B);T('M-2,-4 L-40,-6 M-2,2 L-38,8',D,4)});
    if(ojo>0){c.save();c.globalAlpha*=ojo;ojos(26,-12,19,{mx,my,tipo,ab,triste,t,lid:A,lid2:A});c.restore()}if(ojo<1){c.save();c.globalAlpha*=1-ojo;T('M12,-10 q12,8 24,0 M44,-10 q10,8 20,0',B,5);c.restore()}
    T(`M50,${24-boca*3} q12,${10*boca} 22,${-6*Math.abs(boca)}`,mz('#173a86','#4a1a46',col),6);O(70,2,4,5,B)},{a});if(luzz)luz(x+20*s,y,130*s,'120,220,255',luzz)}
// ---------- el mar ----------
function mar(t,p=1,cam=0,{nieve=1,med=1,suelo=1,rosa=0}={}){const q=(a,b,d)=>{const m=p<.5?mz(a,b,p*2):mz(b,d,p*2-1);return rosa?mz(m,'#4a1c56',rosa*.5):m};c.fillStyle=grad(0,-200,0,1950,[[0,q('#8ff0ee','#1d6fb0','#0a2352')],[.45,q('#2bb8cf','#114a8c','#071537')],[1,q('#0f7fb0','#0a2c66','#030718')]]);c.fillRect(-W,-H,W*3,H*3);
  if(p<.75)haces(540,-520,16,2600,.42*(1-p/.75),t,5,'235,255,240',.6,2.54);
  if(med&&p>.5){for(let i=0;i<3;i++){const x=((az(i,61)*1500-cam*.25+t*14*(i%2?1:-1))%1500+1500)%1500-200,y=330+az(i,62)*820+30*osc(t,.12,i*.3),s=.55+.35*az(i,63),k=.5+.5*osc(t,.45,i*.3),co=i%2?'255,130,220':'120,220,255';luz(x,y,190*s,co,.34*(p-.5)*2);G(x,y,.1*osc(t,.1,i),s,()=>{for(let j=-2;j<=2;j++){c.beginPath();c.moveTo(j*17,10);c.bezierCurveTo(j*20+14*osc(t,.5,j*.2),60,j*14-14*osc(t,.5,j*.2+.3),120,j*22,170+20*Math.abs(j));T2(`rgba(${co},.35)`,5)}c.save();c.scale(1+.08*k,1-.10*k);F('M-62,12 C-62,-62 62,-62 62,12 C44,2 34,20 20,10 C8,2 -8,2 -20,10 C-34,20 -44,2 -62,12Z',`rgba(${co},.5)`);O(-16,-26,18,9,'rgba(255,255,255,.4)');c.restore()},{a:.75*(p-.5)*2})}}
  if(suelo)fondoMar(t,cam,p);if(nieve)for(let i=0;i<70;i++){const z=.4+az(i,53),x=((az(i,51)*1400-cam*z*.8+18*osc(t,.1,az(i,54)))%1400+1400)%1400-160,y=((az(i,52)*2100+t*34*z)%2100+2100)%2100-90,r=1.6+3.4*az(i,55);c.globalAlpha=(.20+.5*az(i,56))*(.4+.6*p);O(x,y,r,r,'#d6f0ff')}c.globalAlpha=1}
function fondoMar(t,cam=0,p=1){const co=['#0a1a44','#061130'];[[1500,120,1.1,.25,mz('#1c6f9c',co[0],p)],[1640,95,2.6,.6,mz('#125684',co[1],p)]].forEach(([y,h,s,par,col],j)=>{c.beginPath();c.moveTo(-W,3000);for(let x=-W;x<=2*W;x+=24){const q=x+cam*par;c.lineTo(x,y+h*(.6*Math.sin(q*.0052+s)+.4*Math.abs(Math.sin(q*.013+s*3))))}c.lineTo(2*W,3000);c.closePath();c.fillStyle=col;c.fill();
    for(let i=0;i<9;i++){const x=((az(i,71+j)*1900-cam*par)%1900+1900)%1900-400,q=x+cam*par,y0=y+h*(.6*Math.sin(q*.0052+s)+.4*Math.abs(Math.sin(q*.013+s*3)))+14,n=2+(i%3),cc=['#ff6fb5','#58e0d0','#ffb35c'][(i+j)%3];for(let k=0;k<n;k++){const l=70+80*az(i*3+k,73),dx=(k-(n-1)/2)*26,w=12*osc(t,.25,i*.2+k*.1);c.beginPath();c.moveTo(x+dx,y0);c.quadraticCurveTo(x+dx-6,y0-l*.6,x+dx+w,y0-l);T2(mz('#145a7c','#13224f',p),13);luz(x+dx+w,y0-l,58,`${_hx(cc)}`,.5*p+.1);O(x+dx+w,y0-l,9,9,cc)}}})}
function oscuro(a,x,y,r){c.fillStyle=rad(x,y,r,[[0,'rgba(2,3,12,0)'],[.35,`rgba(2,3,12,${a*.35})`],[1,`rgba(2,3,12,${a})`]]);c.fillRect(-W,-H,W*3,H*3)}
function burb(x,y,t,n=5,s=0,a=1){for(let i=0;i<n;i++){const k=(t*.8+i/n)%1,r=5+9*az(i,s+8);c.globalAlpha=a*(1-k)*.8;c.beginPath();c.arc(x+16*Math.sin(t*4+i*2),y-170*k-10*i,r,0,TAU);T2('#cfefff',3.5)}c.globalAlpha=1}
// ---------- tiempos ----------
const S1=2.9,S2=6.08,S3=8.72,S4=11.22,S5=12.78,S6=15.62,S7=18.42,S8=21.45,S9=23.42,S10=25.4,S11=27.02,S12=28.6,S13=30.0,S14=31.55;
const PX=640,PY=800,SITIO=[-70,236];   // donde se agarra el
// ---------- 1. gancho ----------
function e1(t){const on=lp(.35,1,ss(0,.35,t))*(.94+.06*osc(t,3)),k=sal(li(.05,.92,t)),bite=.92,q=ss(1.2,2.55,t),z=lp(lp(1.22,1.0,sal(li(0,.7,t))),1.55,ss(1.05,2.6,t));CAM(lp(540,585,ss(1.05,2.4,t)),lp(900,1030,ss(1.05,2.4,t)),z,.03*osc(t,.2),()=>{mar(t,1,t*60);const y=PY+16*osc(t,.3);ella(PX,y,1.28,{t,boca:lp(1,.25,ss(.1,.7,t))+.12*osc(t,.5),on,mx:-.6,my:.8,amb:.12});
    const bx=PX-20*1.28,by=y+262*1.28,sc=lp(1.05,.86,q);const X=lp(-260,bx-60*sc,k),Y=lp(by+260,by+33*sc,k);el(X,Y,-.55+.08*osc(t,2.4)*(1-q),sc,{t,al:1-ss(1.5,2.1,t),ojo:1-ss(2.0,2.5,t),col:q,tipo:t<1.9?'amor':'',boca:1,vel:t<bite?4:2.4});
    if(t>bite){corazon(X-60,Y-110-60*li(bite,1.5,t),.42*pop(bite,t,.2)*(1-li(1.4,1.7,t)));chispa(bx-4,by+4,t,bite,1.1,'#ffd0e4')}burb(X-60,Y-30,t,5,2,.9)});
  pastilla('¿SABÍAS QUE…?',290,pop(-.12,t,.35))}
// ---------- 2. bajando a lo mas oscuro ----------
const prof=t=>kf(t,[[S1,0],[3.1,.03,'l'],[4.9,1,'s']]);
function e2(t){const p=prof(t),v=ss(3.0,3.5,t)*(1-ss(4.6,5.1,t)),b=ss(4.7,5.1,t);CAM(540,960,1,0,()=>{mar(t,p,0,{suelo:0});
    // siluetas que quedan arriba al bajar
    for(let i=0;i<8;i++){const d=az(i,33)*1.0,y=960+(d-p)*4200;if(y<-300||y>2200)continue;const x=az(i,34)*1000+40;c.globalAlpha=.75;G(x,y,0,(i%2?1:-1)*(.5+.4*az(i,35)),()=>{const co=mz('#1f8fb8','#16336e',p);for(let q=0;q<5;q++)G((q%3)*92-90,(q%2)*56+(q>2?50:0),0,.5,()=>{F('M-60,0 C-30,-40 40,-36 66,0 C40,36 -30,40 -60,0Z M-50,0 L-96,-32 L-96,32Z',co)})});c.globalAlpha=1}
    if(v>0)for(let i=0;i<26;i++){const x=az(i,41)*1080,y=((az(i,42)*2400-t*2600)%2400+2400)%2400-200;c.globalAlpha=v*.35*az(i,43);T(`M${x},${y} l0,${150+190*az(i,44)}`,'#dffaff',5)}c.globalAlpha=1;
    const y=lp(lp(560,900,ss(S1,3.5,t)),930,b),x=540+36*osc(t,.6)*(1-b*.4),mir=b>0?osc(t,.85):.4;const sg=1;burb(x-40,y-60,t,7,3,.9);el(x,y,lp(1.25,.06,b)+.06*osc(t,1.6),lp(1.9,2.15,b)*sg,{t,mx:lp(.4,mir,b),my:lp(.2,.35*osc(t,.6),b),ab:t>5.3&&t<5.4?.1:1,vel:lp(3.2,1.4,b),boca:-.3,triste:.3*b});
    if(p>.5)oscuro(.75*(p-.5)*2,x,y,980)});
  const n=Math.round(1000*prof(entero(t))/10)*10;numero(n>=1000?'+1000':String(n),'METROS DE PROFUNDIDAD','#8ff0ee',360,pop(3.02,t,.28)*(1-ss(5.75,5.95,t)),1+(n>=1000?.10*Math.exp(-(t-4.9)*7):0))}
// ---------- 3. no hay sol, pero ella brilla ----------
function e3(t){const on=ss(7.55,7.75,t)*(.8+.2*Math.min(1,ss(7.75,8.2,t)))*(t>7.62&&t<7.68?.4:1),r=ss(7.95,8.35,t),z=lp(1,1.06,ss(S2,S3,t));CAM(540,960,z,0,()=>{mar(t,1,40,{med:0});c.fillStyle=`rgba(1,2,9,${lp(.93,.30,on*(.35+.65*r))})`;c.fillRect(-W,-H,W*3,H*3);
    const X=790,Y=690,s=lp(.62,1.08,ss(7.6,8.6,t));if(on>.01){c.save();c.globalAlpha=r;ella(X,Y+30*osc(t,.3),s,{t,boca:lp(0,.9,ss(8.0,8.45,t)),on:r,mx:-.8,my:.7});c.restore();const[lx,ly]=cebo(t);if(r<1){const gx=X+lx*s,gy=Y+30*osc(t,.3)+ly*s;luz(gx,gy,lp(140,620,on),'140,240,255',.9*on);O(gx,gy,20,22,'#e9ffff')}}
    // el: solo se le ven los ojos en la oscuridad
    const ab=t<6.2?0:t>6.62&&t<6.72||t>7.12&&t<7.2?.08:1,ex=lp(230,250,on),ey=1130+10*osc(t,.5),rv=ss(7.65,8.1,t);if(rv<1)ojos(ex+26*1.75,ey-12*1.75,19*1.75,{mx:t<7.6?.9*osc(t,.8):.8,my:t<7.6?.2:-.7,ab,t,lid:'#02030c',lid2:'#02030c',tipo:''});
    if(rv>0){c.save();c.globalAlpha=rv;el(ex,ey,-.18,1.75,{t,mx:.8,my:-.7,tipo:t>8.1?'amor':'',boca:1});c.restore()}});
  if(t<7.5){const q=pop(6.3,t,.25)*(1-ss(7.3,7.45,t));if(q>0)G(540,420,0,q,()=>{O(0,0,104,104,'#26305c');O(0,0,74,74,'#3a4678');for(let i=0;i<8;i++)G(0,0,i*TAU/8,1,()=>T('M0,-122 L0,-150','#26305c',16));T('M-120,120 L120,-120','#ff4d5e',22)})}}
// ---------- 4. sesenta veces mas grande ----------
const LAR=900,MF=LAR/60,X0=100,FY=700;   // 60 machos en fila = el largo de ella
function e4(t){const k=kf(t,[[S3,-.05,'l'],[9.24,0,'l'],[10.12,1,'s'],[S4,1.012,'l']]),z=Math.exp(lp(Math.log(20),0,k)),px=X0+MF*.53,py=1150,cx=px-(lp(560,px,clamp(k))-540)/z,cy=py-(lp(930,1190,clamp(k))-960)/z;mar(t,1,60);CAM(cx,cy,z,0,()=>{
    const s=LAR/905;if(z<12)ella(X0+356*s,FY,s,{t,boca:.35,on:1,mx:-.3,my:.9,amb:.25});
    // regla y fila de machos: 60 seguidos hacen el largo de ella
    const rg=1-ss(3,7,z);if(rg>0){c.save();c.globalAlpha=rg;for(const x of[X0,X0+LAR])T(`M${x},${py-14} L${x},${FY+320}`,'rgba(255,211,79,.45)',3);T(`M${X0},${py+26} L${X0+LAR},${py+26}`,'#ffd34f',4,'butt');for(let i=0;i<=60;i++)T(`M${X0+i*MF},${py+26} l0,${i%10?9:20}`,'#ffd34f',i%10?1.8:3.4,'butt');c.restore()}
    const n=1+Math.floor(59*li(9.7,10.55,t));for(let i=0;i<n;i++)el(X0+MF*(i+.53),py+(i?1.4*Math.sin(t*6+i):0),0,MF/178,{t:t+i*.13,mx:i?.4:kf(t,[[8.9,.4],[9.2,.9]]),my:i?0:-.4,ab:!i&&t>9.05&&t<9.13?.1:1,boca:i?.4:.8})});
  if(z>8){letrero('ÉL',600,620,-.04,pop(8.95,t,.25)*(1-ss(9.36,9.44,t)),0,'#2f62c4')}else{letrero('ELLA',760,330,.05,pop(9.9,t,.25),0,'#c9425e');const q=pop(9.75,t,.3);if(q>0)G(300,330,0,q*(1+.12*Math.exp(-Math.max(0,t-10.55)*8)*(t>10.55?1:0)),()=>{c.font=MON(190,900);c.textAlign='center';c.shadowColor='rgba(4,4,20,.5)';c.shadowBlur=18;c.fillStyle='#ffd34f';c.fillText('×'+(1+Math.floor(59*li(9.7,10.55,entero(t)))),0,64);c.shadowColor='transparent'});
    letrero('ÉL',X0+44,py+116,0,pop(10.05,t,.25),0,'#2f62c4')}}
// ---------- 5. y aun asi, va por ella ----------
function e5(t){const u=t-S4,k=ss(S4,12.0,t),d=ent(li(12.0,S5,t));CAM(540,960,lp(1.0,1.10,ss(S4,S5,t)),.04*osc(t,.4),()=>{mar(t,1,u*420);luz(1010,560,1050,'140,240,255',.55);ella(lp(1090,980,k),640+20*osc(t,.3),1.62,{t,boca:.55+.35*osc(t,.6),on:1,mx:-.7,my:.9,amb:.1});
    for(let i=0;i<16;i++){const x=1200-((az(i,81)*1500+t*1500)%1500),y=900+az(i,82)*620;c.globalAlpha=.30*k*az(i,83);T(`M${x},${y} l${-160-160*az(i,84)},${40}`,'#dffaff',5)}c.globalAlpha=1;
    const x=lp(lp(120,250,k),470,d),y=lp(1200,1130,k)+14*osc(t,1.2);burb(x-90,y-20,t,7,4,.9);el(x,y,-.30,1.55,{t,tipo:t>12.0?'amor':'',mx:.8,my:-.6,triste:t<11.95?.5:0,boca:t<11.95?-.7:1,vel:t<11.95?1.2:4.5,ab:t>11.6&&t<11.7?.1:1})})}
// ---------- 6. la muerde ----------
const TB=13.98;
function e6(t){const k=sal(li(S5,13.8,t)),b=t>=TB,q=t-TB,sac=b?Math.exp(-q*3)*Math.sin(q*34):0,tira=ss(14.5,14.9,t),z=lp(lp(1.0,1.45,ss(13.3,TB,t)),1.12,ss(14.4,15.1,t));const ex=690+30*sac+70*osc(t,.55)*tira,ey=720+30*osc(t,.75,.1)*tira,er=.10*osc(t,.55,.2)*tira;const s=1.45;const bx=ex-20*s,by=ey+262*s;
  CAM(lp(540,600,ss(13.3,TB,t)*(1-tira)),lp(960,1070,ss(13.3,TB,t)*(1-tira)),z,.03*sac,()=>{mar(t,1,t*200*tira+120,{});ella(ex,ey,s,{t,boca:b?.5+.4*Math.exp(-q*3):.15,on:.9,mx:b&&q<.7?-.2:-.5,my:b?1:.2,ab:b&&q<.6?1:.75,amb:.18,rot:er});
    const X=b?bx-67:lp(-120,bx-120,k),Y=b?by+36:lp(1390,by+84,k);burb(X-70,Y-20,t,6,5,.9);el(X,Y,b?-.55+.22*osc(t,1.9)*tira:-.45,1.12,{t,tipo:b&&q<.5?'':(b?'':'amor'),mx:.8,my:-.8,ab:b?(q<.35?.15:.75):1,boca:1,vel:b?5:4});chispa(bx-14,by+4,t,TB,1.4,'#fff3c4');
    if(b){const p=pop(TB,t,.2)*(1-ss(14.75,14.95,t));if(p>0)G(bx-10,by-190,-.10,p,()=>{c.font=MON(112,900);c.textAlign='center';c.lineJoin='round';c.lineWidth=24;c.strokeStyle='#17122b';c.strokeText('¡ÑAM!',0,38);c.fillStyle='#ffd34f';c.fillText('¡ÑAM!',0,38)})}});
  // candado: ya no la suelta
  const p=pop(14.72,t,.28);if(p>0)G(800,1225,.10*Math.exp(-Math.max(0,t-15.08)*8)*Math.sin((t-15.08)*50)*(t>15.08?1:0),p*1.05,()=>{const ab=1-ss(14.98,15.08,t);G(0,-34-26*ab,0,1,()=>T('M-46,30 L-46,-26 C-46,-88 46,-88 46,-26 L46,'+(ab>.3?-14:30),'#d7dcf0',24,'butt'));RR(-82,-22,164,132,26,'#ffc93c');RR(-82,-22,164,44,[26,26,0,0],'rgba(255,255,255,.28)');corazon(0,46,.62)})}
// ---------- 7. la piel y la sangre se unen ----------
function e7(t){const m=ss(15.85,17.1,t),bl=ss(17.2,18.0,t),lat=Math.pow(Math.max(0,Math.sin((t-17.2)*TAU*1.5)),3)*bl,z=lp(1.04,1.16,ss(S6,S7,t));CAM(540,930,z*(1+.012*lat),0,()=>{c.fillStyle='#071537';c.fillRect(-W,-H,W*3,H*3);mar(t,1,300,{suelo:0});
    const A='#58a6ff',B2='#b0467e',bor=x=>560+36*Math.sin(x*.006+1)+16*Math.sin(x*.017);
    // la piel de ella ocupa el lado derecho
    const lado=(d,col)=>{c.beginPath();c.moveTo(1500,-300);for(let y=-300;y<=2300;y+=20)c.lineTo(bor(y)+d,y);c.lineTo(1500,2300);c.closePath();c.fillStyle=col;c.fill()};
    // el cuerpo de el, enorme, pegado por la boca
    const cara=()=>{O(120,900,540,420,A);c.save();c.beginPath();c.ellipse(120,900,540,420,0,0,TAU);c.clip();O(150,1230,560,240,'rgba(255,255,255,.20)');O(60,590,380,100,'rgba(255,255,255,.16)');c.restore()};cara();
    lado(0,grad(520,0,1200,0,[[0,'#d0639a'],[.4,'#8f3a7a'],[1,'#4a1c56']]));for(let i=0;i<16;i++){const x=720+az(i,91)*420,y=az(i,92)*1900,r=18+44*az(i,93);O(x,y,r,r*.8,i%3?'rgba(70,20,80,.45)':'rgba(255,170,210,.22)')}
    // la union: dedos de piel que se mezclan
    c.save();c.beginPath();c.ellipse(120,900,540,420,0,0,TAU);c.rect(-300,-300,0,0);c.clip();c.globalAlpha=m;c.fillStyle=grad(200,0,700,0,[[0,'rgba(176,70,126,0)'],[.55,'rgba(176,70,126,.75)'],[1,'#c4588f']]);c.fillRect(-300,300,1400,1300);c.restore();
    for(let i=0;i<9;i++){const y=590+i*78,x=bor(y),l=m*(60+130*az(i,95)*Math.sin(Math.PI*(i+.7)/9.4));O(x-l*.42,y,l*.75+34,40+6*Math.sin(t*3+i),mz('#c4588f','#d0639a',az(i,96)))}
    // sangre
    for(let i=0;i<5;i++){const y=700+i*105,k=clamp(bl*1.5-i*.1);if(k<=0)continue;const f=(x)=>y+34*Math.sin(x*.012+i*1.9)+ (x<560?(560-x)*(.10*(i-2)):(x-560)*.07*(i-2)),x1=1120,x2=lp(1120,90+60*Math.abs(i-2),k);for(const[w,co]of[[26+7*lat,'#8d1230'],[15+5*lat,'#ff3b55']]){c.beginPath();for(let x=x1;x>=x2;x-=14)c.lineTo(x,f(x));T2(co,w)}for(let j=0;j<6;j++){const h=(t*.62+j/6)%1,x=lp(x1,x2,h);corazon(x,f(x),.17)}}
    // ojo de el
    ojos(150,760,78,{mx:.8,my:-.1,ab:lp(1,.62,m),t,lid:mz(A,B2,m*.4),lid2:mz(A,B2,m*.4),triste:.3*m})});
  // dos corazones que laten como uno
  const k=ss(17.4,18.0,t),p=pop(17.24,t,.25);if(p>0)for(const g of[-1,1])corazon(540+g*lp(150,0,k),350,1.25*p*(1+.16*(k<1?Math.pow(Math.max(0,Math.sin((t-17.2)*TAU*1.5+(g>0?1.6*(1-k):0))),3):lat)),{a:g>0||k<1?1:0});
  else pastilla('UNA SOLA PIEL',330,pop(15.95,t,.25)*(1-ss(17.08,17.2,t)),'#b0467e')}
// ---------- 8. pierde las aletas, pierde los ojos ----------
function tacha(txt,y,k,x){if(k<=0)return;c.save();c.font=MON(58,900);const w=c.measureText(txt).width;c.translate(540,y);c.scale(k,k);RR(-w/2-50,-56,w+100,112,56,'#0a0e24');c.fillStyle='#fff';c.textAlign='center';c.fillText(txt,0,21);if(x>0)T(`M${-w/2-26},8 L${lp(-w/2-26,w/2+26,x)},${lp(8,-6,x)}`,'#ff4d5e',14);c.restore()}
function e8(t){const f=ss(19.35,19.75,t),o=ss(20.55,20.95,t),col=lp(.35,.9,ss(S7,S8,t)),z=lp(1.9,2.15,ss(S7,S8,t));const s=1.45,ex=690,ey=720+10*osc(t,.3),bx=ex-20*s,by=ey+262*s;CAM(bx-40,by-10,z,0,()=>{mar(t,1,500);ella(ex,ey,s,{t,boca:.2,on:.7,amb:.24});const X=bx-67,Y=by+36;el(X,Y,-.52,1.12,{t,al:1-f,ojo:1-o,ab:kf(t,[[20.1,.8],[20.5,.25]]),col,mx:.3,my:.4,triste:.8,boca:-.8,vel:lp(2,.5,ss(18.5,19.4,t))});
    // las aletas que se caen
    if(t>19.38)for(let i=0;i<4;i++){const q=t-19.38-i*.09;if(q<0)continue;const x=X+[-70,-10,-44,6][i]-q*[40,16,58,-10][i]+16*Math.sin(q*3+i),y=Y+[30,-46,20,40][i]+q*q*46+q*34;G(x,y,q*[1.2,-1.4,.9,-1][i],[1,.8,.7,.6][i]*1.1,()=>{F('M8,-14 C-22,-46 -62,-50 -74,-36 C-58,-12 -58,12 -74,38 C-62,50 -22,44 8,14Z',mz('#2f62c4','#6b7390',ss(0,1.4,q)));for(let j=-1;j<2;j++)T(`M-4,${j*5} L-60,${j*25}`,'rgba(220,235,255,.5)',4)},{a:1-ss(1.1,1.8,q)})}});
  tacha('ALETAS',330,pop(19.3,t,.22)*(1-ss(20.0,20.1,t)),ss(19.5,19.75,t));tacha('OJOS',330,pop(20.2,t,.22)*(1-ss(21.3,21.42,t)),ss(20.6,20.85,t))}
// ---------- 9. casi no queda nada ----------
function e9(t){const s=1.45,g=ss(22.3,23.2,t),z=lp(2.0,.92,ss(S8,22.6,t)),ex=690+10*osc(t,.3),ey=720+16*osc(t,.3,.2),bx=ex-20*s,by=ey+262*s;CAM(lp(bx-40,600,ss(S8,22.6,t)),lp(by-10,920,ss(S8,22.6,t)),z,0,()=>{mar(t,1,560+(t-S8)*40);ella(ex,ey,s,{t,boca:.25,on:.85,amb:.2,mx:-.6,my:-.2});
    G(bx-lp(50,14,g),by+lp(28,12,g),-.5,1,()=>{O(0,0,lp(74,34,g),lp(48,28,g),'#a04076');O(-8,-12,lp(40,16,g),lp(14,7,g),'rgba(255,190,220,.35)');if(g<1)T('M8,-10 q12,8 24,0','rgba(70,20,70,.8)',5)});
    // lo que era: su contorno se borra
    const a=1-ss(22.5,23.25,t);if(a>0){c.save();c.globalAlpha=a*.95;c.setLineDash([16,13]);c.lineDashOffset=-t*30;G(bx-67,by+36,-.52,1.12,()=>{c.beginPath();c.ellipse(0,0,78,50,0,0,TAU);T2('#9fd0ff',6);T('M-68,-14 C-108,-62 -150,-66 -160,-50 C-142,-16 -142,16 -160,52 C-148,66 -104,58 -68,14 M-44,-42 C-36,-80 14,-98 34,-78 L36,-48','#9fd0ff',6);c.beginPath();c.arc(26,-12,18,0,TAU);T2('#9fd0ff',5);c.beginPath();c.arc(55,-10,18,0,TAU);T2('#9fd0ff',5)});c.restore();for(let i=0;i<14;i++){const q=clamp((t-22.4-az(i,3)*.5)/.8);if(q>0)O(bx-70+(az(i,4)-.5)*240-40*q,by+44+(az(i,5)-.5)*150-150*q,5*(1-q),5*(1-q),'#9fd0ff')}}});
  const p=pop(21.9,t,.25)*(1-ss(23.25,23.4,t));if(p>0)G(540,330,0,p,()=>{RR(-300,-40,600,80,40,'#0a0e24');const v=lp(.9,.03,ss(22.0,23.1,t));RR(-284,-24,Math.max(48,568*v),48,24,mz('#ff4d5e','#58a6ff',v));c.font=MON(40,900);c.fillStyle='#fff';c.textAlign='center';c.fillText('ÉL  '+Math.round(100*lp(.9,.03,ss(22.0,23.1,entero(t))))+'%',0,15)})}
// ---------- 10. solo queda lo que a ella le sirve ----------
function e10(t){CAM(540,960,lp(1.04,1.0,ss(S9,S10,t)),0,()=>{mar(t,1,640);ella(700,980,1.75,{t,boca:.35,on:.8,amb:.1,mx:-.5,my:-.3});c.fillStyle='rgba(4,4,22,.45)';c.fillRect(-W,-H,W*3,H*3)});
  const p=pop(23.46,t,.3);G(540,770,-.02,p,()=>{c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=40;RR(-400,-430,800,900,46,'#fffaf0');c.shadowColor='transparent';RR(-400,-430,800,150,[46,46,0,0],'#2f62c4');c.font=MON(58,900);c.fillStyle='#fff';c.textAlign='center';c.fillText('LO QUE QUEDA DE ÉL',0,-332);
    [['SUS ALETAS',23.62,0],['SUS OJOS',23.80,0],['SU PROPIA VIDA',23.98,0],['LO QUE A ELLA LE SIRVE',24.36,1]].forEach(([s,a,ok],i)=>{const k=pop(a,t,.22),y=-196+i*166;if(k<=0)return;if(ok)RR(-370,y-70,740,140,30,'#ffe3ec','#c9425e',6*(.7+.3*osc(t,1.6)));c.save();c.globalAlpha=Math.min(1,k);c.font=MON(ok?42:50,900);c.textAlign='left';c.fillStyle=ok?'#c9425e':'#8a86a0';c.fillText(s,-236,y+(ok?15:18));if(!ok)T(`M-240,${y+2} L${lp(-240,-240+c.measureText(s).width+8,ss(a+.06,a+.24,t))},${y+2}`,'#d8324a',8);c.restore();ficha(-304,y,ok,k,46)})})}
// ---------- 11. igual que tu, con ella ----------
function granElla(x,y,s,t,o={}){const{on=1,p={},cx=-330}=o;const lx=cx+16*osc(t,.34),ly=-560+16*osc(t,.27,.2);G(x,y,0,s,()=>{T(`M-30,-505 C-60,-690 -250,-720 ${lx},${ly-50}`,'#3a1d33',15);T(`M-30,-505 C-60,-690 -250,-720 ${lx},${ly-50}`,'#a8467e',6);chibi(0,0,1,{ella:1,mx:-.5,my:.15,boca:.4,cejas:.15,resp:osc(t,.3),...p});luz(lx,ly,430*on+60,'255,120,170',.8*on);luz(lx,ly,170,'255,240,250',.5*on);corazon(lx,ly+4,.95,{gris:1-on})})}
function agarrado(x,y,s,t,{q=0,dir=1,cara={}}={}){const R=mz('#3f78c4','#c9425e',q);chibi(x,y,s,{ro:R,ro2:mz('#2d5c9f','#a42f4b',q),anda:.5,paso:t*4,manoD:[128,-250],manoI:[116,-206],tipo:'amor',boca:1,dir,...cara})}
function e11(t){const k=ss(S10,26.2,t);CAM(lp(480,540,k),lp(1000,960,k),lp(1.18,1.0,k),0,()=>{mar(t,1,t*60,{rosa:1});granElla(660,1700+10*osc(t,.3),2.15,t,{cx:-232,p:{ab:t>26.3&&t<26.4?.1:1,manoD:[104,-128]}});agarrado(372,1352+14*osc(t,.9),.62,t,{});burb(330,1000,t,5,6,.7)})}
// ---------- 12. dejaste a tus amigos ----------
function e12(t){const k=ss(S11,28.4,t),g=ss(27.5,28.35,t);CAM(lp(500,640,k),960,lp(1.02,1.08,k),0,()=>{mar(t,1,300+k*260,{rosa:.8,med:0});c.fillStyle=grad(0,1300,0,1950,[[0,'#3d2568'],[1,'#1a0f38']]);loma2(1300);
    [[60,'#2fa36b','#7a4a2b',.92],[232,'#e09a2c','#2b1b2c',1.0],[404,'#7a5ad0','#4b2e22',.9]].forEach(([x,ro,pe,s],i)=>{c.save();c.globalAlpha=lp(1,.22,g);chibi(x-40-60*g,1322+i*8,s*1.05,{ro:mz(ro,'#6b6a80',g),ro2:mz(ro,'#4a4960',g),mx:.7,my:.05,boca:lp(1,-.8,g),cejas:lp(-.2,.8,g),manoD:[118,-300-26*osc(t,1.6,i*.3)*(1-g)-40*(1-g)],resp:osc(t,.4,i*.2)});c.restore()});
    c.save();c.globalAlpha=1-g*.8;G(120+8*g,1420,t*.4,.9,()=>{O(0,0,52,52,'#fff');for(let i=0;i<5;i++)G(0,0,i*TAU/5,1,()=>O(0,-38,13,11,'#17122b'));O(0,0,15,15,'#17122b')});c.restore();
    const dx=k*230;granElla(910+dx,1500,1.5,t,{on:.85,p:{anda:1,paso:t*7,dir:1,mx:.6}});chibi(700+dx,1420,.98,{ro:mz('#3f78c4','#c9425e',.2),anda:1,paso:t*7,mx:t<27.95?-.8:.8,my:0,boca:t<27.95?-.6:.5,cejas:.5,manoD:[128,-196],manoI:[-104,-130]})});
  tacha('AMIGOS',330,pop(27.6,t,.22),ss(27.95,28.2,t))}
// ---------- 13. dejaste tus sueños ----------
const SUE=[[205,340,1.1,()=>{G(0,0,.6,1.0,()=>{RR(-9,-96,18,92,6,'#6b3a1f');RR(-14,-116,28,28,7,'#3a1d12');F('M-34,6 C-40,-24 40,-24 34,6 C30,20 34,26 46,44 C58,84 -58,84 -46,44 C-34,26 -30,20 -34,6Z','#e08a35');O(0,34,14,14,'#5a2c12');T('M0,-90 L0,60','#fff3dc',3)})},29.12],[545,300,1.1,()=>{G(0,0,-.3,1.0,()=>{F('M-78,-8 C-40,-30 50,-28 78,0 C50,18 -40,16 -78,-8Z','#f4f6ff');F('M-10,2 L-44,56 L-20,56 L30,6Z M-8,-14 L-34,-54 L-14,-54 L26,-14Z','#9fb8ea');F('M-70,-10 L-88,-46 L-68,-46 L-48,-14Z','#d8324a');for(let i=0;i<4;i++)O(-24+i*20,-6,5,5,'#2f62c4')})},29.38],[880,390,1.1,()=>{F('M-86,-18 L0,-54 L86,-18 L0,18Z','#26305c');F('M-46,0 L-46,38 C-20,58 20,58 46,38 L46,0 L0,20Z','#3a4678');T('M74,-14 L74,40','#ffd34f',7);O(74,46,10,12,'#ffd34f')},29.62]];
function e13(t){CAM(540,960,lp(1.0,1.07,ss(S12,S13,t)),0,()=>{mar(t,1,700,{rosa:.8,med:0});
    SUE.forEach(([x,y,s,f,e],i)=>{const X=x+12*osc(t,.3,i*.3),Y=y+16*osc(t,.25,i*.4)-18*(t-S12),k=clamp((t-e)/.22);if(k>=1)return;G(X,Y,0,s*(1+.18*sal(k)),()=>{if(k<=0)f();else{c.save();c.globalAlpha=1-k;f();c.restore()}c.beginPath();c.arc(0,0,122,0,TAU);c.fillStyle=`rgba(150,215,255,${.18*(1-k)})`;c.fill();T2(`rgba(225,245,255,${.85*(1-k)})`,5);G(-58,-66,-.8,1,()=>O(0,0,30,12,`rgba(255,255,255,${.75*(1-k)})`))});if(k>0)for(let j=0;j<12;j++){const a=j/12*TAU,r=(130+90*k)*s;O(X+Math.cos(a)*r,Y+Math.sin(a)*r,9*(1-k),9*(1-k),'#dff6ff')}});
    c.fillStyle=grad(0,1300,0,1950,[[0,'#3d2568'],[1,'#1a0f38']]);loma2(1330);granElla(740,1600,1.62,t,{on:.95,p:{mx:-.4}});agarrado(500,1420,.92,t,{q:.45,cara:{tipo:t<29.95?'amor':'',anda:0,paso:0,manoD:[122,-230],manoI:[110,-190]}})});
}
// ---------- 14. dejaste de ser tu ----------
function e14(t){const q=ss(30.3,31.2,t),n=ss(30.45,31.15,t),R=mz('#3f78c4','#c9425e',q),R2=mz('#2d5c9f','#a42f4b',q),z=lp(1.0,1.14,ss(S13,S14,t));CAM(540,900,z,0,()=>{mar(t,1,800,{rosa:1,med:0});luz(860,520,900,'255,120,170',.5);const o={ro:R,ro2:R2,resp:osc(t,.3),my:.1};busto(540,900,2.0,{...o,mx:.2*osc(t,.4),boca:-.9,cejas:1,ab:lp(1,.55,q)});c.save();c.globalAlpha=n;busto(540,900,2.0,{...o,tipo:'nada'});c.restore();
    // su cara se va en pedacitos hacia la luz de ella
    for(let i=0;i<54;i++){const a=30.4+az(i,12)*.8,k=clamp((t-a)/.75);if(k<=0||k>=1)continue;const x0=540+(az(i,13)-.5)*250,y0=850+(az(i,14)-.3)*280,x=lp(x0,1010,k*k),y=lp(y0,430,k*k)-70*Math.sin(k*3);G(x,y,k*5+i,1,()=>RR(-11,-11,22,22,5,['#58a6ff','#efb48c','#2b1b2c','#9fd0ff'][i%4]),{a:1-k*.7})}
    corazon(1010,430,1.0*(1+.08*osc(t,1.5)));luz(1010,430,260,'255,200,225',.6)});
  tacha('TÚ',300,pop(30.55,t,.22),ss(30.85,31.08,t))}
// ---------- 15. y a eso le llamaste amor ----------
const luzF=t=>t<32.75?1:t<32.80?.3:t<32.90?1:t<32.95?.2:t<33.12?.95:t<33.17?.25:.9;
const CZ=t=>[690+2*(-260+16*osc(t,.34)),1690+8*osc(t,.3)+2*(-556+16*osc(t,.27,.2))];
function e15(t){const on=luzF(t),k=Math.pow(ss(S14,33.1,t),2),z=lp(1.0,1.18,k),[lx,ly]=CZ(t);CAM(lp(540,370,k),lp(960,980,k),z,0,()=>{mar(t,1,900+(t-S14)*60,{rosa:1});granElla(690,1690+8*osc(t,.3),2.0,t,{on,cx:-260,p:{mx:-.2,my:.2,ab:t>32.3&&t<32.4?.1:1,manoD:[104,-128]}});
    // de el solo queda un bultito del color de ella, con un corazon
    oscuro(.30+.45*(1-on),lx,ly,1500);G(690-86*2,1690-196*2,-.2,1.15+.06*Math.pow(Math.max(0,osc(t,1.2)),3),()=>{O(0,0,64,50,'#8f2440');O(4,-2,54,42,'#c9425e');T('M-26,-6 q10,8 20,0 M4,-6 q10,8 20,0','#7a1f38',5);T('M-10,14 q8,7 16,0','#7a1f38',4);F('M-44,-30 C-40,-62 20,-66 40,-40 C20,-44 -14,-46 -44,-30Z','#2b1b2c');corazon(58,-52,.30+.05*osc(t,1.2))})})}
function negro(t){c.fillStyle='#000';c.fillRect(0,0,W,H);const k=1-li(CORTE,CORTE+.18,t);if(k>0){const[a,b]=CZ(CORTE),x=540+(a-370)*1.18,y=960+(b-980)*1.18;luz(x,y,260*k,'255,120,170',.5*k);corazon(x,y,2.2*k,{gris:1-k})}}
const ESC=[[0,S1,e1],[S1,S2,e2],[S2,S3,e3],[S3,S4,e4],[S4,S5,e5],[S5,S6,e6],[S6,S7,e7],[S7,S8,e8],[S8,S9,e9],[S9,S10,e10],[S10,S11,e11],[S11,S12,e12],[S12,S13,e13],[S13,S14,e14],[S14,CORTE,e15]];
const RAP=[[0,.95],[3.2,4.8],[9.3,10.05],[12,14.6],[21.45,22.4]];
const BARR=[[S4,1],[S5,1],[S11,1],[S12,1]];
