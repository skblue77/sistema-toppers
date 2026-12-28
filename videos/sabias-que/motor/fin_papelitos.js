// fin_papelitos.js: el final propio de LOS DESEOS QUE CAEN DEL CIELO: Nueva York a medianoche; revienta EL MISMO DESEO y ahora el papel dice YO
FIN2.papelitos={K:'#ffd24a',mov:'vuela',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{nyP(t);papelU(t,16,3,220)},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-290,-190,580,360,40,'#2a2a5a');RR(-264,-164,528,308,28,'#8a3ab0');texto('EL MISMO',0,-30,92,'#ffffff');texto('DESEO',0,90,124,'#ffe27a')}),
  testigos:(t,z)=>testP(t,z,[PANA,ELA,ABO]),
  meta:(t,k)=>{const q=ss(.3,.7,k);gal(0,300,1.5,{t,...TUW,mx:0,my:lp(.2,-.1,k),cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k),mI:[-90,lp(-190,-440,q)],mD:[90,lp(-190,-440,q)]});papP(0,lp(20,-440,q),lp(.8,1.05,q),.05*Math.sin(t*3),{f:()=>{if(q<.5){texto('tú',-24,20,60,'#5a2a5a');G(50,6,0,.45,()=>corazon(0,0,1))}else texto('YO',0,24,92,'#c8385a')}});if(k>.6)brillos(0,-160,320,300,10,t,1,3,1.7)},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>corazon(0,10,3.4))};
