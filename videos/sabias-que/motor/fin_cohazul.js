// fin_cohazul.js: el final propio de EL COHETE MAS DIFICIL: el pueblo de noche; revienta TODO DE GOLPE y queda una llama azul entre los dos
FIN2.cohazul={K:'#4aa0ff',mov:'vuela',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{nocP(t);for(let i=0;i<4;i++){const u=(t*.45+i/4)%1,q=Math.floor(t*.45+i/4)+i*3;florC(140+az(q,2)*800,380+az(q,3)*420,170,u,q%2?'#3a8cff':'#9ad8ff',{a:.55,br:.5})}},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-290,-190,580,360,40,'#2a2a5a');RR(-264,-164,528,308,28,'#d8482a');texto('TODO',0,-30,130,'#ffffff');texto('DE GOLPE',0,90,96,'#ffe27a')}),
  testigos:(t,z)=>testP(t,z,[ABO,MAES,NIN]),
  meta:(t,k)=>{const q=sal(ss(.2,.75,k));gal(lp(-240,-170,q),300,1.35,{t,...TUA,mx:.6,my:0,cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k),mD:[110,-190]});gal(lp(260,170,q),300,1.3,{t,p:2,...ESA,mx:lp(.6,-.6,q),my:0,cejas:lp(1,-.2,k),boca:lp(-.5,1.7,k),mI:[-110,-190]});llamC(0,60,.72*q,t,'#2f8cff');if(k>.6){corazon(0,-330,1+.1*Math.sin(t*6));brillos(0,-160,320,300,10,t,1,3,1.7)}},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>corazon(0,10,3.4))};
