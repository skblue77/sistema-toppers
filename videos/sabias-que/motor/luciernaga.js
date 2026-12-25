// LA LUCIERNAGA. SUB y FR (tiempos de la voz) vienen de voz_luciernaga.js
const S1=4.85,S2=8.24,S3=11.62,S4=14.45,S5=19.2,S6=20.7,S7=23.02,S8=28.42,S9=30.25;
const VE='214,255,110';
// parpadeo: lista de encendidos [inicio,duracion]
const luzde=(t,P)=>{let m=0;for(const[a,d]of P){if(t>a-.05&&t<a+d+.35)m=Math.max(m,t<a?ss(a-.05,a,t):t<a+d?1:Math.exp(-(t-a-d)*11))}return m};
const repite=(t,per,P)=>luzde(((t%per)+per)%per,P);
// luciernaga de frente: la cola es el foco. l = que tan prendida esta (0..1)
function bicho(x,y,s,rot,t,{l=0,ella=0,mx=0,my=0,boca=.6,ab=1,cejas=0,vuela=0,lazo=0,babero=0,cub=0,flores=0,manoI,manoD,sorp=0,mala=0}={}){G(x,y,rot,s,()=>{const cu=ella?'#7a3b2a':'#5a3a24',cu2=ella?'#8f4a34':'#70492e';
  if(l>0)luz(0,150,520,VE,.62*l);
  for(const i of[-1,1]){const a=vuela?.5+.35*osc(t,17,i*.1):.05;G(i*44,20,i*(-.5-a*.8),1,()=>F(`M0,0 C${i*30},-30 ${i*150},-40 ${i*176},30 C${i*150},90 ${i*40},70 0,30Z`,'rgba(214,232,255,.42)'))}
  // cuerpo y foco
  F('M-52,30 C-66,110 -50,160 -44,176 L44,176 C50,160 66,110 52,30Z',cu);for(const q of[74,112,148])T(`M-52,${q} Q0,${q+16} 52,${q}`,'rgba(0,0,0,.22)',6);
  F('M-46,150 C-62,214 -40,262 0,266 C40,262 62,214 46,150 Q0,172 -46,150Z',mz('#5d6b2a','#eaff7a',l));if(l>.05)c.save(),c.globalAlpha*=l,O(0,212,30,34,'#fbffd8'),c.restore();T('M-48,196 Q0,216 48,196 M-42,232 Q0,250 42,232','rgba(60,80,10,.25)',5);
  for(const i of[-1,1])G(i*30,26,i*.10,1,()=>F(`M${-i*26},-6 C${i*34},-16 ${i*44},60 ${i*22},132 C${-i*10},120 ${-i*28},60 ${-i*26},-6Z`,cu2));
  // brazos
  const bz=(i,p)=>{const[a,b]=p||[i*96,96];T(`M${i*44},62 Q${(i*44+a)/2+i*22},${(62+b)/2+14} ${a},${b}`,'#2c1c14',11);O(a,b,11,11,'#2c1c14')};
  if(babero){F('M-56,8 C-60,80 -36,118 0,122 C36,118 60,80 56,8Z','#fffaf0');corazon(0,62,.34);T('M-56,8 Q0,34 56,8','#e8263e',7)}
  bz(-1,manoI);bz(1,manoD);
  if(cub){const p=manoI||[-96,96],q=manoD||[96,96];G(p[0],p[1],-.12,1,()=>{T('M0,30 L0,-70','#e6ebf5',9);T('M-16,-70 L-16,-112 M0,-70 L0,-112 M16,-70 L16,-112 M-16,-70 L16,-70','#e6ebf5',7)});G(q[0],q[1],.12,1,()=>{T('M0,34 L0,-30','#7a4a2a',12);F('M-9,-28 L12,-28 C20,-70 14,-110 -2,-124Z','#eef3fb')})}
  if(flores){const p=manoD||[96,96];G(p[0],p[1],.15,1,()=>{T('M0,30 L0,-40 M0,20 L-26,-40 M0,20 L26,-40','#3f9f5a',7);for(const[a,b,co]of[[-30,-56,'#ff6b8b'],[0,-74,'#ffd34f'],[30,-56,'#ff9ab0']]){for(let i=0;i<5;i++)O(a+13*Math.cos(i*TAU/5),b+13*Math.sin(i*TAU/5),11,11,co);O(a,b,8,8,'#fffaf0')}F('M-20,-6 L20,-6 L10,34 L-10,34Z','#fffaf0')})}
  // cabeza
  F('M-70,10 C-84,-20 -60,-40 0,-40 C60,-40 84,-20 70,10 C50,34 -50,34 -70,10Z',ella?'#e0503a':'#e88a2f');
  for(const i of[-1,1]){T(`M${i*26},-126 Q${i*44},-176 ${i*76},${-184+6*osc(t,.8,i*.2)}`,'#2c1c14',8);O(i*76,-184+6*osc(t,.8,i*.2),9,9,'#2c1c14')}
  O(0,-66,82,74,'#4a2f22');O(0,-60,74,64,ella?'#f3c79a':'#f0be8c');
  if(cejas)T(`M-58,${-108+cejas*14} L-20,${-104-cejas*8} M58,${-108+cejas*14} L20,${-104-cejas*8}`,'#2c1c14',8);
  if(mala)T('M-60,-112 L-18,-96 M60,-112 L18,-96','#2c1c14',9);
  ojos(-30,-66,24*(1+.18*sorp),{mx,my,ab:mala?ab*.82:ab,t,lid:ella?'#d58f9f':'#d9a06c',lid2:ella?'#e8a8b6':'#e8b684'});
  if(ella)for(const i of[-1,1])for(let j=0;j<3;j++)T(`M${i*(34+j*10)+ (i<0?-4:8)},${-84+j*4} l${i*(8+j*3)},${-14+j*3}`,'#2c1c14',5);
  for(const i of[-1,1])O(i*56,-34,13,8,'rgba(255,96,110,.5)');
  if(sorp>.5)O(0,-22,9,12,'#7a2f2a');else if(mala){T('M-24,-26 Q4,-4 30,-32','#a02438',8);F('M8,-20 l7,12 l6,-15Z','#fff')}else T(`M-20,${-20-boca*6} Q0,${-20+boca*20} 20,${-20-boca*6}`,ella?'#c9263f':'#7a4a34',ella?9:7);
  if(lazo)G(0,18,0,1,()=>{F('M0,0 L-34,-18 L-34,18Z','#d8324a');F('M0,0 L34,-18 L34,18Z','#d8324a');RR(-9,-9,18,18,5,'#a51f33')});
  })}
