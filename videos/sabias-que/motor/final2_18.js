// final2_18.js: lo propio del final de cada video de la tanda 18 (ver final2.js)
const arriba11=z=>z?{manoI:[-104,-420],manoD:[104,-420]}:{};
const sube12=(z,t,i,h=24)=>z?h*Math.abs(Math.sin(t*8+i)):0;
const roca13=(tx,co='#6a6480',px=84)=>{F('M-250,190 L-280,-20 L-170,-200 L40,-240 L220,-150 L280,40 L220,190Z',co);F('M-170,-200 L40,-240 L-20,-90 L-150,-70Z',mz(co,'#ffffff',.22));F('M280,40 L220,190 L-250,190 L-60,80Z',mz(co,'#000000',.22));tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.05+px*.35,px,'#fffaf0'))};
const CH15={ro:'#3f78c4',ro2:'#2f5fa4'};   // el muchacho de siempre
const gente15=(t,z,Q,y=1410)=>{for(const[i,x,s]of[[0,610,.86],[1,790,.94],[2,965,.86]])chibi(x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...arriba11(z)})};
const tres15=(t,z,s,f,h=30,y=1440)=>{for(const[i,x,q]of[[0,600,.82],[1,790,1],[2,970,.82]])f(x,y-sube12(z,t,i,h),s*q,i,{t,p:i,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:z?-.1:.3})};
const brz15=(z,a=200,b=400)=>z?{mI:[-a,-b],mD:[a,-b]}:{};
const plan18=(tx,y,px,co='#3a3450')=>texto(tx,0,y,px,co,{w:900});
const FIN2={
  miel:{K:'#ffc02a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>panal17(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>{G(0,0,-.05,1,()=>{RR(-280,-190,560,380,28,'#fffaf0','#c8283e',18);texto('VENCE',0,-20,150,'#c8283e');RR(-220,40,440,100,14,'#c8283e');texto('HOY',0,112,84,'#fff')})},
    testigos:(t,z)=>tres15(t,z,.62,(x,y,s,i,o)=>mielu(x,y,s,{...o,co:['#d8781e','#f2b83e','#b85a1a'][i],gor:['#3a9a6a','#e8485a','#3a6ac8'][i],...brz15(z,210,330)}))},
  everest:{K:'#7ad8ff',mov:'vibra',gy:1450,h:600,sinloma:1,mundo:(t,n)=>himal17(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-16,120,32,180,6,'#8a5a34');G(0,0,.04,1,()=>{RR(-280,-180,560,320,20,'#e0a83a','#fffaf0',14);texto('NO',0,-40,130,'#4a2a1a');texto('AVANZAS',0,90,104,'#4a2a1a')})},
    testigos:(t,z)=>tres15(t,z,.5,(x,y,s,i,o)=>evere(x,y,s,{...o,co:['#8a7ab0','#6a90b8','#9a86a0'][i],...brz15(z,250,360)}))},
  paleta:{K:'#ff5a9a',mov:'gira',gy:1450,h:600,sinloma:1,mundo:(t,n)=>helad17(t,{n:Math.max(n,.85)}),cx:785,cy:880,R:290,
    cosa:t=>{G(0,0,.05,1,()=>{RR(-240,-270,480,540,18,'#fffaf0','#3a6ac8',14);RR(-240,-270,480,120,[18,18,0,0],'#3a6ac8');texto('EL PLAN',0,-182,82,'#fff');for(let i=0;i<4;i++){RR(-190,-104+i*88,48,48,8,'#fff','#3a6ac8',7);T(`M-110,${-80+i*88} h${[270,210,250,180][i]}`,'#c0c4d8',16)}})},
    testigos:(t,z)=>tres15(t,z,.55,(x,y,s,i,o)=>palin(x,y,s,{...o,co:['#5ac88a','#8a6aff','#ffb03a'][i],co2:['#ffe05a','#5ad8ff','#ff5a6a'][i],...brz15(z,190,400)}))},
  arroz:{K:'#ffe9a0',mov:'quieto',gy:1450,h:600,sinloma:1,mundo:(t,n)=>muralla17(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['TE VAS','A CAER'],'#6a5a78',104),
    testigos:(t,z)=>tres15(t,z,.52,(x,y,s,i,o)=>murit(x,y,s,{...o,co:['#a89a8a','#c8a890','#98a0a8'][i],...brz15(z,220,370)}))},
  jordan:{K:'#ff7a2a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>gimna17(t,{n:Math.max(n,.85),ar:0}),cx:785,cy:880,R:290,
    cosa:t=>G(0,0,.05,1,()=>{RR(-240,-280,480,560,16,'#fffaf0','#c8b898',8);O(0,-262,18,18,'#e8384f');texto('EL EQUIPO',0,-176,68,'#c8283e',{w:900});for(let i=0;i<3;i++)T(`M-170,${-110+i*66} h${[320,260,300][i]}`,'#c0b8c8',18);G(0,150,-.1,1,()=>{RR(-190,-72,380,130,14,'rgba(200,40,62,.12)','#c8283e',12);texto('TÚ NO',0,32,100,'#c8283e')})}),
    testigos:(t,z)=>gente15(t,z,[{...JORN,ro:'#e8b03a'},JORD,{ro:'#3f78c4',pelo:'#2b1b2c'}])},
  hedy:{K:'#c07aff',mov:'desliza',gy:1450,h:600,sinloma:1,mundo:(t,n)=>cine17(t,{n:Math.max(n,.75)}),cx:785,cy:890,R:290,
    cosa:t=>{O(0,-10,250,280,'#e8b84a');O(0,-10,222,252,'#bfd8f0');O(-70,-110,60,90,'rgba(255,255,255,.4)',.4);plan18('SOLO',-60,104,'#7a1e4a');plan18('UNA CARA',40,84,'#7a1e4a');plan18('BONITA',130,84,'#7a1e4a')},
    testigos:(t,z)=>gente15(t,z,[{ella:1,ro:'#e0902a',pelo:'#8a5a2a'},HEDYT,{ro:'#3a9a7a',pelo:'#2a1c1e'}]),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(-40,240,1.5,{...CH15,mx:.1,my:lp(.6,-.3,k),cejas:lp(1,-.3,k),boca:lp(-.7,1.7,k),manoD:q>.5?[112,-300]:[60,-150]});if(q>.2)G(-40,lp(-360,-500,q),0,pop(.3,k,.5)*1.25+.001,()=>{luz(0,-40,260,'255,226,130',.9);O(0,-50,70,72,'#ffd34f');RR(-34,14,68,40,8,'#8a8ea8');T('M-26,-40 L-10,-10 L10,-10 L26,-40','#e08a1e',8)});for(const[i,x,y]of[[0,-330,-160],[1,280,-220],[2,300,40]])G(x,y+10*Math.sin(t*3+i),.15*(i-1),q+.001,()=>{RR(-70,-50,140,100,12,'#fffaf0');T(['M-40,10 q20,-40 40,0 t40,0','M-40,20 L-10,-20 L10,10 L40,-24','M-30,-14 h60 M-30,14 h40'][i],['#8a5aff','#e8485a','#3a9a7a'][i],9)})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{for(let i=0;i<3;i++){const R=90+i*100;c.beginPath();c.arc(0,150,R,-Math.PI*.75,-Math.PI*.25);T2('#fff',44)}O(0,150,36,36,'#fff')}},
  zapas:{K:'#5affa0',mov:'salta',gy:1450,h:480,sinloma:1,mundo:(t,n)=>rio17(t,{n:Math.max(n,.8)}),cx:785,cy:880,R:290,
    cosa:t=>tel(0,0,1.3,.05,()=>{c.fillStyle='#e8ecf8';c.fillRect(-120,-220,240,440);RR(-120,-200,240,60,0,'#4a5a9a');texto('Mi hermano',8,-160,24,'#fff',{w:900});RR(-6,-120,96,36,12,'#5a9ae8');texto('Hola…',42,-95,22,'#fff');texto('Visto hace',0,20,34,'#c8283e',{w:900});texto('3 AÑOS',0,74,48,'#c8283e',{w:900})},{luzp:.4}),
    testigos:(t,z)=>tres15(t,z,.46,(x,y,s,i,o)=>zapi(x,y,s,{...o,co:['#e8485a','#3a9a6a','#e0a03a'][i],...(z?{mI:[-240,-330],mD:[270,-300]}:{})})),
    meta:(t,k)=>{const q=ss(.25,.8,k);for(const e of[-1,1])chibi(lp(290,92,q)*e,240,1.4,{...(e<0?DAS1():DAS2()),dir:-e,mx:.6,my:lp(.3,0,k),cejas:lp(.6,-.1,k),boca:lp(-.8,1.6,k),paso:t*8,anda:q>.05&&q<.95?1:0,manoD:q>.8?[118,-210]:undefined});if(q>.8)corazon(0,-430,1.0*ss(.8,1,q)*(1+.08*Math.sin(t*8)));else F('M0,-420 L-30,-300 L20,-240 L-16,-120','rgba(0,0,0,0)')},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{G(-150,60,-.1,.62,()=>zapi(0,120,1,{t,boca:1.7,mx:.4,cara:1}));G(150,60,.1,[-.62,.62],()=>zapi(0,120,1,{t,boca:1.7,mx:.4,cara:1}));corazon(0,-190,.9)}},
  pele:{K:'#ffe02a',mov:'salta',gy:1450,h:580,sinloma:1,mundo:(t,n)=>barrio17(t,{n:Math.max(n,.8)}),cx:785,cy:890,R:290,
    cosa:t=>{G(0,20,0,1.0,()=>{RR(-270,-210,540,400,34,'#a8683a');RR(-240,-180,480,340,22,'#c88a50');O(-120,40,92,92,'#5a3420');for(let i=0;i<5;i++)T(`M${-190},${-10+i*26} h140`,'#8a5a3a',9);RR(10,-140,200,90,12,'#ffe6b0');texto('RADIO',110,-80,46,'#7a3a1a');O(60,60,34,34,'#fff0d0');O(160,60,34,34,'#fff0d0');T('M-180,-210 L-60,-340','#c8c8d4',10);RR(-250,-20,500,110,14,'#c8283e');texto('PERDIMOS',10,58,70,'#fff',{w:900})})},
    testigos:(t,z)=>gente15(t,z,[MAME,PAPE,{...PELN,ro:'#ffd62a',ro2:'#dcae14'}]),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(-120,240,1.5,{...PAPE,mx:.5,my:lp(.5,0,k),cejas:lp(1,-.2,k),boca:lp(-.9,1.8,k),manoI:q>.6?[-108,-390]:undefined});if(k<.55)lagrima(-90,lp(-330,-240,k*1.6),1,1.4);chibi(170,240,1.15,{...PELJ,dir:-1,mx:.4,my:-.3,cejas:-.2,boca:1.7,...(q>.5?{manoI:[-60,-420],manoD:[60,-420]}:{})});if(q>.4)copa17(170,lp(-160,-280,q),1.3*ss(.4,.8,q)+.001,.06*Math.sin(t*4))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>copa17(0,190,2.3,.08*Math.sin(t*3))},
  tres:{K:'#ff6aa0',mov:'vuela',gy:1450,h:560,sinloma:1,mundo:(t,n)=>arrec17(t,{n:Math.max(n,.85)}),cx:785,cy:880,R:290,
    cosa:t=>G(0,0,-.05,1,()=>{RR(-250,-270,500,540,16,'#fff2a8','#e0c04a',8);texto('PENDIENTES',0,-176,70,'#c8283e',{w:900});for(let i=0;i<5;i++){RR(-200,-126+i*74,42,42,6,'#fff','#8a7a3a',6);T(`M-130,${-104+i*74} h${[300,240,320,210,280][i]}`,'#b8a45a',15)}}),
    testigos:(t,z)=>tres15(t,z,.54,(x,y,s,i,o)=>pulpi(x,y,s,{...o,ver:1,co:['#a86ae0','#e8a03a','#4ab0a8'][i],...brz15(z,230,360)})),
    meta:(t,k)=>{const q=ss(.25,.8,k);if(q<.5){chibi(0,240,1.45,{...CH15,mx:0,my:.7,cejas:1,boca:-.7,ab:.5,manoI:[-60,-150],manoD:[60,-150]});for(let i=0;i<3;i++)RR(-150-10*i,-470-i*70,300,60,8,['#e8485a','#3a6ac8','#e0a03a'][i])}else G(30,-130,0,.86,()=>{T('M-330,-140 Q0,220 330,-140','#e8b05a',26);F('M-300,-120 Q0,200 300,-120 Q0,300 -300,-120Z','#e8765a');G(-60,40,-1.25,1,()=>chibi(0,120,1.15,{...CH15,ab:.05,mx:0,my:0,cejas:-.2,boca:1.4,manoI:[-90,-330],manoD:[90,-330]}));corazon(60,-300,1.0*ss(.5,.9,q)*(1+.08*Math.sin(t*6)))})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{corazon(-150,60,1.5);corazon(150,60,1.5);corazon(0,-120,1.9)}},
  groen:{K:'#5affe0',mov:'vuela',gy:1450,h:500,sinloma:1,mundo:(t,n)=>bajohielo17(t,{n:Math.max(n,.8)}),cx:785,cy:880,R:290,
    cosa:t=>{O(0,-10,250,250,'#e8485a');O(0,-10,214,214,'#fffaf0');for(let i=0;i<12;i++)G(0,-10,i*Math.PI/6,1,()=>RR(-6,-200,12,30,4,'#3a3450'));for(const e of[-1,1])O(e*150,-250,62,44,'#e8485a',e*.6);T(`M0,-10 L${120*Math.cos(t*5)},${-10+120*Math.sin(t*5)}`,'#c8283e',12);T('M0,-10 L0,-110','#3a3450',18);RR(-230,40,460,110,14,'#c8283e');texto('VAS TARDE',8,118,64,'#fff',{w:900})},
    testigos:(t,z)=>tres15(t,z,.6,(x,y,s,i,o)=>tibug(x,y-20,s,{...o,vi:i==1?1:0,co:['#6a94a8','#7f8ba6','#8a86b0'][i],...brz15(z,240,260)})),
    meta:(t,k)=>{const q=ss(.2,.85,k);for(let i=0;i<5;i++)RR(-300+i*92,200-i*84,92,100+i*84,[10,10,0,0],mz('#5a5a94','#ffd98a',ss(i/6,i/6+.2,q)));const p=q*4,i=Math.min(3,Math.floor(p)),f=p-i;chibi(-254+(i+ss(0,1,f))*92,200-(i+ss(0,1,f))*84-50*Math.sin(Math.PI*f),1.1,{...CH15,mx:.4,my:-.3,cejas:lp(.8,-.3,k),boca:lp(-.5,1.8,k),...(q>.95?{manoI:[-104,-420],manoD:[104,-420]}:{})});G(150,-136,0,1,()=>{RR(-6,-330,12,330,4,'#e8ecf6');F(`M6,-330 L130,${-286+8*Math.sin(t*5)} L6,-240Z`,'#e8485a')})},my_:1150,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>tibug(0,150,1.3,{t,mx:0,boca:1.7,mI:[-300,-160],mD:[300,-160]})}
};
