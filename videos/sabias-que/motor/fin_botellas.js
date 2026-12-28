// fin_botellas.js: el final propio de LA GUERRA DE LAS BOTELLAS: el mar del norte con auroras; revienta el letrero TENER LA RAZON y los dos se abrazan
FIN2.botellas={K:'#3affb0',mov:'desliza',gy:1450,h:520,sinloma:1,mundo:(t,n)=>{artP(t,{n:Math.max(n,.95)});nevar(t,40,3,.8,200);nieveS(1450)},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-16,120,32,230,8,'#5a3418');RR(-280,-180,560,330,30,'#6a2438');RR(-256,-156,512,282,22,'#8a3448');texto('TENER',0,-40,96,'#fff4dc');texto('LA RAZÓN',0,70,92,'#ffc85a')}),
  testigos:(t,z)=>testP(t,z,[CAN(),DIN(),ELA]),
  meta:(t,k)=>{const q=sal(ss(.1,.7,k));gal(lp(-230,-85,q),300,1.3,{t,...YA,mx:lp(-.6,.6,q),my:lp(.3,-.1,k),cejas:lp(-1,-.2,k),boca:lp(-.7,1.7,k),mD:q>.6?[120,-190]:[40,-190],mI:q>.6?undefined:[-40,-190]});gal(lp(240,115,q),300,1.3,{t,...YO,mx:lp(.6,-.6,q),my:lp(.3,-.1,k),cejas:lp(-1,-.2,k),boca:lp(-.7,1.7,k),mI:q>.6?[-120,-190]:[-40,-190],mD:q>.6?undefined:[40,-190]});if(k>.6)brillos(0,-120,300,300,10,t,1,3,1.7)},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>{corazon(0,10,3.4)})};