function noche(t,{suelo=1390,ya=0}={}){fondo([[0,'#081634'],[.5,'#12355a'],[.8,'#1f5a5e'],[1,'#2a6a4e']],1600);O(850,300,92,92,'#fdf3cf');O(886,282,80,80,'#0c1f42');luz(850,300,420,'255,240,190',.3);estrellas(90,41,t,900,1);
  c.fillStyle='#0f2f45';c.beginPath();c.moveTo(-W,1300);for(let x=-W;x<=2*W;x+=30)c.lineTo(x,1080+60*Math.sin(x*.004+1)-40*Math.abs(Math.sin(x*.021)));c.lineTo(2*W,2400);c.lineTo(-W,2400);c.fill();
  loma(suelo-90,24,1.1,'#164a3e');for(let i=0;i<16;i++){const x=az(i,301)*1500-200,y=700+az(i,302)*560;const l=repite(t+az(i,303)*4,2.2+az(i,304),[[0,.12],[.4,.12]]);if(l>.02){luz(x,y,60,VE,.5*l);O(x,y,5,5,`rgba(234,255,122,${l})`)}}loma(suelo,16,2.6,'#0f3a2c')}
function pastos(t,y=1500,col=['#1f7350','#185a40']){for(let i=0;i<8;i++)mata(-40+i*165,y+20*(i%2),1.1+.3*az(i,311),t,col,i*.13)}
const hoja=(x,y,rot,s,col='#2b9464')=>G(x,y,rot,s,()=>{F('M0,0 C120,-120 330,-130 430,-20 C320,70 120,80 0,0Z',col);T('M10,-2 Q210,-50 400,-22 M110,-20 L150,-70 M190,-34 L240,-90 M150,-28 L200,26 M240,-38 L300,16','rgba(8,50,34,.35)',7)});
// ---------- 1. una luz coqueta... con cuchillo y tenedor ----------
const P1=[[.35,.16],[.95,.16],[1.25,.34],[1.95,.16],[2.5,.16],[2.8,.4]];
function e1(t){const k=ss(1.25,3.0,t),z=lp(1.0,2.0,k),rv=ss(4.0,4.22,t),l=Math.max(luzde(t,P1),rv,t>3.35?.9:0),cx=lp(540,620,k),cy=lp(960,860,k),q=sacude(t,4.05,12,7);CAM(lp(cx,600,rv)+q[0],lp(cy,870,rv)+q[1],lp(z,1.65,rv),0,()=>{noche(t);if(k<.75)pastos(t,1520);
    luz(610,900,lp(300,560,k),VE,.75*l);
    if(rv<1){const a=1-rv;c.save();c.globalAlpha=a;O(610,900,lp(13,30,k),lp(13,34,k),mz('#6b7a30','#eaff7a',l));O(610,900,lp(6,16,k),lp(6,18,k),`rgba(251,255,216,${l})`);c.restore();
      if(t>1.9){const b=pop(1.95,t,.3)*a;G(610,900,0,.62*b,()=>{for(const i of[-1,1]){O(i*42,-120,24,26,'#fff');O(i*42+4,-116,13,14,'#17122b');T(`M${i*30},-150 l${i*4},-16 M${i*48},-150 l${i*12},-14`,'#fff',6)}})}
      for(let i=0;i<3;i++){const u=((t-1.6)*.6+i/3)%1;if(t>1.6+i*.4)corazon(610+60*Math.sin(u*5+i*2),840-260*u,.34*Math.sin(Math.PI*u)*a)}}
    if(rv>0)bicho(610,850,.98*pop(4.0,t,.28),.03*osc(t,.7),t,{l:.9,ella:1,mala:1,babero:1,cub:1,mx:-.3,my:.1,manoI:[-108,50+10*osc(t,2.4)],manoD:[108,50-10*osc(t,2.4)]});
    hoja(230,1250,-.25,1,'#237d56');hoja(1010,1290,Math.PI+.3,1.0,'#1f7350')});
  pastilla('¿SABÍAS QUE…?',250,pop(-.12,t,.35)*(1-ss(2.3,2.5,t)))}
