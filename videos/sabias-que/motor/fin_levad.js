// fin_levad.js: el final propio de LA QUE LEVANTA EL PAN: la panaderia de noche con el horno encendido; revienta el letrero ACABARTE POR ALGUIEN y ahora crece ella
FIN2.levad={K:'#ffb02e',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{pana_(t,{n:Math.max(n,.8),s:2,y:1450});lejos(.8,()=>{G(170,1455,0,.62,()=>horno(0,0,1,t,()=>{}))});luz(170,1300,420,'255,140,60',.5);RR(-W,1450,W*3,900,0,'#4a2a30');RR(-W,1450,W*3,18,0,'#7a4a40')},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-16,120,32,230,8,'#5a3418');RR(-280,-180,560,330,30,'#6a3a24');RR(-256,-156,512,282,22,'#8a5230');texto('ACABARTE',0,-40,86,'#fff4dc');texto('POR ALGUIEN',0,70,72,'#ffc85a')}),
  testigos:(t,z)=>testP(t,z,[ELA,PANA,ABUP]),
  meta:(t,k)=>{const q=sal(ss(.15,.8,k));gal(0,300,lp(.8,1.6,q),{t,...YA,mx:-.3,my:lp(.4,-.2,k),cejas:lp(1,-.3,k),boca:lp(-.7,1.8,k),mI:[-130,lp(-180,-340,q)],mD:[130,lp(-180,-340,q)]});if(k>.6)brillos(0,-160,320,340,12,t,1,3,1.8)},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,150,.03*Math.sin(t*3),1,()=>masaP(0,0,.95,1,t,{b:.6,cara:h=>{mirada(0,-h*.52,56,44,{mx:0,my:-.1,ab:1,cejas:-.2,piel:'#f7e3b8',t});boquita(0,-h*.52+76,30,1.6,'#4a1c14',9)}}))};
