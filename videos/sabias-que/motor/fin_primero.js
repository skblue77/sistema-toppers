// fin_primero.js: el final propio de EL PRIMERO QUE ENTRA: Escocia nevada a medianoche; revienta LOS DE SIEMPRE y llega quien si trae las manos llenas
FIN2.primero={K:'#ffc83a',mov:'gira',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{edinP(t,{n:1});nevP(t,34,4)},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-290,-190,580,360,40,'#2a2a5a');RR(-264,-164,528,308,28,'#6a3a9a');texto('LA MISMA',0,-30,96,'#ffffff');texto('DE SIEMPRE',0,84,84,'#ffe27a')}),
  testigos:(t,z)=>testP(t,z,[ABUP,TUR,NIN]),
  meta:(t,k)=>{const q=sal(ss(.2,.75,k));gal(-210,300,1.35,{t,...TUR,mx:.6,my:0,cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k),mI:q>.7?[-100,-340]:undefined});gal(lp(560,190,q),300,1.35,{t,p:2,...NUE,mx:-.6,my:0,cejas:-.2,boca:1.6,paso:t*8,anda:q<1?1:0,mI:[-110,-200],mD:[70,-200]});bolsP(lp(515,145,q),110,.85,.05*Math.sin(t*3));if(k>.6){corazon(-20,-330,1+.1*Math.sin(t*6));brillos(0,-160,320,300,10,t,1,3,1.7)}},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>corazon(0,10,3.4))};