// ---------- 2. cada especie, su codigo ----------
const COD=[[[0,.13]],[[0,.13],[.32,.13]],[[0,.42],[.62,.13]]];
function e2(t){const T0=5.05,per=1.28;CAM(540,960,lp(1.05,1,sal(li(S1,5.3,t))),0,()=>{noche(t);for(let i=0;i<3;i++){const y=470+i*330,k=pop(S1+.12+i*.26,t,.26),l=t<T0?0:repite(t-T0,per,COD[i]);if(k<=0)continue;G(540,y,0,k,()=>{RR(-460,-135,920,270,40,'rgba(6,20,40,.72)','rgba(214,255,110,.35)',5);G(-310,-10,0,.58,()=>bicho(0,-20,1,0,t+i,{l,vuela:1,mx:.5,boca:.8,...[{},{lazo:1},{ella:1}][i]}));
        c.save();c.beginPath();c.rect(-170,-120,600,240);c.clip();for(let j=-1;j<4;j++)for(const[a,d]of COD[i]){const at=T0+j*per+a,x=300-(t-at)*300;if(t<at||x<-420)continue;const w=Math.min(d,t-at)*300;luz(x+w/2,0,90,VE,.35);RR(x,-24,Math.max(48,w+30),48,24,'#eaff7a')}c.restore();T('M-170,64 L430,64','rgba(214,255,110,.25)',5);O(318,0,9,9,'#fffaf0')})}});
  pastilla('SU PROPIO CÓDIGO',230,pop(6.05,t,.22),'#2f7a3a')}
