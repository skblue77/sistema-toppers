// fin_faroles.js: el final propio de EL PUEBLO DE UNA SOLA PERSONA: el farol en la calle vacia; revienta el letrero SOSTENERLO SOLA y vuelve la gente
FIN2.faroles={K:'#ffcf2e',mov:'vibra',gy:1450,h:600,sinloma:1,mundo:(t,n)=>{puebP(t,{n:Math.max(n,.92),on:[1,1,1],viv:1,y:1330})},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-16,120,32,230,8,'#5a3418');RR(-280,-180,560,330,30,'#3a2a5a');RR(-256,-156,512,282,22,'#5a4a8a');texto('SOSTENER',0,-40,86,'#fff4dc');texto('POR LOS DOS',0,70,72,'#ffc85a')}),
  testigos:(t,z)=>testP(t,z,[YO,EDA,ELA]),
  meta:(t,k)=>{const q=sal(ss(.1,.7,k));gal(0,300,1.3,{t,...YA,mx:0,my:lp(.5,-.2,k),cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k),mI:[-130,lp(-190,-330,q)],mD:[130,lp(-190,-330,q)]});if(q>0){gal(lp(-520,-210,q),310,1.05,{t,...ELA,mx:.5,my:-.1,boca:1.6,cejas:-.2});gal(lp(520,210,q),310,1.05,{t,...ABUP,mx:-.5,my:-.1,boca:1.6,cejas:-.2})}if(k>.6)brillos(0,-160,320,320,10,t,1,3,1.7)},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>{corazon(0,10,3.4)})};
