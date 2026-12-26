// final2_17.js: lo propio del final de cada video de la tanda 17 (ver final2.js)
const arriba11=z=>z?{manoI:[-104,-420],manoD:[104,-420]}:{};
const sube12=(z,t,i,h=24)=>z?h*Math.abs(Math.sin(t*8+i)):0;
const roca13=(tx,co='#6a6480',px=84)=>{F('M-250,190 L-280,-20 L-170,-200 L40,-240 L220,-150 L280,40 L220,190Z',co);F('M-170,-200 L40,-240 L-20,-90 L-150,-70Z',mz(co,'#ffffff',.22));F('M280,40 L220,190 L-250,190 L-60,80Z',mz(co,'#000000',.22));tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.05+px*.35,px,'#fffaf0'))};
const CH15={ro:'#3f78c4',ro2:'#2f5fa4'};   // el muchacho de siempre
const gente15=(t,z,Q,y=1410)=>{for(const[i,x,s]of[[0,610,.86],[1,790,.94],[2,965,.86]])chibi(x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...arriba11(z)})};
const tres15=(t,z,s,f,h=30,y=1440)=>{for(const[i,x,q]of[[0,600,.82],[1,790,1],[2,970,.82]])f(x,y-sube12(z,t,i,h),s*q,i,{t,p:i,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:z?-.1:.3})};
const brz15=(z,a=200,b=400)=>z?{mI:[-a,-b],mD:[a,-b]}:{};
const FIN2={
  feo:{K:'#5ad8ff',mov:'vuela',gy:1450,h:560,sinloma:1,mundo:(t,n)=>hondo16(t,{n:1}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-280,-230,560,430,26,'#fffaf0','#c8a03a',18);texto('EL MÁS',0,-50,112,'#c8283e');texto('FEO',0,110,170,'#c8283e')},
    testigos:(t,z)=>tres15(t,z,.62,(x,y,s,i,o)=>blobi(x,y,s,{...o,co:['#a8788e','#c48a7a','#8a7ab0'][i],...brz15(z,220,330)}))},
  moai:{K:'#ffa03a',mov:'vibra',gy:1450,h:600,sinloma:1,mundo:(t,n)=>pasc16(t,{n:Math.max(n,.85),y:1420}),cx:785,cy:890,R:290,
    cosa:t=>{G(0,0,.05*Math.sin(t*3),1,()=>{O(0,0,250,270,'#ffe0a8');O(0,40,250,230,'rgba(200,120,40,.12)');for(const e of[-1,1])T(`M${e*88-46},-60 q46,-52 92,0`,'#3a2a44',20);T('M-120,50 q120,120 240,0','#3a2a44',22);RR(-250,150,500,104,14,'#c8283e');texto('TODO BIEN',0,224,72,'#fff')})},
    testigos:(t,z)=>tres15(t,z,.52,(x,y,s,i,o)=>moa(x,y,s,{...o,p:i,co:['#a8a08c','#9aa0b4','#b89a8a'][i],...brz15(z,190,360)}))},
  venus:{K:'#ffd03a',mov:'gira',gy:1450,h:580,sinloma:1,mundo:(t,n)=>espa16(t,1),cx:785,cy:890,R:290,
    cosa:t=>{calen16(0,30,1.75,'HOY','',{co:'#4a4a7a'});texto('MAL',0,90,130,'#2a2440',{w:900});texto('DÍA',0,215,130,'#2a2440',{w:900})},
    testigos:(t,z)=>tres15(t,z,.5,(x,y,s,i,o)=>vens(x,y,s,{...o,co:['#5aa8e8','#e8704a','#c8a0e8'][i],...brz15(z,220,330)}))},
  dueno:{K:'#7aff5a',mov:'quieto',gy:1450,h:640,sinloma:1,mundo:(t,n)=>parque14(t,{n:Math.max(n,.8)}),cx:785,cy:880,R:290,
    cosa:t=>{RR(-250,-270,500,540,20,'#fffaf0','#8a6a4a',14);texto('PERMISO',0,-140,92,'#3a3450');T('M-180,-60 L180,-60 M-180,0 L180,0 M-180,60 L60,60','#c8c0d0',14);G(20,140,-.16,1,()=>{RR(-190,-66,380,116,14,'rgba(200,40,62,.12)','#c8283e',12);texto('NEGADO',0,24,82,'#c8283e')})},
    testigos:(t,z)=>tres15(t,z,.46,(x,y,s,i,o)=>roblo(x,y,s,{...o,co:['#8ac05a','#3a9a6a','#c8b04a'][i],...brz15(z,170,330)}))},
  guerra:{K:'#ff5a9a',mov:'salta',gy:1450,h:620,sinloma:1,mundo:(t,n)=>parque14(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['EL','ORGULLO'],'#5a4a6a',100),
    testigos:(t,z)=>gente15(t,z,[SOLD16('#c8303e'),{ro:'#3f78c4',pelo:'#2b1b2c'},SOLD16('#2a5ac8')])},
  monta:{K:'#ff8a2a',mov:'desliza',gy:1450,h:600,sinloma:1,mundo:(t,n)=>quebr16(t,{n:Math.max(n,.8),ab:1}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['NO','SE PUEDE'],'#8a5a4a',98),
    testigos:(t,z)=>gente15(t,z,VILLA),
    meta:(t,k)=>{const q=ss(.25,.8,k);for(const e of[-1,1])F(`M${e*lp(4,170,q)},260 L${e*lp(4,120,q)},-180 L${e*lp(170,330,q)},-60 L${e*430},260Z`,e<0?'#8a5a4a':'#7a4c40');if(q>0)luz(0,60,320*q,'255,226,150',.8*q);chibi(0,260,1.15,{...CH15,mx:0,my:lp(.6,-.2,k),cejas:lp(1,-.3,k),boca:lp(-.7,1.8,k),...(k>.6?{manoI:[-125,-395],manoD:[125,-395]}:{manoI:[-60,-150],manoD:[60,-150]})})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>marti16(0,190,2.0,.25*Math.sin(t*4))},
  cobre:{K:'#4affc0',mov:'quieto',gy:1410,h:640,sinloma:1,mundo:(t,n)=>bahia16(t,{n:Math.max(n,.85)}),cx:785,cy:870,R:290,
    cosa:t=>{G(0,40,-.08,1,()=>{RR(-190,-200,380,430,34,'#c8ccdc');RR(-190,-200,110,430,[34,0,0,34],'rgba(255,255,255,.4)');O(0,-200,190,46,'#e8485a');T('M-180,-190 C-160,-380 160,-380 180,-190','#8a8ea8',14);RR(-170,-50,340,150,14,'#fffaf0');texto('PINTURA',0,48,72,'#c8283e')})},
    testigos:(t,z)=>tres15(t,z,.5,(x,y,s,i,o)=>libe(x,y,s,{...o,ver:[0,.5,1][i],...(z?{mI:[-150,-400]}:{})})),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(0,240,1.5,{ro:mz('#d8804a','#5ab898',q),ro2:mz('#b0602e','#3f8c70',q),mx:-.1,my:lp(.6,-.2,k),cejas:lp(1,-.4,k),boca:lp(-.7,1.6,k),...(k>.6?{manoI:[-104,-150],manoD:[104,-150]}:{manoI:[-60,-150],manoD:[60,-150]})});if(q>.4)G(0,-70,0,1,()=>{c.beginPath();c.arc(0,0,lp(250,300,q),0,TAU);T2(`rgba(120,255,210,${.7*q})`,12);c.fillStyle=`rgba(120,255,210,${.12*q})`;c.fill()})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>G(0,90,0,1,()=>{F('M0,-230 C70,-180 140,-170 190,-170 C190,40 110,150 0,210 C-110,150 -190,40 -190,-170 C-140,-170 -70,-180 0,-230Z','#5ab898');F('M0,-230 C70,-180 140,-170 190,-170 C190,40 110,150 0,210Z','rgba(10,60,50,.2)');corazon(0,-20,1.2)})},
  collins:{K:'#6aa8ff',mov:'vuela',gy:1450,h:600,sinloma:1,mundo:(t,n)=>{espa16(t,2);esfe16(540,2360,1000)},cx:785,cy:890,R:290,
    cosa:t=>{RR(-270,-230,540,430,16,'#fffaf0');RR(-240,-200,480,320,8,'#8ac8e8');c.save();c.beginPath();c.rect(-240,-200,480,320);c.clip();for(const[i,x]of[[0,-140],[1,0],[2,140]])chibi(x,190,.62,{...[FAM16[0],FAM16[1],FAM16[2]][i],boca:1.6});c.restore();texto('¿Y EL QUE FALTA?',0,178,48,'#c8283e',{w:900})},
    testigos:(t,z)=>gente15(t,z,[ASTR16('#8a6a3a'),CASA16,ASTR16('#4a3020')]),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(lp(-150,-110,q),240,1.25,{...CASA16,mx:.4,my:lp(.4,-.1,k),cejas:lp(.7,-.1,k),boca:lp(-.3,1.7,k)});chibi(lp(520,110,q),240,1.35,{...CH15,dir:-1,mx:.5,my:0,cejas:.1,boca:1.7,paso:t*8,anda:q<1?1:0,a:q,manoD:q>.9?[130,-240]:undefined});if(k>.65)corazon(0,-440,1.0*ss(.65,.95,k)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>apolo16(0,30,1.5,.12*Math.sin(t*2),t)},
  pando:{K:'#ffc83a',mov:'gira',gy:1450,h:650,sinloma:1,mundo:(t,n)=>alame16(t,{n:Math.max(n,.7),f:2}),cx:785,cy:880,R:290,
    cosa:t=>{for(let j=0;j<4;j++)for(let i=0;i<4;i++)RR(-270+i*138-(j%2)*46,-230+j*118,128,108,8,(i+j)%2?'#a85a4a':'#b86a54');RR(-270,-60,540,120,14,'#fffaf0');texto('LA DISTANCIA',0,22,68,'#c8283e',{w:900})},
    testigos:(t,z)=>tres15(t,z,.44,(x,y,s,i,o)=>alam(x,y,s,{...o,co:['#ffd84a','#ff9a3a','#e8c03a'][i],...brz15(z,150,330)})),
    meta:(t,k)=>{const q=ss(.2,.8,k);for(let i=0;i<4;i++)chibi(-255+i*170,170,1.0,{...FAM16[i],mx:i<2?.4*(1-2*q)*(i?-1:-1)+.1:.4*q-.1,my:lp(.5,-.1,k),cejas:lp(.9,-.1,k),boca:lp(-.5,1.8,k)});raices16([-255,-85,85,255],180,0,330,q,'#c88a4a',q,t)},my_:1150,mx_:750,ap:[-60,-60],nE:.05,
    simb:t=>alam(0,300,1.0,{t,mx:0,boca:1.7,mI:[-150,-300],mD:[150,-300]})},
  cheque:{K:'#4aff8a',mov:'salta',gy:1450,h:520,sinloma:1,mundo:(t,n)=>tarima(t,{n:1,col:'#8affb0'}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['YA','OLVÍDALO'],'#4a5a6a',96),
    testigos:(t,z)=>gente15(t,z,[{ro:'#e0902a',pelo:'#8a5a2a'},JIMC,{ella:1,ro:'#8a5ac8',pelo:'#2a1c1e'}]),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(-70,240,1.45,{...CH15,mx:.2,my:lp(.6,-.3,k),cejas:lp(1,-.3,k),boca:lp(-.7,1.8,k),manoD:[lp(70,130,q),lp(-150,-330,q)]});G(150,lp(120,-300,q),.08*Math.sin(t*4),lp(.5,1,q),()=>{RR(-90,-110,180,220,12,'#3a6ac8');RR(-90,-110,30,220,[12,0,0,12],'#2a4a94');texto('MI SUEÑO',14,10,32,'#fff',{w:900})});if(q>.7)brillos(150,-300,180,170,9,t,.9)},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>cheq(0,240,1.0,{t,mx:0,boca:1.7,mI:[-250,-330],mD:[250,-330]})}
};