// ---------- 3. el macho brilla y espera ----------
function e3(t){const P=[[8.62,.13],[8.94,.13],[9.20,.13]],R=[[10.72,.13],[11.04,.13],[11.3,.13]],l=luzde(t,P),r=luzde(t,R),es=t>9.6&&t<10.7,z=1+.05*ss(9.7,10.6,t);CAM(540,960,z,0,()=>{noche(t);pastos(t,1560);
    if(r>0){luz(900,1010,300,VE,.85*r);O(900,1010,20,22,`rgba(251,255,216,${r})`)}
    bicho(400,860+16*osc(t,.8),1.45,.04*osc(t,.6),t,{l,vuela:1,lazo:1,mx:t<9.3?.2:es?(t<10.15?.9:-.7):.95,my:t>10.7?.4:.1,boca:t<9.6?.8:es?-.35:1,sorp:t>10.74&&t<11.2?1:0,cejas:es?.7:0,manoI:es?[-30,70+6*osc(t,5)]:undefined,manoD:es?[30,70-6*osc(t,5)]:t>10.74?[110,-10]:undefined});
    if(es&&t>9.95){const k=pop(9.98,t,.2);G(850,1290,0,k,()=>{O(0,0,60,34,'#3f8f4a');O(52,-16,26,24,'#4fa85a');O(60,-20,9,9,'#fff');O(62,-20,5,5,'#17122b');T('M-20,20 L-60,-40 L-84,34 M0,24 L-10,48 M26,24 L30,48 M60,-40 Q80,-80 110,-84','#2f7338',8)});globoT(840,1150,'CRI… CRI…',.8*k,{px:44})}
    if(t>10.74)for(let i=0;i<4;i++){const u=li(10.8+i*.12,11.7+i*.12,t);if(u>0&&u<1)corazon(400+(i-1.5)*90,560-160*u,.4*Math.sin(Math.PI*u))}})}
// ---------- 4. otra se sabe el codigo ----------
function libreta(x,y,s,rot,tit,dentro,abre=1){G(x,y,rot,s,()=>{RR(-190,-130,380,260,16,'#7a1f38');if(abre){RR(-178,-120,172,240,8,'#fffaf0');RR(6,-120,172,240,8,'#fff4e0');T('M0,-122 L0,122','#d9c4a0',6);dentro&&dentro()}else{texto(tit,0,14,44,'#ffd98a')}})}
function e4(t){const P=[[12.2,.13],[12.42,.13],[12.95,.4],[13.55,.13],[13.87,.13],[14.13,.13]],l=luzde(t,P),ok=t>13.5;CAM(540,900,lp(1.08,1.16,ss(S3,S4,t)),0,()=>{noche(t);c.fillStyle='rgba(4,10,30,.35)';c.fillRect(-W,-H,W*3,H*3);luz(470,1010,620,VE,.35*l);
    bicho(470,790,1.55,-.04+.02*osc(t,.8),t,{l,ella:1,mala:ok?1:0,mx:ok?.1:.55,my:ok?0:.7,ab:ok?1:.8,boca:.2,manoI:[-40,150],manoD:[70,150]});
    libreta(520,1080,1.02,.03,'CÓDIGOS',()=>{const f=(x,y,L,o)=>{let q=x;for(const w of L){RR(q,y,w,18,9,o?'#1fa35b':'#5b4a5e');q+=w+12}};f(-160,-84,[18]);f(-160,-34,[46,18]);f(-160,16,[18,46]);f(-160,66,[46,46]);f(24,-84,[18,46,18]);f(24,-34,[18,18,18],ok);f(24,16,[46]);f(24,66,[18,18]);if(ok){const k=pop(13.5,t,.2);G(134,-24,0,k*.5,()=>ficha(0,0,1,1,60));c.save();c.strokeStyle='#1fa35b';c.lineWidth=6;c.strokeRect(12,-50,96,50);c.restore()}});
    G(520,1080-104*1,0,1,()=>0);hoja(-120,1470,-.28,1.7,'#2b9464');hoja(1190,1490,Math.PI+.30,1.6,'#237d56')});
  if(ok)letrero('¡ESTE!',860,560,.06,pop(13.55,t,.2),0,'#1fa35b')}
