// final2_22.js: lo propio del final de cada video de la tanda de Ano Nuevo (ver final2.js)
const arriba11=z=>z?{manoI:[-104,-420],manoD:[104,-420]}:{};
const sube12=(z,t,i,h=24)=>z?h*Math.abs(Math.sin(t*8+i)):0;
const CH15={ro:'#3f78c4',ro2:'#2f5fa4'};   // el muchacho de siempre
const gente15=(t,z,Q,y=1410)=>{for(const[i,x,s]of[[0,610,.86],[1,790,.94],[2,965,.86]])chibi(x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...arriba11(z)})};
const tres15=(t,z,s,f,h=30,y=1440)=>{for(const[i,x,q]of[[0,600,.82],[1,790,1],[2,970,.82]])f(x,y-sube12(z,t,i,h),s*q,i,{t,p:i,mx:-.4,my:-.6,boca:z?1.8:.2,cejas:z?-.1:.3})};
const plan18=(tx,y,px,co='#3a3450')=>texto(tx,0,y,px,co,{w:900});
const FIN2={
  confus:{K:'#ffb02a',mov:'gira',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{roma15(t,{n:Math.max(n,.9),ant:1});fiesta(t,{n:4,sd:3,y0:160,y1:560,R:190,a:.75,y9:1300})},cx:785,cy:890,R:290,
    cosa:t=>{G(0,0,.05*Math.sin(t*3),1,()=>{RR(-250,-240,500,500,34,'#6a6690');RR(-250,-240,500,96,[34,34,0,0],'#8a86b0');plan18('445',56,190,'#fffaf0');plan18('CONFUSIÓN',150,72,'#ffd95a')})},
    testigos:(t,z)=>gente15(t,z,[{...ROMAN[0]},{...ROMAN[3]},{...ROMAN[1]}]),
    meta:(t,k)=>{const q=ss(.2,.75,k);G(0,10,lp(-.5,0,q)+.02*Math.sin(t*3),lp(.95,1.35,q),()=>calen(0,0,1,'ENERO',q>.5?'1':'?',{co:q>.5?'#1f9a6a':'#8a86a4'}));if(q>.5){ficha(190,-150,1,pop(0,q-.5,.3),62);confeti(t,14,3,200,.9)}},my_:1130,mx_:735,ap:[-60,-60],nE:.35,
    simb:t=>G(0,20,.03*Math.sin(t*3),1.35,()=>calen(0,0,1,'ENERO','1',{co:'#e8583a'}))},
  islas:{K:'#5ae0ff',mov:'vibra',gy:1450,h:560,sinloma:1,mundo:(t,n)=>{fondo([[0,'#070a2a'],[1,'#5a3a86']]);estrellas(90,5,t,1000,1);auroras(t,.8);marN(t,{y:1180});islote(980,1190,.5,{co:'#3a3a6e'});F('M-300,2500 L-300,1420 L300,1400 L800,1430 L1400,1410 L1400,2500Z','#cfdcf6');nevar(t,24,5,.7)},cx:785,cy:880,R:290,
    cosa:t=>{RR(-16,60,32,260,8,'#5a4a5a');RR(-270,-170,540,270,26,'#4a4a7e','#8a8ab8',12);plan18('AYER',46,190,'#fffaf0');F('M-280,-176 q60,-46 130,-24 q70,-40 150,-6 q80,-34 140,0 q90,-26 140,36 L270,-140 L-270,-140Z','#f4f8ff')},
    testigos:(t,z)=>gente15(t,z,[{...ELLA,deco:gorroF('#5a7ae8')},{ro:'#e8a03a',pelo:'#2a1c1a',deco:gorroF('#3ac88a')},{ella:1,ro:'#3aa88a',pelo:'#c89a4a',deco:gorroF('#ff9a3a')}]),
    meta:(t,k)=>{const q=ss(.15,.8,k);for(const e of[-1,1])islote(e*290,330,.5,{co:'#4c4c86'});for(let i=0;i<9;i++){const p_=pop(0,q-.06*i-.05,.12);if(p_>0)G(-200+i*50,205-46*Math.sin(Math.PI*i/8),0,p_,()=>RR(-22,-9,44,20,5,'#ffe08a'))}chibi(lp(-280,120,ss(.45,1,k)),lp(140,140,k)-50*Math.sin(Math.PI*ss(.45,1,k)),1.0,{...CH15,deco:gorrN(),mx:.7,my:-.2,cejas:lp(.8,-.2,k),boca:lp(-.6,1.8,k),paso:t*8,anda:k>.45&&k<.98?.8:0,manoD:[90,-340]})},my_:1100,mx_:750,ap:[-60,60],nE:.4,
    simb:t=>{texto('2027',0,60,250,'#fff',{w:900})}},
  campa:{K:'#7affc8',mov:'gira',gy:1450,h:600,sinloma:1,mundo:(t,n)=>{patT(t,{y:1430,by:1400,e:.6,camp:0});nevar(t,34,5,.8)},cx:785,cy:890,R:290,
    cosa:t=>{T('M-150,-120 V-210 Q-150,-300 0,-300 Q150,-300 150,-210 V-120','#9aa0b8',40);RR(-250,-140,500,380,34,'#5a4688');RR(-250,-140,500,80,[34,34,0,0],'#7a64ac');plan18('NO LO',50,100,'#fffaf0');plan18('SUELTO',156,108,'#ffd95a')},
    testigos:(t,z)=>gente15(t,z,[{...JAPO[0]},{...JAPO[1]},{...JAPO[2]}]),
    meta:(t,k)=>{const q=ss(.3,1,k),su=q>.05,mx=su?120:lp(62,70,k),my=su?-430:-268;const Y=lp(-452,-1150,q*q),X=lp(150,175,q)+(su?16*Math.sin(t*4):0);T(su?`M${X-10},${Y+290} Q${X+26},${Y+220} ${X-4},${Y+112}`:`M${mx},${my} Q${mx+50},${my-30} ${X-4},${Y+112}`,'#fff',6);chibi(-105,250,1.5,{...CH15,mx:.35,my:lp(-.3,-.9,k),cejas:lp(.9,-.3,k),boca:lp(-.6,1.8,k),manoI:su?[-112,-440]:undefined,manoD:su?[112,-440]:[(mx+105)/1.5,(my-250)/1.5]});G(X,Y,.08*Math.sin(t*2),.62,()=>{O(0,0,170,164,'#e8385a');corazon(0,16,1.5);O(-80,-90,36,24,'rgba(255,255,255,.5)',-.6);F('M-16,160 L16,160 L0,184Z','#e8385a')})},my_:1180,mx_:760,ap:[-10,-60],nE:.6,
    simb:t=>{texto('108',0,90,300,'#fff',{w:900})}}
};
