// final2_19.js: lo propio del final de cada video de la tanda 19 (ver final2.js)
const arriba11=z=>z?{manoI:[-104,-420],manoD:[104,-420]}:{};
const sube12=(z,t,i,h=24)=>z?h*Math.abs(Math.sin(t*8+i)):0;
const roca13=(tx,co='#6a6480',px=84)=>{F('M-250,190 L-280,-20 L-170,-200 L40,-240 L220,-150 L280,40 L220,190Z',co);F('M-170,-200 L40,-240 L-20,-90 L-150,-70Z',mz(co,'#ffffff',.22));F('M280,40 L220,190 L-250,190 L-60,80Z',mz(co,'#000000',.22));tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.05+px*.35,px,'#fffaf0'))};
const CH15={ro:'#3f78c4',ro2:'#2f5fa4'};   // el muchacho de siempre
const gente15=(t,z,Q,y=1410)=>{for(const[i,x,s]of[[0,610,.86],[1,790,.94],[2,965,.86]])chibi(x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...arriba11(z)})};
const tres15=(t,z,s,f,h=30,y=1440)=>{for(const[i,x,q]of[[0,600,.82],[1,790,1],[2,970,.82]])f(x,y-sube12(z,t,i,h),s*q,i,{t,p:i,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:z?-.1:.3})};
const brz15=(z,a=200,b=400)=>z?{mI:[-a,-b],mD:[a,-b]}:{};
const plan18=(tx,y,px,co='#3a3450')=>texto(tx,0,y,px,co,{w:900});
const sobre19=(tx,co='#c8283e')=>{RR(-290,-190,580,380,18,'#fffaf0','#d8c8b0',8);F('M-284,-182 L0,40 L284,-182Z','#efe2cc');T('M-284,-182 L0,40 L284,-182','#d8c8b0',8);O(0,20,62,62,co);T('M-24,20 L-4,42 L30,-4','#fff',12);RR(-250,96,500,84,12,co);texto(tx,0,160,62,'#fff',{w:900})};
const FIN2={
  tibur:{K:'#5affc8',mov:'vuela',gy:1450,h:520,sinloma:1,mundo:(t,n)=>antig18(t,{n:Math.max(n,.85)}),cx:785,cy:880,R:290,
    cosa:t=>roca13(['YA','NO PUEDO'],'#4a6a7a',98),
    testigos:(t,z)=>tres15(t,z,.6,(x,y,s,i,o)=>tibaz(x,y-20,s,{...o,co:['#6a9ad0','#4a86c8','#8a86c8'][i],...brz15(z,240,260)}))},
  lagri:{K:'#7ad0ff',mov:'gira',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{fondo([[0,'#0a0828'],[1,'#2a3478']]);estrellas(150,5,t,1950,1);O(200,1720,560,560,'#2a78c8');O(60,1560,220,120,'#4aa86a',-.3);O(380,1700,180,110,'#4aa86a',.3);luz(200,1720,820,'120,190,255',.3)},cx:785,cy:880,R:290,
    cosa:t=>{G(0,0,-.04,1,()=>{RR(-280,-170,560,300,44,'#fffaf0');F('M-120,120 L-160,210 L-20,120Z','#fffaf0');plan18('ESTOY',-40,120,'#3a4a8a');plan18('BIEN',80,120,'#3a4a8a')})},
    testigos:(t,z)=>gente15(t,z,[{ella:1,ro:'#e8785a',pelo:'#4a2c22'},{...CH15},{ro:'#5a9a6a',pelo:'#8a5a2a'}])},
  pato:{K:'#ffd84a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>lago18(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['NADIE','LO VE'],'#6a5a8a',108),
    testigos:(t,z)=>tres15(t,z,.62,(x,y,s,i,o)=>pati18(x,y,s,{...o,co:['#8a5a3a','#ffc83a','#4a7ac8'][i],...brz15(z,200,300)}))},
  satur:{K:'#ffb46a',mov:'gira',gy:1450,h:560,sinloma:1,mundo:(t,n)=>saturn18(t),cx:785,cy:880,R:290,
    cosa:t=>{RR(-250,-260,500,520,26,'#c8d8ea');RR(-222,-232,444,464,16,'#8ab0d8');F('M-222,60 L60,-232 L140,-232 L-222,140Z','rgba(255,255,255,.35)');T('M-10,-232 L30,-90 L-60,20 L20,120 L-20,232','#f4f8ff',8);T('M30,-90 L170,-30 L222,-60','#f4f8ff',7);plan18('SIN ESO',-20,96,'#2a2456');plan18('NO VALES',84,82,'#c8283e')},
    testigos:(t,z)=>tres15(t,z,.56,(x,y,s,i,o)=>satu(x,y,s,{...o,an:i==1?1:0,co:['#e8785a','#e8c878','#6ab8d8'][i],...brz15(z,240,330)}))},
  bruno:{K:'#ff4aa0',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>aviario18(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-270,-220,540,440,20,'#3a3450');RR(-250,-200,500,400,14,'#fffaf0');RR(-250,-200,500,120,[14,14,0,0],'#c8283e');texto('AVISO',0,-116,84,'#fff',{w:900});plan18('NO TIENES',10,84);plan18('NADA',136,120,'#c8283e')},
    testigos:(t,z)=>gente15(t,z,[PAPB,{...BRUN},{ella:1,piel:'#c8885a',ro:'#8a6ac8',pelo:'#1c1418'}])},
  dimari:{K:'#6ac8ff',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>final18(t,{n:Math.max(n,.8)}),cx:785,cy:890,R:290,
    cosa:t=>sobre19('NO JUEGAS'),
    testigos:(t,z)=>gente15(t,z,[MAMC,{...DIMN},PAPC]),
    meta:(t,k)=>{const q=ss(.25,.8,k);chibi(0,240,1.5,{...DIMA,deco:RAYA18,mx:.1,my:lp(.6,-.4,k),cejas:lp(1,-.2,k),boca:lp(-.8,1.8,k),...(q>.5?{manoI:[-60,-420],manoD:[60,-420]}:{manoI:[-60,-150],manoD:[60,-150]})});if(q>.3)copa17(0,lp(-330,-420,q),1.3*ss(.3,.7,q)+.001,.06*Math.sin(t*4));if(q>.5)for(let i=0;i<18;i++){const v=(t*.5+az(i,1))%1;RR(-330+az(i,2)*660,-520+760*v,14,20,3,['#6ac8ff','#ffffff','#ffd34f'][i%3])}},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>copa17(0,190,2.3,.08*Math.sin(t*3))},
  princip:{K:'#ffd86a',mov:'desliza',gy:1450,h:560,sinloma:1,mundo:(t,n)=>guerra18(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['EL','OLVIDO'],'#3a5a8a',120),
    testigos:(t,z)=>gente15(t,z,[{...CONS},{ro:'#ffd34f',ro2:'#dcae24',pelo:'#c88a3a'},PESC]),
    meta:(t,k)=>{const q=ss(.25,.8,k);G(0,-60,0,1,()=>{pulse18(0,-430,lp(.9,1.15,q),{t,L:q>.4?['ANTOINE','(CONSUELO)']:['A · · · · · E']});if(q<1){c.globalAlpha*=1-q;for(let i=0;i<16;i++)O(-190+az(i,1)*380,-470+az(i,2)*100,24,16,'#5a6a5a');c.globalAlpha/=Math.max(.001,1-q)}});for(const e of[-1,1])chibi(lp(260,120,q)*e,240,1.15,{...(e<0?ANTO:CONS),dir:-e,mx:.6,my:lp(.2,0,k),cejas:lp(.7,-.1,k),boca:lp(-.6,1.6,k),manoD:q>.8?[118,-210]:undefined});if(q>.8)corazon(0,-60,.8*ss(.8,1,q)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{pulse18(0,20,1.5,{t,L:['ANTOINE','(CONSUELO)']});corazon(0,-190,.9)}},
  caida:{K:'#6affe8',mov:'vuela',gy:1450,h:520,sinloma:1,mundo:(t,n)=>mar12(t,{n:Math.max(n,.85)}),cx:785,cy:880,R:290,
    cosa:t=>roca13(['SE FUE','PARA SIEMPRE'],'#3a4a7a',64),
    testigos:(t,z)=>{tres15(t,z,.95,(x,y,s,i,o)=>i==1?tibaz(x,y-20,.55,{...o,...brz15(z,240,260)}):cang18(x,y,s,{t,p:i,come:z,co:i?'#ffb03a':'#e8584a'}))},
    meta:(t,k)=>{const q=ss(.2,.85,k);if(q>0){luz(0,-160,460,'200,255,240',.6*q);G(0,190,0,1,()=>chibi(0,0,2.0,{...ABUE,mx:0,my:.5,cejas:-.1,boca:1.6,manoI:[-104,-150],manoD:[104,-150]}),{a:.7*q})}chibi(0,250,1.35,{...CH15,mx:0,my:lp(.8,-.2,k),cejas:lp(1,-.2,k),boca:lp(-.8,1.6,k)});if(q>.7)corazon(200,-330,.9*ss(.7,1,q)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{balli(-10,120,1.15,{t,mx:.3,cejas:-.2,boca:1.8,cho:1});corazon(20,-330,.8)}},
  wisdom:{K:'#ff8ab8',mov:'vuela',gy:1450,h:560,sinloma:1,mundo:(t,n)=>isla18(t,{n:Math.max(n,.85)}),cx:785,cy:890,R:290,
    cosa:t=>G(0,0,-.05,1,()=>{corazon(0,-10,3.3,'#6a5a88');T('M10,-150 L-40,-60 L40,10 L-20,90 L0,170','#2a2048',12);RR(-250,-60,500,110,14,'#c8283e');texto('SE ACABÓ',0,22,84,'#fff',{w:900})}),
    testigos:(t,z)=>tres15(t,z,.6,(x,y,s,i,o)=>albi(x,y,s,{...o,al:['#6a5040','#3e3a52','#5a6a7a'][i],...brz15(z,240,330)})),
    meta:(t,k)=>{const q=ss(.25,.8,k);albi(lp(0,-125,q),240,1.15,{t,anillo:1,mx:.5,my:lp(.5,0,k),cejas:lp(1,-.2,k),boca:lp(-.7,1.7,k),amor:q>.8?1:0});if(q>.02)albi(lp(420,135,q),240,1.15,{t,p:1,al:'#6a5040',co:'#fff8e8',dir:-1,mx:.5,cejas:-.2,boca:1.7,amor:q>.8?1:0});if(q>.75)corazon(5,-330,1.0*ss(.75,1,q)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{corazon(0,-60,2.6);albi(0,190,.72,{t,anillo:1,mx:0,cejas:-.2,boca:1.8,vu:1})}},
  ginkgo:{K:'#8aff5a',mov:'quieto',gy:1370,h:640,sinloma:1,mundo:(t,n)=>hirosh18(t,{n:Math.max(n,.85)}),cx:785,cy:880,R:290,
    cosa:t=>roca13(['AQUÍ NO','CRECE NADA'],'#5a4a5a',72),
    testigos:(t,z)=>tres15(t,z,.5,(x,y,s,i,o)=>ginki(x,y,s,{...o,co:['#e8783a','#f2c22e','#8ac84a'][i],...brz15(z,230,360)})),
    meta:(t,k)=>{const q=ss(.2,.85,k);ginki(-90,240,1.05,{t,q:lp(1,0,q),ho:0,br:q,mx:.3,my:lp(.6,-.3,k),cejas:lp(1,-.2,k),boca:lp(-.8,1.8,k),...(q>.7?{mI:[-200,-330],mD:[200,-330]}:{})});chibi(210,250,1.05,{...CH15,dir:-1,mx:.3,my:-.4,cejas:lp(.8,-.3,k),boca:lp(-.5,1.8,k),...(q>.7?{manoI:[-104,-420],manoD:[104,-420]}:{})})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>{G(0,170,.06*Math.sin(t*2),7.4,()=>hojag18('#a8f06a'))}}
};