// ---------- 5. contesta como el soñaba, y baja feliz ----------
function e5(t){const b=ss(17.05,17.25,t),PL=[[14.75,.12],[15.0,.12],[15.24,.12],[15.9,.12],[16.15,.12],[16.39,.12]],l=luzde(t,PL);if(t<17.05){CAM(540,960,1,0,()=>{for(const i of[0,1]){c.save();c.beginPath();c.rect(-20,i?968:-20,1120,i?1000:972);c.clip();G(i?-700:0,i?760:-190,0,1,()=>noche(t));if(i){c.fillStyle='rgba(20,6,30,.35)';c.fillRect(-20,900,1200,1100)}const s=1.25;if(i)bicho(700,1132,.9,.03*osc(t,.7),t,{l,ella:1,mala:t>16.5?1:0,mx:-.4,my:-.6,boca:1});else bicho(380,430+12*osc(t,.8),s,.03*osc(t,.6),t,{l,vuela:1,lazo:1,mx:.4,my:.5,boca:1,cejas:-.3});c.restore()}RR(-20,960,1120,14,0,'#fffaf0');
        // el mismo codigo, entre los dos
        for(const[a]of PL){const u=t-a;if(u>0&&u<1.3){const o=1-ss(.9,1.3,u);c.globalAlpha=o;const j=PL.findIndex(q=>q[0]==a);const x=390+(j%3)*150-0;RR(x-46,926,92,82,41,'#0c1f42');RR(x-34,938,68,58,29,'#eaff7a');c.globalAlpha=1}}});
      letrero('¡IGUALITO!',800,520,-.04,pop(16.05,t,.22),0,'#2f7a3a');return}
    const u=li(17.15,18.9,t),e=ss(0,1,u),x=lp(260,560,e)+130*Math.sin(e*7),y=lp(300,1000,e);CAM(540,960,lp(1.0,1.18,ss(18,S5,t)),0,()=>{noche(t);for(let i=1;i<16;i++){const uu=e-i*.03;if(uu<0)continue;O(lp(260,560,uu)+130*Math.sin(uu*7),lp(300,1000,uu)+90,14-.7*i,14-.7*i,`rgba(234,255,122,${.6-.036*i})`)}
      const q=repite(t-17.1,.9,[[0,.12],[.25,.12],[.5,.12]]);luz(620,1330,360,VE,.8*q);O(620,1330,24,26,`rgba(251,255,216,${.3+.7*q})`);
      bicho(x,y,1.25,.35*Math.cos(e*7)*(1-e)+.05,t,{l:.8,vuela:1,lazo:1,flores:1,mx:.2,my:.7,boca:1.2,ab:.95,manoD:[104,36]});for(let i=0;i<5;i++){const v=((t*.9+i/5)%1);corazon(x-150+i*76,y-190-120*v,.32*Math.sin(Math.PI*v))}
      hoja(-40,1420,-.3,1.7,'#2b9464');hoja(1120,1440,Math.PI+.36,1.7,'#237d56');if(t>17.9){for(const i of[-1,1]){const k=ss(18.2,18.5,t);O(620+i*46,1236,26*k,22*k,'#fff');O(620+i*46-4,1232,12*k,12*k,'#17122b');T(`M${620+i*76},${1206} L${620+i*22},${1222}`,`rgba(44,28,20,${k})`,10)}}})}
