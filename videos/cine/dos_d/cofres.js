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
function mensajes(t,d){const k=t/d;CAM={x:lp(505,575,ss(0,1,k)),y:lp(980,950,k),z:lp(.98,1.05,k),r:lp(-.012,.010,k)};const M=[[.1,285,690,'buenos días','255,190,200'],[1.35,835,730,'','150,220,255'],[2.6,560,470,'te extraño…','255,170,180']];
 capa(.15,0,()=>{LL(0,0,0,H,[[0,'#1a1238'],[.5,'#3a1f52'],[1,'#160c28']]);for(const [t0,x,y,,co] of M){const u=ss(t0,t0+.5,t);luz(x,y,700,co,.30*u)}});
 capa(.4,7,()=>{for(let i=0;i<16;i++)cofre((i%4)*330+30+(i%8>3?160:0),420+Math.floor(i/4)*250,.7,0,{col:'#3c2a5c',col2:'#261a40',sinSombra:1})});
 capa(.85,0,()=>{LL(0,1200,0,H,[[0,'#3a2456'],[1,'#120a22']],-600,1290,2400,1000);R(-600,1284,2400,10,0,'#8a62a8')});
 capa(1,0,()=>{const cs=[[185,1330],[895,1330],[540,1300]];M.forEach(([t0,x,y,tx,co],i)=>{const a=ss(t0,t0+.35,t),[cx,cy]=cs[i];cofre(cx,cy,i==2?.95:1.12,a,{brillo:co});if(a>0){const u=ss(t0+.1,t0+.7,t),yy=lp(cy-150,y,u)+10*osc(t,.35,i);c.save();c.globalAlpha*=u;if(tx)globo(x,yy,lp(.4,1.12,u),tx);else G(x,yy,.05,lp(.4,1,u),()=>{R(-128,-150,256,290,14,'#fff8ee');c.save();c.beginPath();c.rect(-108,-130,216,206);c.clip();LL(0,-130,0,80,[[0,'#ff9a7a'],[1,'#ffd9a0']],-108,-130,216,210);O(30,-30,36,36,'#fff3c8');F('M-108,40 C-50,0 10,50 108,20 L108,80 L-108,80Z','#7a4a8a');F('M-54,80 C-54,24 -42,6 -28,6 C-14,6 -2,24 -2,80Z','#3a2350');O(-28,-14,21,23,'#3a2350');c.restore();R(-60,96,120,12,6,'#d8c4b0')});c.restore()}});
  const m=t<1.35?[-.7,.1]:t<2.6?[.75,-.05]:[.05,-.8];O(540,1672,250,28,'rgba(6,2,18,.5)');
  conLuz(()=>G(540,1520,0,1.16,()=>persona('nilo',{t,mira:m,cara:m[0]*.7,boca:t>2.6?'oh':'sonrie',alza:.9,cejas:-.2,rubor:.6,ab:1.08,cab:m[0]*.05,piernas:PN,brazos:[[[-66,-168],[-116,-90],[-60,-70]],[[66,-168],[116,-90],[60,-70]]],encima:[0,1]})),{amb:'#c8b0e0',luces:[[540,1100,700,t<1.35?'255,190,200':t<2.6?'150,220,255':'255,170,180',.36]],bordes:[[0,10,'#ffe0d0',.9,4],[m[0]*9||6,3,'#ffb8c8',.7,4]]})});
 capa(1.3,1,()=>polvo(t,24,'255,200,210',400,1700));return{brillo:.65,vin:.65,tono:['#c86a9a','#4a2a6a']}}
// 11. adentro nunca hubo nada
function adentro(t,d){const k=t/d,e=ss(0,.95,k);CAM={x:540,y:960,z:1,r:.05*osc(t,.12)};
 capa(0,0,()=>{c.fillStyle='#07040f';c.fillRect(-900,-900,3000,4000)});
 capa(0,0,()=>{for(let i=11;i>=0;i--){const q=(i-e*1.6+.2),s=1/Math.max(.12,q*.42+.22),w=470*s,h=640*s,a=cl(1-q/11,0,1);if(q<-.35)continue;c.save();c.translate(540+30*Math.sin(i*.7+t*.3)*q*.3,900);c.strokeStyle=mz('#0d0820',i%2?'#7a4a8e':'#5a3872',a);c.lineWidth=64*s*.42;c.beginPath();c.roundRect(-w,-h,w*2,h*2,60*s);c.stroke();c.strokeStyle=`rgba(243,223,184,${.75*a*a})`;c.lineWidth=7*s*.5;c.beginPath();c.roundRect(-w*.93,-h*.93,w*1.86,h*1.86,54*s);c.stroke();c.restore()}luz(540,900,420,'150,120,220',.22)});
 capa(.2,0,()=>{const s=lp(.62,.78,e);O(540,1010+212*s,150*s,16*s,'rgba(0,0,0,.6)');conLuz(()=>G(540,1010+80*s,0,s,()=>persona('nilo',{t,mira:[.1*osc(t,.3),.35],baja:.4,boca:'triste',cejas:-.6,alza:.4,ab:.9,cab:.05,piernas:PN,brazos:[[[-66,-168],[-108,-90],[-92,-4]],[[66,-168],[108,-90],[92,-4]]]})),{amb:'#b0a0dc',luces:[[540,700,500,'243,223,184',.35]],bordes:[[0,8,'#f3dfb8',1,3]]})});
 capa(.6,1,()=>{for(let i=0;i<5;i++){const u=(t*.12+rn(i))%1;G(260+rn(i*3)*560,lp(300,1500,u),t*.8+i*2,.7+.5*rn(i),()=>{c.globalAlpha*=.7*Math.sin(u*Math.PI);R(-34,-22,68,44,12,'#fff8ee');T('M-18,-4 L18,-4 M-18,9 L6,9','#c9b0b8',5)})}});
 return{brillo:.5,vin:.9,tono:['#6a5ac8','#3a2a5a']}}
MUESTRA.push([muro,4.9,'Uno en *137,500.*'],[mensajes,4.2,'Un «te *extraño»…*'],[adentro,3.4,'nunca hubo nada *para ti.*']);
