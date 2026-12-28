// fin_hawk.js: el final propio de LA FIESTA SIN INVITADOS: el salon de noche; revienta YA VA A LLEGAR y la fiesta empieza con los que si llegan
FIN2.hawk={K:'#ff5a8a',mov:'vuela',gy:1450,h:560,sinloma:1,mundo:(t,n)=>salP(t,{n:Math.max(n,.9)}),cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-290,-190,580,360,40,'#2a2a5a');RR(-264,-164,528,308,28,'#3a7ac8');texto('YA VA A',0,-30,104,'#ffffff');texto('LLEGAR',0,92,120,'#ffe27a')}),
  testigos:(t,z)=>testP(t,z,[PANA,ELA,ABO]),
  meta:(t,k)=>{const q=sal(ss(.2,.7,k));for(const e of[-1,1])gal(e*lp(480,230,q),290,1.12,{t,p:e+1,...(e<0?EL_:YA),deco:GFIE(e<0?'#3a8ad0':'#e8386a'),mx:-e*.6,my:0,cejas:-.2,boca:1.7,mI:[-100,-340],mD:[100,-340]});gal(0,300,1.45,{t,...TUH,deco:k>.5?GFIE('#ffb03a','#e8386a'):undefined,mx:0,my:-.05,cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k),mI:q>.7?[-100,-350]:undefined,mD:q>.7?[100,-350]:undefined});if(k>.5)brillos(0,-160,320,300,10,t,1,3,1.7)},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>corazon(0,10,3.4))};
