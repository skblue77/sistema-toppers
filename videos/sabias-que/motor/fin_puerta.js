// fin_puerta.js: el final propio de LA PUERTA QUE DECIDE TU PAIS: el pueblo de la raya, de noche; revienta CASI ALGO y los dos quedan del mismo lado
FIN2.puerta={K:'#ffb03a',mov:'gira',gy:1450,h:560,sinloma:1,mundo:(t,n)=>fronP(t,{n:Math.max(n,.9)}),cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-280,-190,560,350,36,'#2a2a5a');RR(-256,-166,256,302,24,'#e8803a');RR(0,-166,256,302,24,'#3a80c8');texto('CASI',0,-26,130,'#ffffff');texto('ALGO',0,98,130,'#ffffff')}),
  testigos:(t,z)=>testP(t,z,[ABUP,TUP,ABO]),
  meta:(t,k)=>{const q=sal(ss(.15,.75,k)),L='#ffffff';for(let i=0;i<7;i++)T(`M${lp(0,260,q)},${-330+i*92} v50`,L,12);gal(lp(-190,-130,q),300,1.35,{t,...TUP,mx:.7,my:0,cejas:lp(1,-.2,k),boca:lp(-.6,1.7,k),mD:q>.7?[130,-190]:undefined});gal(lp(200,70,q),300,1.3,{t,p:2,...ESAP,mx:-.7,my:0,cejas:lp(1,-.2,k),boca:lp(-.6,1.7,k)});if(k>.6){corazon(-30,-330,1.1+.1*Math.sin(t*6));brillos(0,-160,320,300,10,t,1,3,1.7)}},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>corazon(0,10,3.4))};
