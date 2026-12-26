// final2_20.js: lo propio del final de cada video de la tanda 21 (ver final2.js)
const arriba11=z=>z?{manoI:[-104,-420],manoD:[104,-420]}:{};
const sube12=(z,t,i,h=24)=>z?h*Math.abs(Math.sin(t*8+i)):0;
const roca13=(tx,co='#6a6480',px=84)=>{F('M-250,190 L-280,-20 L-170,-200 L40,-240 L220,-150 L280,40 L220,190Z',co);F('M-170,-200 L40,-240 L-20,-90 L-150,-70Z',mz(co,'#ffffff',.22));F('M280,40 L220,190 L-250,190 L-60,80Z',mz(co,'#000000',.22));tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.05+px*.35,px,'#fffaf0'))};
const CH15={ro:'#3f78c4',ro2:'#2f5fa4'};   // el muchacho de siempre
const gente15=(t,z,Q,y=1410)=>{for(const[i,x,s]of[[0,610,.86],[1,790,.94],[2,965,.86]])chibi(x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...arriba11(z)})};
const tres15=(t,z,s,f,h=30,y=1440)=>{for(const[i,x,q]of[[0,600,.82],[1,790,1],[2,970,.82]])f(x,y-sube12(z,t,i,h),s*q,i,{t,p:i,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:z?-.1:.3})};
const brz15=(z,a=200,b=400)=>z?{mI:[-a,-b],mD:[a,-b]}:{};
const plan18=(tx,y,px,co='#3a3450')=>texto(tx,0,y,px,co,{w:900});
const nub21=(x,y,s,co='#c898c0')=>G(x,y,0,s,()=>{for(const[p,q,r]of[[-150,20,70],[-60,-30,96],[60,-36,100],[150,18,72],[0,30,96]])O(p,q,r,r*.8,co)});
// el mar de noche, con luz desde arriba
const mar21=(t,n)=>{fondo([[0,mz('#3aa0d0','#123a7a',n)],[1,mz('#0c3a70','#050f34',n)]]);haces(540,-200,14,2400,.22,t,2,'190,230,255');for(let i=0;i<34;i++){const v=(t*.06+az(i,1))%1;O(az(i,2)*1080,1950-2000*v,4+6*az(i,3),4+6*az(i,3),'rgba(210,240,255,.35)')}};
const FIN2={
  arco:{K:'#ff7ad0',mov:'vuela',flota:1,gy:1450,h:560,sinloma:1,mundo:(t,n)=>{fondo([[0,'#2a3a8a'],[1,'#ffb0a0']]);estrellas(50,4,t,700,.8);for(let i=0;i<7;i++)nub21(((i*240+t*26)%1500)-200,1330+70*Math.sin(i*2.1),1.7);for(let i=0;i<5;i++)nub21(((i*330-t*14)%1700+1700)%1700-300,560+110*(i%3),.9,'#6a5a9c')},cx:785,cy:880,R:290,
    cosa:t=>{for(const[x,y,r]of[[-190,30,110],[-80,-80,140],[80,-90,150],[200,10,115],[0,70,150],[-110,90,100],[120,90,110]])O(x,y,r,r*.86,'#4a4a6a');for(const[x,y,r]of[[-80,-110,90],[80,-120,96]])O(x,y,r,r*.7,'#64648a');for(let i=0;i<5;i++)T(`M${-180+i*90},170 l-22,64`,'#8ac8f0',12);plan18('NO SE VE',-10,88,'#fffaf0');plan18('NADA',90,96,'#fffaf0')},
    testigos:(t,z)=>gente15(t,z,[{ella:1,ro:'#e8b03a',pelo:'#5a3a2a'},{...CH15},{ro:'#5a9a6a',pelo:'#8a5a2a'}])},
  marte:{K:'#5ab8ff',mov:'gira',flota:1,gy:1450,h:560,sinloma:1,mundo:(t,n)=>rojo20(t,{k:1,s:1}),cx:785,cy:880,R:290,
    cosa:t=>{RR(-14,120,28,150,6,'#8a6a4a');RR(-250,-200,500,330,24,'#c8283e','#fff',14);plan18('SE ACABÓ',-60,72,'#fffaf0');plan18('TODO',66,120,'#fffaf0')},
    testigos:(t,z)=>tres15(t,z,.55,(x,y,s,i,o)=>mart(x,y,s,{...o,co:['#5a9ae0','#e8b05a','#8ad0b0'][i],...brz15(z,220,330)}))},
  azul:{K:'#4ad8ff',mov:'desliza',flota:1,gy:1450,h:560,sinloma:1,mundo:(t,n)=>mar21(t,Math.max(n,.6)),cx:785,cy:880,R:290,
    cosa:t=>{for(const[x,y,r]of[[-90,-260,-.12],[90,-270,.1]])G(x,y,r,1,()=>RR(-26,-50,52,70,14,'#3a3450'));O(0,0,250,250,'#e8485a');O(0,0,206,206,'#fffaf0');for(let i=0;i<12;i++){const A=i*TAU/12;T(`M${180*Math.cos(A)},${180*Math.sin(A)} L${198*Math.cos(A)},${198*Math.sin(A)}`,'#3a3450',9)}T(`M0,0 L${130*Math.cos(t*16)},${130*Math.sin(t*16)} M0,0 L80,-50`,'#3a3450',14);plan18('¡RÁPIDO!',96,62,'#c8283e')},
    testigos:(t,z)=>tres15(t,z,.5,(x,y,s,i,o)=>balli(x,y-120,s,{...o,dir:-1,co:['#5a9ad0','#7a8ab8','#4a7ac8'][i]}))},
  masa:{K:'#ffd02a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{kinder20(t);RR(-W,-H,W*3,H*3,0,`rgba(40,20,70,${.5*Math.max(n,.8)})`)},cx:785,cy:890,R:290,
    cosa:t=>{RR(-260,-190,520,380,18,'#c8925a');RR(-260,-190,520,70,[18,18,0,0],'#b07a44');RR(-40,-190,80,380,0,'#e8c890');G(0,30,-.05,1,()=>{RR(-225,-66,450,132,12,'#fffaf0','#c8283e',10);plan18('NO SIRVE',26,82,'#c8283e')})},
    testigos:(t,z)=>tres15(t,z,.72,(x,y,s,i,o)=>plasi(x,y,s,{...o,co:['#4ab8ff','#5ad07a','#b07aff'][i],...brz15(z,210,360)}))},
  vela:{K:'#6affb0',mov:'vuela',flota:1,gy:1450,h:560,sinloma:1,mundo:(t,n)=>lagu20(t,{n:Math.max(n,.9),s:1}),cx:785,cy:880,R:290,
    cosa:t=>{O(0,-10,250,220,'#2a2444');for(const e of[-1,1]){F(`M${e*110},-190 L${e*220},-300 L${e*226},-90Z`,'#2a2444');O(e*88,-70,48,54,'#ffb02a');O(e*88,-62,18,38,'#1a1030')}F('M-120,40 L-80,96 L-40,46 L0,100 L40,46 L80,96 L120,40 L110,30 H-110Z','#fffaf0');plan18('PELIGRO',178,80,'#ffe08a')},
    testigos:(t,z)=>tres15(t,z,.55,(x,y,s,i,o)=>pati18(x,y,s,{...o,p:i,co:['#2f9a6a','#8a6a4a','#2f9a6a'][i]}))},
  selena:{K:'#d86aff',mov:'gira',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{fondo([[0,'#180a3a'],[1,'#7a2a8a']]);for(let i=0;i<5;i++){const A=Math.PI/2+.3*Math.sin(t*1.3+i);haces(60+i*240,40,2,1700,.3,t,i,['255,160,230','190,150,255'][i%2],A-.1,A+.1)}piso('#2c1450',1430);O(540,1450,560,60,'rgba(255,180,240,.18)');for(let i=0;i<14;i++){const h=1700+30*Math.sin(t*5+i*1.7);O(i*84,h+60,52,60,'#140826');T(`M${i*84+30},${h+60} V${h-70}`,'#140826',26)}},cx:785,cy:890,R:290,
    cosa:t=>{RR(-240,-250,480,480,20,'#fffaf0','#a898b8',8);for(let i=0;i<3;i++)T(`M-190,${-170+i*62} h${[380,320,350][i]}`,'#c8bcd4',12);G(0,80,-.12,1,()=>{RR(-216,-84,432,168,16,'rgba(0,0,0,0)','#e8283e',16);plan18('LO DIJISTE',-6,64,'#e8283e');plan18('MAL',62,66,'#e8283e')})},
    testigos:(t,z)=>gente15(t,z,[{...PAPS},{...SELN},{ella:1,ro:'#3a8ac8',pelo:'#3a2420'}]),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(0,250,lp(1.2,1.6,k),{...CH15,mx:.1,my:lp(.6,-.3,k),cejas:lp(1,-.3,k),boca:q>.4?1.5+.5*Math.sin(t*10):-.5,...(q>.5?{manoI:[-150,-330],manoD:[150,-330]}:{manoI:[-60,-150],manoD:[12,-290]})});if(q>.4)[['HOLA','#ff5a8a',-170,-590],['JOLA','#5ac86a',20,-715],['OLA','#4ab0ff',150,-575]].forEach(([w,co,x,y],i)=>G(x,y+12*Math.sin(t*4+i),.08*Math.sin(t*3+i),ss(.4+i*.12,.6+i*.12,q)+.001,()=>{RR(-116,-54,232,108,24,co);plan18(w,24,68,'#fff')}))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{mic21(0,40,3.6,.35+.06*Math.sin(t*3));for(let i=0;i<3;i++)texto(i%2?'♪':'♫',[-210,220,190][i],[-120,-190,120][i]+16*Math.sin(t*4+i),120,'#ffe08a')}},
  togo:{K:'#6ad8ff',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>alas20(t,{n:Math.max(n,.85),v:.5,mont:1}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-200,60,400,200,14,'#6a6a84');RR(-240,220,480,60,10,'#565670');RR(-160,100,320,110,8,'#e8c04a');plan18('¿QUIÉN?',176,70,'#3a2c14');F('M-120,60 C-150,-60 -80,-160 0,-160 C80,-160 150,-60 120,60Z','#8a8aa4');O(0,-200,96,92,'#8a8aa4');for(const e of[-1,1])F(`M${e*30},-270 L${e*84},-330 L${e*98},-220Z`,'#8a8aa4');plan18('?',-150,150,'#fffaf0')},
    testigos:(t,z)=>tres15(t,z,.62,(x,y,s,i,o)=>husk(x,y,s,{...o,co:['#8a6a4a','#2a2834','#a8a0b0'][i],...(z?{mI:[-150,-330],mD:[150,-330]}:{})})),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(-170,250,1.45,{ella:1,ro:'#c8589a',pelo:'#6a6478',mx:.4,my:lp(.6,-.1,k),cejas:lp(1,-.3,k),boca:lp(-.6,1.8,k),manoD:q>.5?[130,-290]:[60,-150]});if(q>.02)G(lp(420,130,q),70-20*Math.sin(t*3),.05*Math.sin(t*4),1.25*q+.001,()=>{for(const e of[-1,1])F(`M${e*26},20 L${e*70},190 L${e*36},164 L${e*8},196Z`,'#3a7ac8');O(0,0,104,104,'#ffc83a');O(0,0,78,78,'#ffe08a');plan18('GRACIAS',14,36,'#7a4a10')});if(q>.8)brillos(130,60,150,170,7,t,1)},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{G(0,-20,.05*Math.sin(t*3),2.0,()=>{O(0,50,70,56,'#eaf4ff');for(const[x,y,r]of[[-76,-16,.5],[-30,-62,.1],[30,-62,-.1],[76,-16,-.5]])O(x,y,28,36,'#eaf4ff',-r)})}},
  sangre:{K:'#ffc22a',mov:'quieto',gy:1450,h:560,sinloma:1,mundo:(t,n)=>donac20(t,{n:Math.max(n,.92)}),cx:785,cy:890,R:290,
    cosa:t=>{G(-20,-30,-.5,1.75,()=>agujas20(0,0,1));G(0,120,.04,1,()=>{RR(-250,-66,500,132,16,'#4a3a7a','#fff',9);texto('TENGO MIEDO',18,20,54,'#fffaf0',{w:900})})},
    testigos:(t,z)=>tres15(t,z,.8,(x,y,s,i,o)=>G(x,y,.05*Math.sin(t*3+i),s,()=>{F('M-90,-160 C-110,-40 -60,0 0,0 C60,0 110,-40 90,-160Z',['#ffc0d4','#bfe0f8','#fff0b8'][i]);O(0,-190,88,82,['#f8ccb0','#8a5a3c','#e8b088'][i]);T('M-6,-270 q14,-20 26,-4','#5a3a26',8);for(const e of[-1,1])O(e*32,-192,z?13:11,z?15:12,'#2a1a24');T(z?'M-24,-162 Q0,-130 24,-162':'M-12,-158 Q0,-150 12,-158','#8a3a40',7);T('M-86,-120 Q0,-80 86,-120','rgba(255,255,255,.6)',9)})),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(0,250,1.6,{...CH15,mx:lp(.6,-.1,k),my:lp(.3,-.3,k),cejas:lp(1,-.4,k),boca:lp(-.7,1.9,k),...(q>.5?{manoI:[-120,-410],manoD:[120,-410]}:{manoI:[-60,-250],manoD:[60,-250]})});if(q>.5){G(0,-20,0,1,()=>corazon(0,60,.5*ss(.5,.8,q)*(1+.1*Math.sin(t*8))));brillos(0,-160,300,260,10,t,1)}},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{F('M0,-230 C150,-30 180,60 150,140 C110,240 -110,240 -150,140 C-180,60 -150,-30 0,-230Z','#e8283e');F('M-60,20 C-100,80 -96,130 -66,160 C-70,110 -66,70 -40,30Z','rgba(255,255,255,.5)');corazon(20,70,1.1)}},
  winton:{K:'#ffb86a',mov:'quieto',gy:1450,h:560,sinloma:1,mundo:(t,n)=>estu20(t),cx:785,cy:890,R:290,
    cosa:t=>{RR(-250,-170,500,370,20,'#4a4a6a');RR(-250,-170,500,60,[20,20,0,0],'#5e5e84');T('M-110,-170 V-230 Q-110,-290 0,-290 Q110,-290 110,-230 V-170','#8a90a8',34);plan18('EL',-30,80,'#fffaf0');plan18('SILENCIO',70,88,'#fffaf0');O(0,130,20,20,'#ffd34f')},
    testigos:(t,z)=>gente15(t,z,[{ella:1,ro:'#c8485a',pelo:'#d0c8d4'},{ro:'#4a6a8a',pelo:'#9a929e'},{ella:1,ro:'#5a7a5a',pelo:'#e0d8e4'}]),
    meta:(t,k)=>{const q=ss(.25,.85,k);chibi(lp(-60,-150,q),250,1.4,{ella:1,ro:'#6a9a7a',ro2:'#4a7458',pelo:'#5a3a26',mx:.5,my:lp(.5,-.1,k),cejas:lp(.8,-.2,k),boca:lp(-.4,1.7,k),manoD:[lp(60,140,q),-250]});chibi(lp(420,125,q),250,1.4,{...CH15,mx:-.5,my:-.1,cejas:lp(.4,-.2,k),boca:lp(.2,1.7,k),manoI:[lp(-60,-130,q),-250]});if(q>.6)G(20,-470,0,1.1*ss(.6,.9,q)+.001,()=>{RR(-190,-64,380,128,30,'#fffaf0');F('M-20,60 L20,60 L0,104Z','#fffaf0');plan18('¡GRACIAS!',22,60,'#c8485a')})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>album20(0,20,.92,{t,k:1})},
  mane:{K:'#5aff8a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>alde20(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['NO HAY','HOSPITAL'],'#6a5a6e',76),
    testigos:(t,z)=>gente15(t,z,[{ella:1,piel:'#5e3c2a',ro:'#3a8ac8',pelo:'#17110f'},{...MANV},{...MAMV}]),
    meta:(t,k)=>{const q=ss(.2,.85,k);if(q>.03)G(10,40,0,.84,()=>hosp20(0,0,1,q));chibi(-20,262-(q>.7?20*Math.abs(Math.sin(t*7)):0),1.2,{...MANV,mx:0,my:lp(.5,-.4,k),cejas:lp(.9,-.3,k),boca:lp(-.5,1.8,k),...(q>.6?{manoI:[-100,-400],manoD:[100,-400]}:{manoI:[-60,-150],manoD:[60,-150]})})},my_:1180,mx_:770,ap:[-60,20],nE:.05,
    simb:t=>{RR(-190,-190,380,380,60,'#fffaf0');RR(-46,-140,92,280,14,'#e8283e');RR(-140,-46,280,92,14,'#e8283e');corazon(150,150,1.0*(1+.06*Math.sin(t*6)))}}
};
