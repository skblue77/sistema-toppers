// final2_15.js: lo propio del final de cada video de la tanda 15 (ver final2.js)
const arriba11=z=>z?{manoI:[-104,-420],manoD:[104,-420]}:{};
const sube12=(z,t,i,h=24)=>z?h*Math.abs(Math.sin(t*8+i)):0;
const roca13=(tx,co='#6a6480',px=84)=>{F('M-250,190 L-280,-20 L-170,-200 L40,-240 L220,-150 L280,40 L220,190Z',co);F('M-170,-200 L40,-240 L-20,-90 L-150,-70Z',mz(co,'#ffffff',.22));F('M280,40 L220,190 L-250,190 L-60,80Z',mz(co,'#000000',.22));tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.05+px*.35,px,'#fffaf0'))};
const CH15={ro:'#3f78c4',ro2:'#2f5fa4'};   // el muchacho de siempre
const gente15=(t,z,Q,y=1410)=>{for(const[i,x,s]of[[0,610,.86],[1,790,.94],[2,965,.86]])chibi(x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...arriba11(z)})};
// tres parecidos al personaje: f dibuja uno en (x,y) con su escala, su numero y si ya celebra
const tres15=(t,z,s,f,h=30,y=1440)=>{for(const[i,x,q]of[[0,600,.82],[1,790,1],[2,970,.82]])f(x,y-sube12(z,t,i,h),s*q,i,{t,p:i,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:z?-.1:.3})};
const brz15=(z,a=200,b=400)=>z?{mI:[-a,-b],mD:[a,-b]}:{};
const FIN2={
  osopo:{K:'#4affb0',mov:'desliza',gy:1450,h:600,sinloma:1,mundo:(t,n)=>artico14(t,{n:Math.max(n,.8)}),cx:785,cy:890,R:290,
    cosa:t=>{roca13(['«ESTOY','BIEN»'],'#5a9ac8',92);T('M-170,-200 L-90,-60 L-150,40 M220,-150 L130,-20 L180,90','rgba(255,255,255,.6)',7)},
    testigos:(t,z)=>tres15(t,z,.56,(x,y,s,i,o)=>osop(x,y,s,{...o,...(z?{mI:[-150,-400],mD:[150,-400]}:{})}))},
  urraca:{K:'#4a8aff',mov:'vuela',gy:1450,h:580,sinloma:1,mundo:(t,n)=>parque14(t,{n:Math.max(n,.75)}),cx:748,cy:890,R:290,
    cosa:t=>tabla(['LADRONA'],'#5a4a6a',90),
    testigos:(t,z)=>tres15(t,z,.56,(x,y,s,i,o)=>urra(x,y,s,{...o,al:z?.8:0}))},
  tubo:{K:'#ff2a4a',mov:'salta',gy:1450,h:520,sinloma:1,mundo:(t,n)=>{fondo([[0,mz('#ff7a6a','#241638',n)],[1,mz('#ffe0c8','#7a3458',n)]]);if(n>.4)estrellas(60,5,t,900,n);piso(mz('#c8605a','#34183c',n),1420)},cx:785,cy:880,R:290,
    cosa:t=>{RR(-60,190,120,70,6,'#c8c0b0');RR(-130,250,260,26,10,'#b8b0a0');RR(-280,-220,560,420,26,'#e4dcc8');RR(-248,-190,496,356,12,'#2a2440');texto('0',0,50,230,'#ff5a6a');texto('VIDEOS',0,130,64,'#fff')},
    testigos:(t,z)=>tres15(t,z,.6,(x,y,s,i,o)=>tubi(x,y,s,{...o,co:['#ff8a3a','#e8283c','#c83a8a'][i],...brz15(z,210,380)}))},
  cebolla:{K:'#d06aff',mov:'gira',gy:1450,h:540,sinloma:1,mundo:(t,n)=>cocina14(t,{n:Math.max(n,.75)}),cx:785,cy:890,R:290,
    cosa:t=>{G(0,0,0,1,()=>{F('M-90,110 L-150,220 L10,120Z','#fffaf0');RR(-280,-170,560,300,60,'#fffaf0');texto('¡DÉJAME',0,-30,92,'#c8283e');texto('EN PAZ!',0,72,92,'#c8283e')})},
    testigos:(t,z)=>tres15(t,z,.56,(x,y,s,i,o)=>cebo(x,y,s,{...o,co:['#d8a04a','#b05a9a','#e8dcc8'][i],cur:1,...brz15(z,200,400)}))},
  eiffel:{K:'#ffd42a',mov:'quieto',gy:1450,h:640,sinloma:1,mundo:(t,n)=>paris14(t,{n:Math.max(n,.8)}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-16,60,32,300,6,'#8a5a34');RR(-250,-200,500,310,18,'#e0902a','#fff',14);texto('YA NO',0,-66,104,'#fff');texto('SIRVE',0,56,112,'#fff')},
    testigos:(t,z)=>tres15(t,z,.44,(x,y,s,i,o)=>eiff(x,y,s,{...o,co:['#a8a0b8','#b8804a','#d8b060'][i],ant:z?1:0,...brz15(z,200,440)}))},
  pluton:{K:'#ff7ac8',mov:'vuela',gy:1450,h:520,sinloma:1,mundo:(t,n)=>hondo14(t,1),cx:748,cy:890,R:290,
    cosa:t=>tabla(['YA NO','CUENTAS'],'#4a4a7a',80),
    testigos:(t,z)=>{for(const[i,j,x,s]of[[0,2,590,1.15],[1,5,775,1.0],[2,7,975,1.1]])planC(j,x,1290-sube12(z,t,i,34),s,t,{mx:-.4,my:-.6,boca:z?1.8:.2,cejas:z?-.2:.3})},
    meta:(t,k)=>{const q=ss(.3,.75,k);chibi(0,240,1.5,{...CH15,mx:-.2,my:lp(.6,-.1,k),cejas:lp(1,-.3,k),boca:lp(-.8,1.8,k),...(k>.6?{manoI:[-120,-400],manoD:[120,-400]}:{}),deco:()=>{if(q>0)G(0,214,0,.55*q*(1+.08*Math.sin(t*8)),()=>corazon(0,0,1.25))}})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>plut(0,240,1.15,{t,mx:0,boca:1.7,cor:1,mI:[-230,-330],mD:[230,-330]})},
  bonsai:{K:'#5aff5a',mov:'salta',gy:1450,h:600,sinloma:1,mundo:(t,n)=>parque14(t,{n:Math.max(n,.7)}),cx:785,cy:870,R:290,
    cosa:t=>{F('M-220,-120 L220,-120 L175,230 L-175,230Z','#c8643a');RR(-250,-170,500,74,14,'#d8784a');texto('QUÉDATE',0,20,72,'#fff4dc');texto('AHÍ',0,120,96,'#fff4dc')},
    testigos:(t,z)=>tres15(t,z,.56,(x,y,s,i,o)=>bons(x,y,s,{...o,co:['#e86a8a','#4fae5a','#e8a03a'][i],...brz15(z,200,360)})),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(0,240,lp(1.05,1.65,q),{...CH15,mx:-.2,my:lp(.4,-.2,k),cejas:lp(1,-.4,k),boca:lp(-.7,1.9,k),...(k>.6?{manoI:[-130,-390],manoD:[130,-390]}:{manoI:[-60,-180],manoD:[60,-180]})});if(q<1)for(const e of[-1,1])G(e*320*q,240+240*q*q,e*q*1.4,1,()=>{c.save();c.beginPath();c.rect(e<0?-260:0,-260,260,300);c.clip();F('M-190,-200 L190,-200 L150,0 L-150,0Z','#c8643a');RR(-212,-226,424,46,12,'#d8784a');c.restore()},{a:1-ss(.75,1,q)})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>bons(0,250,.98,{t,mx:0,boca:1.7,gr:.35,mI:[-200,-360],mD:[200,-360]})},
  chopin:{K:'#ff4a6a',mov:'gira',gy:1450,h:600,sinloma:1,mundo:(t,n)=>{fondo([[0,mz('#f8b080','#1c1c4a',n)],[1,mz('#fff0d0','#a85a6a',n)]]);if(n>.4)estrellas(60,4,t,850,n);loma(1250,26,3,mz('#a8b870','#3a3a5e',n));casa6(110,1330,.8,mz('#e8d0a8','#6a5a7a',n),mz('#a8503a','#4a2a4a',n),{luzv:1});loma(1410,14,6,mz('#c8a868','#4a3a5a',n))},cx:785,cy:890,R:290,
    cosa:t=>{T('M-70,-170 L-70,-250 L70,-250 L70,-170','#4a3a34',26);RR(-260,-180,520,400,40,'#8a5a34');RR(-260,-60,520,34,0,'#6a4024');for(const e of[-1,1])RR(e*180-22,-180,44,400,6,'#6a4024');texto('LEJOS',0,110,112,'#ffe8c0')},
    testigos:(t,z)=>tres15(t,z,.5,(x,y,s,i,o)=>corz(x,y,s,{...o,co:['#ff7a9a','#e8324a','#ff9a4a'][i],...brz15(z,200,400)})),
    meta:(t,k)=>{const q=ss(.2,.75,k);for(const[e,o]of[[-1,{ella:1,ro:'#a85a7a',pelo:'#b8b0c4'}],[1,ABU]])chibi(e*lp(560,170,q),240,1.3,{...o,dir:-e,mx:.5,my:0,cejas:lp(.6,-.2,k),boca:1.5,paso:t*8,anda:q<1?1:0,a:q});chibi(0,250,1.5,{...CH15,mx:-.1,my:lp(.6,-.1,k),cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k),ab:lp(1,.3,ss(.7,1,k))});if(k>.6)corazon(0,-520,1.1*ss(.6,.95,k)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:740,ap:[-60,-60],nE:.05,
    simb:t=>corz(0,240,1.1,{t,mx:0,boca:1.7,mI:[-210,-330],mD:[210,-330]})},
  sheeran:{K:'#ff8a1a',mov:'vibra',gy:1450,h:600,sinloma:1,mundo:(t,n)=>tarima(t,{n:1}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['ME DA','PENA'],'#5a4a78',110),
    testigos:(t,z)=>gente15(t,z,[NINA,SHEEN,AMI]),
    meta:(t,k)=>{const q=ss(.35,.7,k);chibi(0,240,1.5,{...CH15,mx:-.1,my:lp(.5,-.2,k),cejas:lp(1,-.4,k),boca:lp(-.5,1.9,k),ab:lp(.5,1,q),manoI:[lp(-46,-125,q),lp(-318,-395,q)],manoD:[lp(46,125,q),lp(-318,-395,q)]});for(let i=0;i<6;i++){const w=(t*.5+i/6)%1;nota12(-260+i*104,-120-330*w,.9*q*Math.sin(Math.PI*w)+.001,['#fff','#ffd95a','#8ae0ff'][i%3],.2*Math.sin(i))}},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>guita(0,60,1.35,.2*Math.sin(t*3))},
  modric:{K:'#ff3a3a',mov:'salta',gy:1450,h:600,sinloma:1,mundo:(t,n)=>cancha14(t,{n:Math.max(n,.75)}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-230,-270,460,540,24,'#fffaf0','#c8283e',16);texto('MUY',0,-90,120,'#3a3450');texto('DÉBIL',0,40,116,'#c8283e');T('M-150,130 L150,130 M-150,190 L70,190','#c8c0d0',16)},
    testigos:(t,z)=>gente15(t,z,[{ro:'#4a7ac0',pelo:'#5a3a2a'},MODRN,{ella:1,ro:'#e0902a',pelo:'#3a2430'}]),
    meta:(t,k)=>{const q=ss(.25,.8,k);llamaM(0,280,lp(.01,3.4,q),t,q);chibi(0,240,lp(1.1,1.5,q),{...CH15,mx:-.1,my:lp(.5,-.2,k),cejas:lp(1,-.6,k),boca:lp(-.7,1.8,k),...(k>.6?{manoI:[-125,-395],manoD:[125,-395]}:{manoI:[-60,-150],manoD:[60,-150]})})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>oro(0,60,1.9,t)}
};
