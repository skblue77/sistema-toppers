// fin_corea.js: el final propio de EL BEBE QUE CUMPLIO DOS ANOS: Corea de noche con cohetes; revienta NADIE LO VIO y por fin le cantan
FIN2.corea={K:'#ff5a9a',mov:'salta',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{corP(t,{n:Math.max(n,.9)});lejos(.6,()=>fiesta(t,{n:3,sd:5,y0:320,y1:700,R:170,y9:1200}))},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-290,-190,580,360,40,'#2a2a5a');RR(-264,-164,528,308,28,'#5a4ab0');texto('NADIE',0,-30,120,'#ffffff');texto('LO VIO',0,96,120,'#ffd95a')}),
  testigos:(t,z)=>testP(t,z,[KBC,KAC,{...ABUP,pi:'#eec39c'}]),
  meta:(t,k)=>{const q=ss(.2,.7,k);for(const e of[-1,1])gal(e*lp(460,235,q),285,1.05,{t,p:e+1,...(e<0?KAC:EL_),deco:GFIE(e<0?'#3a8ad0':'#e8386a'),mx:-e*.6,my:0,cejas:-.2,boca:1.6,mI:[-100,-340],mD:[100,-340]});gal(0,300,1.45,{t,...TUC,deco:k>.5?GFIE('#ffb03a','#e8386a'):undefined,mx:0,my:-.05,cejas:lp(1,-.2,k),boca:lp(-.7,1.8,k)});if(k>.3)paspP(0,330,.62*pop(.3,k),t,'10');if(k>.6)brillos(0,-160,320,300,10,t,1,3,1.7)},mx_:735,my_:1140,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.03*Math.sin(t*3),1,()=>corazon(0,10,3.4))};
