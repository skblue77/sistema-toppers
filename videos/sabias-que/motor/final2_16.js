// final2_16.js: lo propio del final de cada video de la tanda 16 (ver final2.js)
const arriba11=z=>z?{manoI:[-104,-420],manoD:[104,-420]}:{};
const sube12=(z,t,i,h=24)=>z?h*Math.abs(Math.sin(t*8+i)):0;
const roca13=(tx,co='#6a6480',px=84)=>{F('M-250,190 L-280,-20 L-170,-200 L40,-240 L220,-150 L280,40 L220,190Z',co);F('M-170,-200 L40,-240 L-20,-90 L-150,-70Z',mz(co,'#ffffff',.22));F('M280,40 L220,190 L-250,190 L-60,80Z',mz(co,'#000000',.22));tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.05+px*.35,px,'#fffaf0'))};
const CH15={ro:'#3f78c4',ro2:'#2f5fa4'};   // el muchacho de siempre
const gente15=(t,z,Q,y=1410)=>{for(const[i,x,s]of[[0,610,.86],[1,790,.94],[2,965,.86]])chibi(x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...arriba11(z)})};
const tres15=(t,z,s,f,h=30,y=1440)=>{for(const[i,x,q]of[[0,600,.82],[1,790,1],[2,970,.82]])f(x,y-sube12(z,t,i,h),s*q,i,{t,p:i,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:z?-.1:.3})};
const brz15=(z,a=200,b=400)=>z?{mI:[-a,-b],mD:[a,-b]}:{};
const FIN2={
  cuarenta:{K:'#4ac8ff',mov:'vibra',gy:1450,h:620,sinloma:1,mundo:(t,n)=>labo15(t,{n:Math.max(n,.75),me:0}),cx:785,cy:880,R:290,
    cosa:t=>{RR(-230,-270,460,540,24,'#fffaf0','#c8283e',16);texto('39',0,20,230,'#c8283e');texto('FALLOS',0,130,92,'#3a3450')},
    testigos:(t,z)=>tres15(t,z,.5,(x,y,s,i,o)=>lata(x,y,s,{...o,co:['#e8584a','#2a5ac8','#3a9a5a'][i],num:['38','39','40'][i],...brz15(z,190,360)}))},
  gaga:{K:'#ff4ac8',mov:'gira',gy:1450,h:600,sinloma:1,mundo:(t,n)=>tarima(t,{n:1,col:'#ff8ad0'}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-280,-220,560,420,26,'#f0f2fa');RR(-280,-220,560,80,26,'#4a68b0');RR(-280,-180,560,40,0,'#4a68b0');texto('NUNCA SERÁS',0,-14,62,'#c8283e');texto('FAMOSA',0,100,104,'#c8283e')},
    testigos:(t,z)=>gente15(t,z,[{ro:'#4a6ab0',pelo:'#8a5a2a'},{ella:1,ro:'#e0902a',pelo:'#c8963a'},{ro:'#5a9a6a',pelo:'#2a1c1e'}])},
  nivel:{K:'#ff4a3a',mov:'salta',gy:1450,h:600,sinloma:1,mundo:(t,n)=>kioto15(t,{n:Math.max(n,.8)}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['YA ES','TARDE'],'#5a5478',104),
    testigos:(t,z)=>tres15(t,z,.56,(x,y,s,i,o)=>carti(x,y,s,{...o,q:i+1,...brz15(z,190,360)}))},
  maripo:{K:'#ffb02a',mov:'vuela',gy:1450,h:600,sinloma:1,mundo:(t,n)=>selva13(t,{n:Math.max(n,.75)}),cx:748,cy:890,R:290,
    cosa:t=>{F('M0,-280 C60,-160 200,-40 200,90 C200,210 100,270 0,270 C-100,270 -200,210 -200,90 C-200,-40 -60,-160 0,-280Z','#4a9ae0');F('M-120,60 C-130,140 -80,200 -20,214 C-60,170 -90,120 -120,60Z','rgba(255,255,255,.5)');texto('LA PENA',0,120,84,'#fff')},
    testigos:(t,z)=>tres15(t,z,.5,(x,y,s,i,o)=>mari(x,y,s,{...o,v:z?14:6,co:['#5ab0e8','#ff8a2a','#e86ab0'][i],c2:['#c8ecff','#ffd34f','#ffd0e8'][i]}))},
  descal:{K:'#4aff6a',mov:'desliza',gy:1450,h:600,sinloma:1,mundo:(t,n)=>roma15(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>{G(0,-60,-.12,2.4,()=>zapa15(0,0,1,0,'#c84a5a'));RR(-280,90,560,120,16,'#2a2440','#fff',10);texto('TE FALTA ALGO',0,169,54,'#fff')},
    testigos:(t,z)=>gente15(t,z,[CORRE('#e8a02a','#5a3a2a','4'),CORRE('#3a6ac8','#2a1c1e','26'),CORRE('#c84a8a','#8a5a2a','8')])},
  consuelo:{K:'#5ac8ff',mov:'quieto',gy:1450,h:620,sinloma:1,mundo:(t,n)=>selva13(t,{n:Math.max(n,.75)}),cx:785,cy:880,R:290,
    cosa:t=>{G(0,0,0,1,()=>{for(const[a_,b,r]of[[-170,20,130],[0,-70,170],[170,10,135],[70,90,130],[-80,90,130]])O(a_,b,r,r*.86,'#3a3a5a');texto('EL MIEDO',0,50,108,'#fff')})},
    testigos:(t,z)=>tres15(t,z,.56,(x,y,s,i,o)=>elef(x,y,s,{...o,co:['#a8b4cc','#8fa0c0','#7c8cb0'][i],tro:z?1:0})),
    meta:(t,k)=>{const q=ss(.25,.75,k);chibi(lp(560,170,q),240,1.35,{...AMI,dir:-1,mx:.5,my:0,cejas:.2,boca:1.4,paso:t*8,anda:q<1?1:0,a:q,manoD:q>.9?[130,-250]:undefined});chibi(-60,240,1.4,{...CH15,mx:.2,my:lp(.6,-.1,k),cejas:lp(1,-.1,k),boca:lp(-.7,1.7,k),ab:lp(.7,1,k)});if(k>.65)corazon(40,-450,1.0*ss(.65,.95,k)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{elef(-150,240,.72,{t,mx:.4,cejas:.2,boca:1.4,tro:1});elef(150,240,.72,{t,p:1,dir:-1,co:'#a8b4cc',mx:.4,cejas:.2,boca:1.4,tro:1})}},
  otono:{K:'#ffc82a',mov:'gira',gy:1450,h:600,sinloma:1,mundo:(t,n)=>{oton15(t,{f:1,n:Math.max(n,.6)});hojs15(t,10)},cx:785,cy:880,R:290,
    cosa:t=>{G(0,250,0,1.25,()=>{F(hojP,'#3a8a3a');T('M0,-24 L0,-396','#2a6a34',11);for(let i=0;i<4;i++)for(const e of[-1,1])T(`M0,${-80-i*70} L${e*(118-i*20)},${-126-i*72}`,'#2a6a34',7)});RR(-260,-40,520,120,16,'#fffaf0');texto('EL QUÉ DIRÁN',0,42,68,'#2a5a30')},
    testigos:(t,z)=>tres15(t,z,.54,(x,y,s,i,o)=>hojit(x,y,s,{...o,co:['#e8702a','#ffb82a','#d8482a'][i],...brz15(z,200,340)})),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(0,240,1.5,{ro:mz('#8a8a98','#ffb82a',q),ro2:mz('#6c6c7c','#d8901a',q),pant:mz('#5a5a6a','#7a4a2a',q),mx:-.1,my:lp(.6,-.2,k),cejas:lp(1,-.4,k),boca:lp(-.7,1.9,k),...(k>.6?{manoI:[-125,-395],manoD:[125,-395]}:{manoI:[-60,-150],manoD:[60,-150]})});for(let i=0;i<10;i++){const A=i/10*TAU+t*.8,d=330*q;G(d*Math.cos(A),-120+d*1.25*Math.sin(A),A*2,.13*q+.001,()=>F(hojP,i%2?'#ffb82a':'#e8702a'))}},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>hojit(0,240,1.1,{t,mx:0,boca:1.7,mI:[-210,-330],mD:[210,-330]})},
  beeth:{K:'#ff4a5a',mov:'vibra',gy:1450,h:600,sinloma:1,mundo:(t,n)=>teatro15(t,{n:Math.max(n,.4)}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['EL','SILENCIO'],'#4a4a78',98),
    testigos:(t,z)=>gente15(t,z,[GALA[1],GALA[0],GALA[3]]),
    meta:(t,k)=>{const q=ss(.3,.7,k);for(let i=0;i<4;i++){const x=-300+i*200;chibi(x,190,.95*q+.001,{...[AMI,NINA,ABU,{ella:1,ro:'#a85a7a',pelo:'#8a7a84'}][i],mx:0,my:.1,cejas:-.2,boca:1.8,manoI:[-14+22*Math.sin(t*15+i),-280],manoD:[14-22*Math.sin(t*15+i),-280]})}chibi(0,270,1.45,{...CH15,mx:-.1,my:lp(.6,-.1,k),cejas:lp(1,.3,k),boca:lp(-.7,1.9,k)})},my_:1180,mx_:750,ap:[-60,-60],nE:.05,
    simb:t=>{for(const[i,x,y]of[[0,-190,-60],[1,0,-150],[2,190,-60]])nota12(x,y+20*Math.sin(t*4+i),2.6,['#fff','#ffd95a','#ffb0c0'][i],.12*Math.sin(t*3+i))}},
  redmon:{K:'#4a9aff',mov:'salta',gy:1450,h:620,sinloma:1,mundo:(t,n)=>pista15(t,{n:Math.max(n,.75)}),cx:785,cy:890,R:290,
    cosa:t=>{roca13(['YA NO','PUEDES'],'#5a4a6a',108)},
    testigos:(t,z)=>gente15(t,z,[CORRE('#e8a02a','#5a3a2a','2'),REDM,CORRE('#3a8a5a','#2a1c1e','3')]),
    meta:(t,k)=>{const q=ss(.2,.7,k);chibi(lp(520,130,q),240,1.45,{...ABU,dir:-1,mx:.4,my:.1,cejas:.1,boca:1.5,paso:t*8,anda:q<1?1:0,a:q,manoD:q>.9?[130,-240]:undefined});chibi(-80,240,1.4,{...CH15,mx:.2,my:lp(.6,-.1,k),cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k)});if(k>.65)corazon(30,-470,1.0*ss(.65,.95,k)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{chibi(-70,240,1.15,{...REDM,mx:.3,cejas:-.1,boca:1.5,manoD:[120,-262]});chibi(90,240,1.2,{...JIM,dir:-1,mx:.3,cejas:-.1,boca:1.5,manoD:[110,-190]})}},
  magico:{K:'#ffe02a',mov:'salta',gy:1450,h:600,sinloma:1,mundo:(t,n)=>cadiz15(t,{n:Math.max(n,.8)}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-230,-270,460,540,24,'#fffaf0','#2a5ac8',16);texto('CONTRATO',0,-170,72,'#2a3a6a');texto('TE FALTA',0,-10,88,'#c8283e');texto('AMBICIÓN',0,90,84,'#c8283e');T('M-150,170 L150,170 M-150,220 L70,220','#c8c0d0',14)},
    testigos:(t,z)=>gente15(t,z,[{ro:'#ffd62a',pelo:'#5a3a2a'},{ella:1,ro:'#2a5ac8',pelo:'#8a5a2a'},{ro:'#ffd62a',pelo:'#2a1c1e'}]),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(-60,240,1.5,{...CH15,mx:-.1,my:lp(.5,-.2,k),cejas:lp(1,-.3,k),boca:lp(-.5,1.9,k),...(k>.6?{manoI:[-125,-395],manoD:[125,-395]}:{manoI:[-60,-150],manoD:[60,-150]})});pelota(230,lp(-700,190,q)-(q>=1?80*Math.abs(Math.sin(t*6)):0),70,t*4)},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>pelota(0,40,190,t*1.6)}
};
