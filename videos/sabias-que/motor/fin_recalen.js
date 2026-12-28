// fin_recalen.js: el final propio de EL PAN RECALENTADO: en la panaderia de noche; revienta el horno de VOLVER
FIN2.recalen={K:'#ff8a1f',mov:'salta',gy:1450,h:640,hB:480,hC:430,hF:430,sinloma:1,mundo:(t,n)=>{pana_(t,{n:Math.max(n,.75),y:1430});luz(860,420,600,'255,180,90',.3);vapor(200,1300,t,.3,3,1.5)},cx:785,cy:900,R:300,
  cosa:t=>G(0,0,.04*Math.sin(t*3),1,()=>{RR(-280,-230,560,460,40,'#4a3a5a');RR(-262,-212,524,424,30,'#8a86a8');RR(-236,-170,350,340,22,'#2a1a2a');c.save();c.beginPath();c.roundRect(-236,-170,350,340,22);c.clip();luz(-60,40,300,'255,140,60',.9);c.restore();texto('VOLVER',-62,-14,82,'#ffdf9a');texto('A LO MISMO',-62,64,54,'#fff4dc');for(let i=0;i<3;i++)O(190,-120+i*92,30,30,i==1?'#e8442a':'#d8d4e8')}),
  testigos:(t,z)=>testP(t,z,[YA,PANA,ABUP]),
  meta:(t,k)=>{gal(0,250,1.3,{t,...YA,boca:lp(-.6,1.8,k),cejas:lp(1,-.2,k)})},
  simb:t=>corazon(0,30,3)};
