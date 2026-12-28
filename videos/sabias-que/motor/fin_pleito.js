// fin_pleito.js: el final propio de EL PLEITO QUE SE ACABA ANTES DE ANO NUEVO: la plaza de noche; revienta NO PASA NADA y por fin se abrazan
FIN2.pleito={K:'#ff4a3a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{andP(t,{n:Math.max(n,.9),g:0});lejos(.6,()=>fiesta(t,{n:3,sd:5,y0:300,y1:600,R:170,y9:1200}))},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-290,-190,580,360,40,'#2a2a5a');RR(-264,-164,528,308,28,'#2a7a8a');texto('NO PASA',0,-30,104,'#ffffff');texto('NADA',0,92,128,'#ffe27a')}),
  testigos:(t,z)=>testP(t,z,[AN1,JUEZ,AN3]),
  meta:(t,k)=>{const q=sal(ss(.25,.75,k)),h=q>.85;if(h)abrazo(0,300,1.4,TUP_,ESP_,t);else{gal(lp(-250,-100,q),300,1.4,{t,...TUP_,mx:.7,my:0,cejas:lp(1,.1,k),boca:lp(-.7,1.2,k),paso:t*8,anda:q>0?1:0,mD:[120,lp(-150,-220,q)]});gal(lp(250,100,q),300,1.35,{t,p:2,...ESP_,mx:-.7,my:0,cejas:lp(1,.1,k),boca:lp(-.7,1.2,k),paso:t*8,anda:q>0?1:0,mI:[-120,lp(-150,-220,q)]})}if(k>.6){corazon(0,-380,1.1+.1*Math.sin(t*6));brillos(0,-160,320,300,10,t,1,3,1.7)}},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>corazon(0,10,3.4))};