// ---------- 6. ñam ----------
function e6(t){const ce=ent(li(S5,19.62,t)),k=ss(19.62,19.68,t);fondo([[0,'#02050f'],[1,'#081022']]);if(ce<1){const h=lp(1100,0,ce);c.save();c.beginPath();c.rect(-20,960-h,1120,2*h);c.clip();noche(t);bicho(560,1000,1.4,0,t,{l:.8,vuela:1,lazo:1,flores:1,mx:0,my:.2,sorp:1,manoD:[104,36]});c.restore();for(const i of[-1,1]){const y=960+i*h;for(let j=0;j<10;j++){const x=j*120;F(i<0?`M${x-4},${y-6} L${x+124},${y-6} L${x+60},${y+110}Z`:`M${x-64},${y+6} L${x+64},${y+6} L${x},${y-110}Z`,'#fffaf0')}}return}
  const s=1+.18*Math.exp(-(t-19.62)*8);G(540,700,-.06,pop(19.6,t,.2)*s,()=>{texto('¡ÑAM!',0,0,270,'#ffd34f',{bor:'#c9263f',gb:44});texto('¡ÑAM!',0,0,270,'#ffd34f')});chispa(540,620,t,19.62,3.4,'#ffd34f');
  const u=li(19.75,20.35,t),y=lp(820,1210,u*u)-(t>20.35?46*Math.abs(Math.sin((t-20.35)*11))*Math.exp(-(t-20.35)*6):0);if(t>19.75)G(540,y,u*5.2+(t>20.35?0:0),2.1,()=>{F('M0,0 L-34,-18 L-34,18Z','#d8324a');F('M0,0 L34,-18 L34,18Z','#d8324a');RR(-9,-9,18,18,5,'#a51f33')});for(let i=0;i<5;i++){const v=li(19.8+i*.08,20.7,t);if(v>0){c.globalAlpha=1-v*.6;O(300+i*120+30*Math.sin(v*6+i),840+460*v,15,9,['#ff6b8b','#ffd34f','#ff9ab0'][i%3],v*5+i);c.globalAlpha=1}}}
// ---------- 7. a ti tambien te contesto perfecto ----------
const PG=[[21.15,.12],[21.38,.12],[21.6,.12],[22.0,.12],[22.23,.12],[22.45,.12]];
function e7(t){const l=luzde(t,PG);CAM(540,960,lp(1.08,1,sal(li(S6,21.1,t))),0,()=>{fondo([[0,'#17123e'],[1,'#33246a']]);luz(620,900,900,VE,.45*l);RR(-W,1480,W*3,900,0,'#241a4e');chibi(230,1660,1.85,{mx:.8,my:-.2,boca:t>21.9?1:.4,sorpresa:t>21.95?.5:0,cejas:-.2,manoD:[96,-250],resp:osc(t,.3)});
    tel(700,850,1.62,.05,()=>{c.fillStyle=mz('#cfe0f7','#f4ffd0',l);c.fillRect(-102,-198,204,396);const m=(y,txt,mio,t0)=>{const k=pop(t0,t,.18);if(k<=0)return;G(mio?92:-92,y,0,k,()=>{RR(mio?-160:0,-24,160,48,20,mio?'#4f8fe0':'#fff');texto(txt,mio?-80:80,9,24,mio?'#fff':'#17122b')})};m(-110,'¿Café?',1,21.1);m(-46,'¡Café!',0,21.55);m(22,'¿Domingo?',1,21.95);m(86,'¡Domingo!',0,22.35)},{luzp:.35+.6*l,col:VE})});
  for(let i=0;i<3;i++){const o=luzde(t,[PG[i],PG[i+3]]);const k=pop(S6+.2,t,.2);O(420+i*120,330,34*k,34*k,mz('#3a3560','#eaff7a',o));if(o>.05)luz(420+i*120,330,130,VE,.6*o)}
  letrero('PERFECTO',780,440,.05,pop(22.12,t,.2),0,'#1fa35b')}
