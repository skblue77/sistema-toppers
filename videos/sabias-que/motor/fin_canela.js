// fin_canela.js: el final propio de LA LLUVIA DE CANELA: el puerto danes de noche; revienta SE TE VA EL TREN y los amigos lo abrazan
FIN2.canela={K:'#ff9a3a',mov:'gira',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{danP(t,{n:Math.max(n,.9)});for(let i=0;i<26;i++){const u=(t*.12+az(i,1))%1;O(az(i,2)*1200-60+30*Math.sin(t+i),1900*u,5,5,'rgba(232,150,80,.75)')}},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-16,120,32,230,8,'#4a3a5a');RR(-290,-190,580,330,34,'#2a2a5a');RR(-266,-166,532,282,24,'#c8385a');texto('SE TE VA',0,-46,96,'#ffffff');texto('EL TREN',0,66,110,'#ffe27a')}),
  testigos:(t,z)=>testP(t,z,[AM2,AM1,AM3]),
  meta:(t,k)=>{const q=ss(.2,.7,k);for(const e of[-1,1])gal(e*lp(470,190,q),290,1.2,{t,p:e+1,...(e<0?AM1:AM2),mx:-e*.6,my:0,cejas:-.2,boca:1.7,[e<0?'mD':'mI']:[-e*130,-220],[e<0?'mI':'mD']:[e*100,-340]});gal(0,300,1.5,{t,...canQ(TUN,.7),mx:0,my:-.05,cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k)});if(k>.6){corazon(0,-400,1+.1*Math.sin(t*6));brillos(0,-160,320,300,10,t,1,3,1.7)}},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>corazon(0,10,3.4))};
