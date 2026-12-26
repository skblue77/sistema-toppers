// final2_20.js: lo propio del final de cada video de la tanda 20 (ver final2.js)
const arriba11=z=>z?{manoI:[-104,-420],manoD:[104,-420]}:{};
const sube12=(z,t,i,h=24)=>z?h*Math.abs(Math.sin(t*8+i)):0;
const roca13=(tx,co='#6a6480',px=84)=>{F('M-250,190 L-280,-20 L-170,-200 L40,-240 L220,-150 L280,40 L220,190Z',co);F('M-170,-200 L40,-240 L-20,-90 L-150,-70Z',mz(co,'#ffffff',.22));F('M280,40 L220,190 L-250,190 L-60,80Z',mz(co,'#000000',.22));tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.05+px*.35,px,'#fffaf0'))};
const CH15={ro:'#3f78c4',ro2:'#2f5fa4'};   // el muchacho de siempre
const gente15=(t,z,Q,y=1410)=>{for(const[i,x,s]of[[0,610,.86],[1,790,.94],[2,965,.86]])chibi(x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...arriba11(z)})};
const tres15=(t,z,s,f,h=30,y=1440)=>{for(const[i,x,q]of[[0,600,.82],[1,790,1],[2,970,.82]])f(x,y-sube12(z,t,i,h),s*q,i,{t,p:i,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:z?-.1:.3})};
const brz15=(z,a=200,b=400)=>z?{mI:[-a,-b],mD:[a,-b]}:{};
const plan18=(tx,y,px,co='#3a3450')=>texto(tx,0,y,px,co,{w:900});
const puerta20=()=>{RR(-190,-270,380,540,14,'#3a3450');RR(-166,-246,332,516,8,'#5a6a9a');RR(-130,-210,264,180,6,'#4a5a88');RR(-130,40,264,190,6,'#4a5a88');O(120,10,18,18,'#ffd34f');RR(-140,-130,280,130,10,'#fffaf0');plan18('CERRADO',-44,54,'#c8283e')};
const FIN2={
  einst:{K:'#5aa8ff',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{fondo([[0,mz('#c8966a','#241c44',n)],[1,mz('#f4dcb0','#6a4a6a',n)]]);RR(80,470,920,560,16,mz('#8a5a34','#3a2a3e',n));RR(104,494,872,512,6,mz('#24564a','#16343a',n));for(const[tx,x,y,p]of[['E = mc²',360,690,120],['∫ x dx',760,620,70],['π r²',800,860,80],['√2',240,890,80]])texto(tx,x,y,p,'rgba(255,250,240,.5)',{w:800});piso(mz('#8a5a3a','#2a2036',n),1430)},cx:785,cy:890,R:290,
    cosa:t=>{RR(-230,-270,460,540,14,'#fffaf0','#c8c0d8',6);plan18('MATEMÁTICAS',-180,58);for(let i=0;i<3;i++)T(`M-180,${-120+i*44} H${[120,60,150][i]}`,'#c8c0d8',10);G(0,120,-.08,1,()=>{RR(-200,-76,400,130,12,'rgba(255,250,240,.9)','#c8283e',11);plan18('REPROBÓ',22,84,'#c8283e')})},
    testigos:(t,z)=>gente15(t,z,[{ella:1,ro:'#e87a5a',pelo:'#5a3a2a'},{...EINJ},{ro:'#5a9a6a',pelo:'#8a5a2a'}])},
  empera:{K:'#7ae0ff',mov:'desliza',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{polo20(t,{n:Math.max(n,.85)});ventis20(t,26,.5)},cx:785,cy:890,R:290,
    cosa:t=>{F('M-250,190 L-280,-20 L-170,-200 L40,-240 L220,-150 L280,40 L220,190Z','#8ac8ea');F('M-170,-200 L40,-240 L-20,-90 L-150,-70Z','#dff4ff');F('M280,40 L220,190 L-250,190 L-60,80Z','#5aa0cc');plan18('YO PUEDO',-10,80,'#143a6a');plan18('SOLO',104,120,'#143a6a')},
    testigos:(t,z)=>tres15(t,z,.62,(x,y,s,i,o)=>empe(x,y,i==1?s:s*.8,{...o,bebe:i==1?0:1,...brz15(z,190,330)}))},
  neptu:{K:'#5ad8ff',mov:'gira',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{fondo([[0,'#0a0828'],[1,'#26307a']]);estrellas(150,6,t,1950,1);O(180,420,44,44,'#fff0b0');luz(180,420,260,'255,236,170',.8)},cx:785,cy:880,R:290,
    cosa:t=>{T('M-90,-170 C-90,-290 90,-290 90,-170','#3a3a50',36);F('M-190,-170 L190,-170 L270,230 L-270,230Z','#4a4a62');F('M-190,-170 L-110,-170 L-170,230 L-270,230Z','#5e5e7c');plan18('LA PRESIÓN',60,72,'#fffaf0')},
    testigos:(t,z)=>tres15(t,z,.55,(x,y,s,i,o)=>neptu20(x,y,s,{...o,co:['#e8785a','#8ad8c8','#c89ae8'][i],...brz15(z,240,330)}))},
  curie:{K:'#8aff9a',mov:'quieto',gy:1450,h:560,sinloma:1,mundo:(t,n)=>lab20(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-270,-190,540,380,18,'#6a7084');RR(-240,-160,480,320,10,'#8088a0');for(const x of[-210,210])for(const y of[-130,130])O(x,y,11,11,'#5a6074');plan18('TE VAN A',-20,84,'#fffaf0');plan18('OLVIDAR',84,100,'#fffaf0')},
    testigos:(t,z)=>gente15(t,z,[{ella:1,ro:'#ffb03a',pelo:'#5a3a2a'},{...CH15},{ro:'#8a7a5a',pelo:'#dcd8e6'}])},
  yanki:{K:'#ffb02a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>diaman20(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>puerta20(),
    testigos:(t,z)=>gente15(t,z,[{ella:1,ro:'#e8485a',pelo:'#3a2420'},{...YANN},{ro:'#3a7ac8',pelo:'#1c1418',piel:'#c8885a'}])},
  fredi:{K:'#ffe04a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{fondo([[0,'#120e3a'],[1,'#8a3a6a']]);for(let i=0;i<4;i++){const A=Math.PI/2+.25*Math.sin(t*1.4+i);haces(120+i*280,60,2,1700,.35,t,i,['255,220,120','160,210,255'][i%2],A-.13,A+.13)}piso('#3a2050',1430);O(540,1450,560,60,'rgba(255,220,120,.16)')},cx:785,cy:890,R:290,
    cosa:t=>{RR(-210,-280,420,560,200,'#c8923a');RR(-182,-252,364,504,176,'#bfe0ec');F('M-130,120 L40,-250 L110,-240 L-90,200Z','rgba(255,255,255,.45)');T('M20,-250 L-20,-90 L50,20 L-30,120 L10,250','#5a7a90',9);plan18('TÁPATE',-30,86,'#c8283e');plan18('LA BOCA',66,76,'#c8283e')},
    testigos:(t,z)=>gente15(t,z,[{ella:1,ro:'#c8589a',pelo:'#5a3a26'},{...FREN},{ro:'#5a9a6a',pelo:'#8a5a2a'}]),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(0,240,1.5,{...CH15,mx:.1,my:lp(.5,-.4,k),cejas:lp(1,-.3,k),boca:lp(0,1.9,k),...(q>.4?{manoI:[-120,-400],manoD:[84,-256]}:{manoI:[-60,-150],manoD:[12,-290]})});if(q>.4){G(84*1.5,240-256*1.5,-.4,1.1,()=>{RR(-9,0,18,86,8,'#3a3450');O(0,-12,26,28,'#c8d0e0')});for(let i=0;i<5;i++){const v=(t*.6+i/5)%1;texto(i%2?'♪':'♫',-260+i*130,-140-330*v,90,`rgba(255,240,150,${Math.sin(Math.PI*v)})`)}}},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{G(0,120,.06*Math.sin(t*2),2.2,()=>{RR(-13,-10,26,120,10,'#3a3450');O(0,-40,52,58,'#e8ecf6');T('M-42,-64 h84 M-52,-40 h104 M-42,-16 h84 M0,-98 v116','#8a90a8',6);RR(-46,-2,92,14,6,'#ffc83a')})}},
  frida:{K:'#ff5a9a',mov:'quieto',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{cuartoF20(t,{n:Math.max(n,.8)});for(const x of[60,1020]){RR(x-50,1330,100,110,[8,8,26,26],'#8a4a3a');for(let i=0;i<5;i++)T(`M${x},1332 q${-60+i*30},-90 ${-90+i*45},-170`,'#2a6a4a',14)}},cx:785,cy:890,R:290,
    cosa:t=>{RR(-290,-250,28,420,8,'#6a4428');RR(262,-150,28,320,8,'#6a4428');RR(-280,-70,560,150,20,'#e8c04a');RR(-280,-100,560,60,26,'#fffaf0');for(let i=0;i<5;i++)O(-210+i*105,30,22,22,'#e8485a');RR(-235,-222,470,104,16,'#3a2a5a','#fffaf0',7);plan18('SE ACABÓ',-148,64,'#fffaf0')},
    testigos:(t,z)=>gente15(t,z,[MAMF,{...FRIJ},PAPF]),
    meta:(t,k)=>{const q=ss(.2,.85,k);G(-60,250,0,1.35,()=>caball20(0,-150,1,()=>{RR(-130,-150,260,212,2,mz('#fffaf0','#ffb86a',q));if(q>.1)G(0,0,0,1,()=>{c.save();c.beginPath();c.rect(-130,-150,260,212);c.clip();haces(0,-20,12,240,.5*q,t,3,'255,255,230');busto(0,10,.62,{...CH15,mx:0,my:-.1,cejas:-.3,boca:1.7});c.restore()},{a:q})}));chibi(210,260,1.15,{...CH15,dir:-1,mx:.6,my:-.3,cejas:lp(.9,-.3,k),boca:lp(-.6,1.5,k),manoD:[120,-300+20*Math.sin(t*9)]})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{for(let i=0;i<9;i++){const A=i*TAU/9+t*.25;G(190*Math.cos(A),-60+190*Math.sin(A),0,1,()=>{const co=['#e8384f','#ff8a3a','#e83a8a','#ffd34f'][i%4];for(let j=0;j<6;j++)O(30*Math.cos(j*1.05),30*Math.sin(j*1.05),24,24,co);O(0,0,18,18,'#fff0b0')})}corazon(0,-60,1.9)}},
  hawki:{K:'#b08aff',mov:'vuela',flota:1,gy:1450,h:560,sinloma:1,mundo:(t,n)=>cosmos20(t),cx:785,cy:880,R:290,
    cosa:t=>{calen16(0,30,1.9,'QUEDAN','',{co:'#4a4a7a'});plan18('2',110,190,'#c8283e');plan18('AÑOS',210,80,'#2a2440')},
    testigos:(t,z)=>gente15(t,z,[{ella:1,ro:'#e8785a',pelo:'#4a2c22'},{...HAWJ},{ro:'#5a9a6a',pelo:'#6a6470'}]),
    meta:(t,k)=>{const q=ss(.2,.85,k);if(q>0)haces(0,-60,16,620,.35*q,t,3,'255,240,200');chibi(0,250,1.6,{...CH15,mx:0,my:lp(.6,-.5,k),cejas:lp(1,-.3,k),ab:lp(.2,1,q),boca:lp(-.6,1.8,k),...(q>.6?{manoI:[-140,-420],manoD:[140,-420]}:{manoI:[-60,-150],manoD:[60,-150]})});if(q>.6)for(let i=0;i<4;i++)regal20(-330+i*220,250-20*Math.abs(Math.sin(t*5+i)),1.0*ss(.6,.8+i*.05,q)+.001,['#e8485a','#3a8ac8','#5ab86a','#a85ac8'][i],0)},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>agujero20(0,-30,1.0,t)},
  koko:{K:'#ffa04a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>selva20(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['ERA SOLO','UN GATO'],'#5a5a7a',80),
    testigos:(t,z)=>tres15(t,z,.95,(x,y,s,i,o)=>gatib(x,y,s*(i==1?1:.95),{...o,co:['#e8a05a','#8a90a0','#4a4454'][i]})),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(-90,250,1.4,{...CH15,mx:.4,my:lp(.7,.1,k),cejas:lp(1,-.2,k),boca:lp(-.7,1.7,k),manoD:q>.7?[150,-190]:[60,-150]});if(q>.02)gatib(lp(420,170,q),250-30*Math.abs(Math.sin(q*9)),1.25,{t,co:'#e8a05a',dir:-1,mx:.4,my:-.4,cejas:-.3,boca:1.7,amor:q>.8?1:0,a:.95});if(q>.75)corazon(40,-330,1.0*ss(.75,1,q)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{corazon(0,-60,2.7);gatib(0,190,1.35,{t,mx:0,my:0,cejas:-.3,boca:1.7})}},
  kante:{K:'#5a9aff',mov:'desliza',gy:1450,h:560,sinloma:1,mundo:(t,n)=>estad13(t,{n:Math.max(n,.8)}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-150,-290,300,580,10,'#fffaf0','#a89878',10);for(let i=0;i<11;i++)T(`M-150,${-240+i*48} h${i%2?46:80}`,'#3a3450',8);G(0,-20,-.06,1,()=>{RR(-225,-72,450,144,14,'#c8283e');plan18('MUY PEQUEÑO',22,58,'#fff')})},
    testigos:(t,z)=>gente15(t,z,[MAMK,{...KANN},{ro:'#6a9a7a',pelo:'#5a3a26'}]),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(0,250,lp(1.0,1.6,k),{...CH15,mx:.1,my:lp(.6,-.4,k),cejas:lp(1,-.3,k),boca:lp(-.7,1.9,k),...(q>.5?{manoI:[-120,-400],manoD:[120,-400]}:{manoI:[-60,-150],manoD:[60,-150]})});pelota(lp(200,230,q),lp(200,190,q)-60*Math.abs(Math.sin(t*5))*q,56,t*4);if(q>.5)for(let i=0;i<18;i++){const v=(t*.5+az(i,1))%1;RR(-330+az(i,2)*660,-520+760*v,14,20,3,['#5a9aff','#ffffff','#ffd34f'][i%3])}},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>copa17(0,190,2.3,.08*Math.sin(t*3))}
};