// ---------- 8. demasiadas coincidencias ----------
const V8=[[23.42,24.72,'UNA CANCIÓN',0],[26.0,27.32,'ALGO SERIO',1]];
function tarjeta(x,y,k,rot,cab,tit,ic,ok,t,ella){if(k<=0)return;G(x,y,rot,k,()=>{c.shadowColor='rgba(10,6,30,.35)';c.shadowBlur=26;c.shadowOffsetY=12;RR(-215,-250,430,500,40,'#fffaf0');c.shadowColor='transparent';RR(-215,-250,430,92,[40,40,0,0],ella?'#c9425e':'#3f78c4');texto(cab,0,-188,46,'#fff');ic();texto(tit,0,196,44,'#17122b');if(ok>0)G(168,-120,.1,ok,()=>ficha(0,0,1,1,56))})}
const nota8=t=>{G(0,10,.06*osc(t,1.6),1.5,()=>{T('M-26,56 L-26,-50 L44,-66 L44,40','#5a3aa8',13);O(-44,58,24,18,'#5a3aa8',-.3);O(26,42,24,18,'#5a3aa8',-.3)})},anillo8=t=>{G(0,20,0,1.35,()=>{c.beginPath();c.arc(0,20,54,0,TAU);T2('#e0a92e',17);F('M-28,-46 L28,-46 L44,-70 L22,-94 L-22,-94 L-44,-70Z','#9fe4ff');T('M-44,-70 L44,-70 M-14,-70 L0,-46 L14,-70','#fff',5)});brillos(0,-70,80,50,3,t,.9,5,.7,'#ffffff')};
function e8(t){const s=t<25.68?0:1,[a,b,tit]=V8[s],ic=s?anillo8:nota8,li0=t>28.0;CAM(540,960,1+.03*ss(a-.2,b+.9,t),0,()=>{fondo([[0,s?'#3a1f5e':'#17346a'],[1,s?'#7a2f6a':'#3a5aa8']]);haces(540,860,16,1500,.10,t,3,'255,255,255');const kk=ss(b,b+.22,t);tarjeta(lp(540,300,kk),lp(840,800,kk),pop(a-.24,t,.24)*lp(1.25,1,kk),-.05*kk-.02,'TÚ',tit,()=>ic(t),pop(a+.55,t,.2),t,0);tarjeta(780,860,pop(b,t,.22),.05,'ELLA',tit,()=>ic(t),pop(b+.18,t,.2),t,1);if(t>b)globoT(560,1230,s?'¡YO TAMBIÉN!':'¡YO TAMBIÉN!',pop(b+.3,t,.22),{px:60,col:'#c9425e',ct:'#fff',cola:[60,-90]});
      // el ojo de ella se asoma con el codigo
      if(s&&t>27.6){const k=ss(27.6,27.85,t);G(930,lp(560,430,k),.1,.62,()=>bicho(0,0,1.3,-.12,t,{l:repite(t,.6,[[0,.12],[.25,.12]]),ella:1,mala:1,mx:-.8,my:.4}))}});
  pastilla(s?'2 DE 2':'1 DE 2',270,pop(b+.25,t,.2),'#1fa35b')}
