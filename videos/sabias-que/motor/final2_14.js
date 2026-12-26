// final2_14.js: lo propio del final de cada video de la tanda 14 (ver final2.js)
const arriba11=z=>z?{manoI:[-104,-420],manoD:[104,-420]}:{};
const sube12=(z,t,i,h=24)=>z?h*Math.abs(Math.sin(t*8+i)):0;
const roca13=(tx,co='#6a6480',px=84)=>{F('M-250,190 L-280,-20 L-170,-200 L40,-240 L220,-150 L280,40 L220,190Z',co);F('M-170,-200 L40,-240 L-20,-90 L-150,-70Z',mz(co,'#ffffff',.22));F('M280,40 L220,190 L-250,190 L-60,80Z',mz(co,'#000000',.22));tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.05+px*.35,px,'#fffaf0'))};
const CH14={ro:'#3f78c4',ro2:'#2f5fa4'};   // el muchacho de siempre
const G5=[{ella:1,ro:'#c9425e',ro2:'#a02e48',pelo:'#5a2a3a'},{ro:'#4a9a6a',ro2:'#36784f',pelo:'#8a5a2a'}];
const gente14=(t,z,Q,y=1410)=>{for(const[i,x,s]of[[0,610,.86],[1,790,.94],[2,965,.86]])chibi(x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...arriba11(z)})};
const FIN2={
  bosque:{K:'#6aff3a',mov:'salta',gy:1440,h:580,sinloma:1,mundo:(t,n)=>selva13(t,{n}),cx:785,cy:890,R:290,
    cosa:t=>roca13(['MUY','POQUITO'],'#b98a4c',86),
    testigos:(t,z)=>{for(const[i,x,s,q]of[[0,600,.42,'#a8b4d0'],[1,790,.54,'#8fa0c0'],[2,970,.42,'#b8a8c8']])elef(x,1440-sube12(z,t,i,30),s,{t,p:i,co:q,mx:-.4,my:-.6,boca:z?1.8:.3,cejas:.2,tro:z?1:.2})}},
  king:{K:'#ff3a2a',mov:'gira',gy:1440,h:540,sinloma:1,mundo:(t,n)=>cuarto13(t,{n}),cx:785,cy:890,R:290,
    cosa:t=>{cesto13(0,270,1.85,4);letrero('BASURA',0,70,-.05,1.5,0,'#c8283e')},
    testigos:(t,z)=>gente14(t,z,[ESPOSA,ESCRI,G5[1]])},
  penal:{K:'#3aa0ff',mov:'vuela',gy:1450,h:540,sinloma:1,mundo:(t,n)=>estad13(t,{n}),cx:785,cy:890,R:290,
    cosa:t=>{RR(-230,-290,460,580,8,'#f4ecd8');RR(-200,-262,400,8,0,'#3a3450');texto('EL DIARIO',0,-196,60,'#3a3450');RR(-200,-172,400,8,0,'#3a3450');texto('FALLÓ',0,-40,124,'#c8283e');for(let i=0;i<5;i++){RR(-200,20+i*50,180,16,4,'#b8ae9a');RR(20,20+i*50,i==4?110:180,16,4,'#b8ae9a')}},
    testigos:(t,z)=>gente14(t,z,[{ro:'#2a64d0',ro2:'#1e4aa0',pelo:'#6a3a1a'},{ella:1,ro:'#2a64d0',ro2:'#1e4aa0',pelo:'#3a2418'},{ro:'#2a64d0',ro2:'#1e4aa0',pelo:'#c8963a'}])},
  rayo:{K:'#ffe62a',mov:'vibra',gy:1450,h:600,sinloma:1,mundo:(t,n)=>{torme(t,{n:n*.7,ll:1,fl:.35*Math.max(0,Math.sin(t*5)*Math.sin(t*13))});loma(1440,14,3,'#2e3a50')},cx:748,cy:890,R:290,
    cosa:t=>nube9(['ESTA VEZ','VA EN SERIO'],'#4a5278','#ffffff',70),
    testigos:(t,z)=>{for(const[i,x,s,q]of[[0,605,.5,'#8ae0ff'],[1,790,.62,'#ffd62a'],[2,970,.5,'#ff9ad0']])rayi(x,1440-sube12(z,t,i,34),s,{t,p:i,co:q,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:.2,...(z?{mI:[-200,-400],mD:[200,-400]}:{})})}},
  tardi:{K:'#c04aff',mov:'desliza',gy:1440,h:540,sinloma:1,mundo:(t,n)=>{espac(t);O(540,1490,900,110,'#5c5688');O(540,1476,880,96,'#7a74a8');for(const[a,b,r]of[[140,1450,60],[430,1500,44],[860,1470,70],[1010,1520,36]])O(a,b,r,r*.36,'#635d92')},cx:785,cy:890,R:290,
    cosa:t=>roca13(['RÍNDETE'],'#6a4a5a',104),
    testigos:(t,z)=>{for(const[i,x,s,q]of[[0,600,.52,'#8ad0c8'],[1,790,.64,'#c89ad8'],[2,970,.52,'#f0b088']])tard(x,1440-sube12(z,t,i,30),s,{t,p:i,co:q,bol:z?0:.5,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:.2})}},
  muelle:{K:'#ffa02a',mov:'desliza',gy:1450,h:600,sinloma:1,mundo:(t,n)=>muell(t,{n,y:1640}),cx:785,cy:890,R:290,
    cosa:t=>{for(let i=0;i<5;i++){c.save();c.beginPath();c.ellipse(0,-330+i*44,i%2?11:20,27,0,0,TAU);T2('#b8bccc',11);c.restore()}T('M0,-110 L0,230','#7a7e98',44);T('M-120,-60 L120,-60','#7a7e98',36);c.save();c.beginPath();c.arc(0,40,200,.12*Math.PI,.88*Math.PI);T2('#7a7e98',46);c.restore();for(const e of[-1,1])F(`M${e*232},60 L${e*140},130 L${e*226},190Z`,'#7a7e98');letrero('ESPERAR',0,40,-.05,1.45,0,'#c8283e')},
    testigos:(t,z)=>{for(const[i,x,s,q]of[[0,600,.44,'#3a9ac8'],[1,790,.56,'#e8a83a'],[2,970,.44,'#5cb87a']])barq(x,1450-sube12(z,t,i,28),s,{t,p:i,co:q,mx:-.4,my:-.6,boca:z?1.8:0,cejas:z?-.1:.7})},
    meta:(t,k)=>{const h=ss(0,.7,k);chibi(0,240,1.5,{ella:1,ro:'#3a78c8',ro2:'#2a5aa0',pelo:'#5a2a3a',sent:h<.45?1:0,mx:-.2,my:lp(.6,-.2,k),cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k),...(k>.6?{manoI:[-120,-400],manoD:[120,-400]}:{manoI:[-60,-170],manoD:[60,-170]})});if(k<.6)G(0,240-190*1.5,0,1-k*.8,()=>{RR(-46,-80,92,160,16,'#14102e');RR(-38,-70,76,140,8,'#cfe0ff');corazon(0,0,.45)},{a:1-k*1.6});if(k>.6)for(let i=0;i<5;i++)corazon(-220+i*110,-500-50*(i%2)-30*Math.sin(t*3+i),.35*(k-.6)*2.5)},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>barq(0,230,1.05,{t,mx:0,boca:1.7})},
  cartero:{K:'#2affd0',mov:'quieto',gy:1450,h:620,sinloma:1,mundo:(t,n)=>{calleF(t,{n});palac(540,1330,.62,1)},cx:785,cy:890,R:290,
    cosa:t=>roca13(['LO QUE TE','HIZO CAER'],'#8a7462',74),
    testigos:(t,z)=>gente14(t,z,[G5[0],CARTEROV,G5[1]]),
    meta:(t,k)=>{const n=Math.floor(k*9.99);for(let i=0;i<n;i++)pied13([-170,0,170,-90,90,-170,170,-40,50][i],[270,280,270,170,170,190,190,90,90][i],1.0,i*.13);const y=lp(250,10,ss(.2,1,k));chibi(0,y,1.25,{...CH14,mx:-.2,my:lp(.6,-.2,k),cejas:lp(1,-.3,k),boca:lp(-.8,1.8,k),sent:k<.3?1:0,...(k>.6?{manoI:[-120,-400],manoD:[120,-400]}:{})})},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>palac(0,250,.62,1)},
  burro:{K:'#ff4ab0',mov:'salta',gy:1440,h:620,sinloma:1,mundo:(t,n)=>granja13(t,{n}),cx:748,cy:890,R:290,
    cosa:t=>tabla(['ERES MUY','DIFÍCIL'],'#6a4a34',84),
    testigos:(t,z)=>{for(const[i,x,s,q]of[[0,600,.46,'#b0a4b8'],[1,790,.56,'#8a7f94'],[2,970,.46,'#c0a890']])burr(x,1440-sube12(z,t,i,32),s,{t,p:i,co:q,mx:-.4,my:-.6,boca:z?1.8:0,cejas:z?-.1:.7,ore:z?0:.8})},
    meta:(t,k)=>{chibi(0,240,1.5,{...CH14,mx:-.2,my:lp(.3,-.1,k),cejas:lp(1,-.2,k),boca:lp(-.6,1.8,k),...(k>.6?{manoI:[-190,-300],manoD:[190,-300]}:{manoI:[30,-200],manoD:[-30,-180]})});if(k<.98)for(const e of[-1,1])G(e*(120+280*k),40,e*k*1.2,1-.3*k,()=>{for(let i=0;i<4;i++)RR(e<0?-20-i*0:-100,-210+i*110,120,96,8,i%2?'#8a7f94':'#a098ac')},{a:1-k*k});if(k>.4)corazon(0,-60,1.2*ss(.4,.9,k)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>burr(0,250,1.0,{t,mx:0,boca:1.7})},
  culpa:{K:'#ffd040',mov:'gira',gy:1450,h:600,sinloma:1,mundo:(t,n)=>sala14(t,{n}),cx:785,cy:890,R:290,
    cosa:t=>{[[-110,-210,'perdón',-.1],[110,-130,'perdón',.08],[-100,-40,'fue mi culpa',.05],[90,60,'perdón',-.07],[-90,140,'perdóname',.06],[110,230,'perdón',-.05]].forEach(([a,b,s,r])=>globoT(a,b,s,1,{px:58,cola:0,rot:r}))},
    testigos:(t,z)=>{for(const[i,x,s,q,r]of[[0,600,.66,'#e8e4ec','#5a5468'],[1,790,.78,'#d8a060','#a8683a'],[2,970,.66,'#b8a08a','#6a4a34']])can(x,1440-sube12(z,t,i,32),s,{t,cu:q,ca:r,mx:-.4,my:-.6,boca:z?1.6:-.3,cejas:z?-.1:.7,ore:z?0:1,cola:z?8:0})},
    meta:(t,k)=>{chibi(0,240,1.5,{ella:1,ro:'#3a9a7a',ro2:'#2a7a5e',pelo:'#c8963a',mx:-.2,my:lp(.6,-.1,k),cejas:lp(1,-.3,k),boca:lp(-.7,1.7,k),...(k>.6?{manoI:[-120,-400],manoD:[120,-400]}:{manoI:[-60,-150],manoD:[60,-150]})});const z=k>.5;globoT(0,-470,z?'No hice\nnada malo':'Perdón',Math.abs(1-2*Math.min(1,Math.max(0,(k-.3)/.4)))+.001,{px:z?62:76,cola:[-20,110],ct:z?'#2a8a5a':'#3a3450'})},my_:1190,mx_:740,ap:[-60,-60],nE:.05,
    simb:t=>can(0,240,1.2,{t,mx:0,boca:1.7,cola:7})},
  casita:{K:'#ff6a2a',mov:'vuela',gy:1450,h:600,sinloma:1,mundo:(t,n)=>mall13(t,{k:1,n}),cx:770,cy:890,R:290,
    cosa:t=>{RR(-16,60,32,300,6,'#8a5a34');RR(-230,-190,460,300,18,'#c8283e','#fff',14);texto('SE',0,-64,104,'#fff');texto('VENDE',0,58,112,'#fff')},
    testigos:(t,z)=>{for(const[i,x,s,q,r]of[[0,595,.42,'#d8ecf8','#3a78c8'],[1,790,.52,'#fff0d0','#c8503a'],[2,975,.42,'#e0f0d0','#4a9a5a']])casit(x,1440-sube12(z,t,i,32),s,{t,p:i,co:q,te:r,mx:-.4,my:-.6,boca:z?1.8:0,cejas:z?-.1:.7,...(z?{mI:[-230,-330],mD:[230,-330]}:{})})},
    meta:(t,k)=>{chibi(0,240,1.5,{...CH14,mx:-.2,my:-.1,cejas:lp(.6,-.3,k),boca:lp(-.6,1.8,k),...(k>.6?{manoI:[-120,-400],manoD:[120,-400]}:{})});const w=ss(.15,.95,k);if(w<1)G(260*w,240-326*1.5+500*w*w,w*2.4,1.5,()=>{F('M-98,-40 C-100,-120 100,-120 98,-40 C98,40 60,110 0,116 C-60,110 -98,40 -98,-40Z','#e8e4f0');for(const e of[-1,1])F(`M${e*20},-6 q${e*26},-24 ${e*54},0 q${e*-26},16 ${e*-54},0Z`,'#2a2444');T('M-34,58 Q0,82 34,58','#2a2444',9)},{a:1-ss(.7,1,w)});if(k>.5)corazon(0,240-196*1.5,1.1*ss(.5,.9,k)*(1+.08*Math.sin(t*8)))},my_:1180,mx_:770,ap:[-60,-60],nE:.05,
    simb:t=>casit(0,240,1.1,{t,mx:0,boca:1.7,mI:[-230,-330],mD:[230,-330]})}
};