// ---------- 9. no era tu alma gemela ----------
function medio(x,y,s,i,car,t,rot=0){G(x,y,rot,[s*i,s],()=>{const p='M0,-46 C-24,-108 -128,-106 -128,-16 C-128,56 -44,96 0,138 '+(i>0?'L-16,104 L10,66 L-18,28 L10,-10Z':'L16,104 L-10,66 L18,28 L-10,-10Z');if(car){F(p,'#c99a5e');T(p,'#a87a42',7,'butt');for(let j=0;j<6;j++)T(`M-118,${-50+j*24} L-20,${-50+j*24}`,'rgba(120,80,40,.28)',5)}else{F(p,'#e8263e');F('M-104,-30 C-104,-64 -78,-78 -62,-74 C-82,-60 -92,-44 -92,-20Z','rgba(255,255,255,.4)')}})}
function e9(t){const j=ss(28.55,29.05,t),g=ss(29.5,29.72,t),cae=ent(li(29.85,30.25,t)),q=sacude(t,29.05,10,9);CAM(540+q[0],900+q[1],lp(1,1.08,ss(29.4,S9,t)),0,()=>{fondo([[0,mz('#4a1f5e','#1a1636',g)],[1,mz('#c94a7a','#3a2f5a',g)]]);if(g<1)haces(540,860,18,1500,.14*(1-g),t,7,'255,220,230');medio(lp(260,540,j),lp(860,860,j),3.1,1,0,t,lp(-.3,0,j));G(lp(830,546,j),lp(860,866,j),lp(.3,0,j)+.5*cae+(g>0&&cae<=0?.03*osc(t,6):0),[Math.max(.02,Math.abs(Math.cos(Math.PI*g))),1],()=>{const car=g>.5;G(0,60*cae,0,1,()=>medio(0,0,3.1,-1,car,t));if(car){G(170,10,.14,1,()=>{texto('CARTÓN',0,0,58,'#7a4f22')});RR(80,-150,100,34,4,'rgba(255,240,190,.75)')}});if(t>29.04&&g<=0)chispa(540,860,t,29.04,3,'#ffd0dc')})}
// ---------- 10. se habia aprendido tu codigo ----------
function hojaP(k,quien){// una hoja de la libreta con el perfil copiado
  RR(-330,-430,660,860,26,'#fffaf0');for(let i=0;i<9;i++)O(-296,-372+i*92,13,13,'#2a1a4a');T('M-256,-430 L-256,430','rgba(232,38,62,.35)',5);
  if(quien==0){RR(-224,-384,180,200,14,'#cfe0f7');c.save();c.beginPath();c.roundRect(-224,-384,180,200,14);c.clip();G(-134,-268,0,.72,()=>busto(0,0,1,{mx:.2,boca:.8,resp:0}));c.restore();texto('TÚ',120,-300,110,'#17122b');texto('SU CÓDIGO:',110,-214,40,'#c9263f');['SU CANCIÓN','ALGO SERIO','CAFÉ','DOMINGOS'].forEach((s,i)=>{const y=-104+i*112;T(`M-224,${y+34} L290,${y+34}`,'#d9dff0',4);texto(s,-150,y+16,50,'#17122b',{al:'left'});ficha(-194,y,1,pop(30.72+i*.2,TF??0,.18),34)})}
  else{RR(-224,-384,180,200,14,'#e3e6f2');O(-134,-310,44,44,'#aab2cc');F('M-210,-184 C-206,-250 -62,-250 -58,-184Z','#aab2cc');texto('EL QUE',120,-316,64,'#17122b');texto('SIGUE',120,-246,64,'#17122b');for(let i=0;i<4;i++){const y=-104+i*112;T(`M-224,${y+34} L290,${y+34}`,'#d9dff0',4);c.save();c.beginPath();c.roundRect(-222,y-28,56,56,12);T2('#aab2cc',6);c.restore()}}}
function e10(t){const p=ss(31.95,32.4,t),lz=1-ss(32.95,33.25,t),fl=t>32.7&&t<32.95?.88+.12*Math.sin(t*50):1,l=lz*fl;CAM(540,960,lp(1.1,1,sal(li(S9,30.6,t))),0,()=>{fondo([[0,mz('#02050f','#0c1f42',l)],[1,mz('#02050f','#1f4a4e',l)]]);luz(540,1500,1500,VE,.5*l);
    c.save();c.globalAlpha=lp(.05,1,l);G(540,880,-.02,1.1,()=>{RR(-352,-452,704,904,34,'#7a1f38');hojaP(1,p>0?1:0);if(p>0&&p<1){c.save();c.translate(-330,0);c.scale(Math.cos(Math.PI*p),1);c.translate(330,0);if(p<.5)hojaP(1,0);else RR(-330,-430,660,860,26,'#efe4cf');c.restore()}});
    G(150,1640,.1,1.25,()=>bicho(0,0,1,0,t,{l,ella:1,mala:1,mx:.7,my:-.6}));c.restore()})}
function negro(t){c.fillStyle='#000';c.fillRect(0,0,W,H);const k=1-li(CORTE,CORTE+.26,t);if(k>0){luz(150,1880,200*k,VE,.6*k)}}
const ESC=[[0,S1,e1],[S1,S2,e2],[S2,S3,e3],[S3,S4,e4],[S4,S5,e5],[S5,S6,e6],[S6,S7,e7],[S7,S8,e8],[S8,S9,e9],[S9,CORTE,e10]];
const RAP=[[1.3,3],[17.05,20.4],[28.5,29.1],[31.9,32.45]];
const BARR=[[S1,1],[S6,1],[25.68,1],[S9,1]];
