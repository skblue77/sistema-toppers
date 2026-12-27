// fin_cohete.js: el final propio de cohete (ver final2.js): azotea con cohetes; rompe EL GOLPE; el amigo llega y se sienta a su lado
const picoC=(R,r,n,g=0)=>{c.beginPath();for(let i=0;i<n*2;i++){const A=i/n*Math.PI+g,q=i%2?r:R*(.9+.14*az(i,4));c.lineTo(Math.cos(A)*q*1.06,Math.sin(A)*q*.94)}c.closePath()};
// los tres que miran; de cerca se juntan para que nadie quede cortado
const genteG=(t,z,Q,y=1410)=>{for(const[i,x,q,s]of[[0,610,520,.84],[2,965,872,.84],[1,790,697,.94]])chibi(z?q:x,y-sube12(z,t,i),s,{...Q[i],mx:-.4,my:-.8,boca:z?1.7:.3,cejas:.2,...(z?{manoI:[-84,-362],manoD:[84,-362]}:{})})};
const F22C=[{...AMIC},{ella:1,ro:'#3aa88a',ro2:'#2a7a64',pelo:'#c89a4a'},{ro:'#ffb03a',ro2:'#c8802a',pelo:'#5a3a2a'}];
FIN2.cohete={K:'#ff8a3a',mov:'vuela',gy:1450,h:600,sinloma:1,
  mundo:(t,n)=>{fondo(nocheB);estrellas(70,3,t,1000,1);fiesta(t,{n:4,sd:61,y0:170,y1:620,R:200,a:.7,y9:1200});ciudN(t,{y:1240});techoC(1330,120,.2)},
  cx:768,cy:880,R:280,
  cosa:t=>{G(0,0,.05*Math.sin(t*4),1+.03*Math.sin(t*9),()=>{luz(0,0,520,'255,90,120',.5);picoC(290,214,13);c.fillStyle='#fffaf0';c.fill();picoC(264,194,13);c.fillStyle='#e8284e';c.fill();picoC(234,176,13);c.fillStyle='#b8143c';c.fill();plan18('EL',-44,92,'#ffd95a');plan18('GOLPE',58,102,'#fffaf0')})},
  testigos:(t,z)=>genteG(t,z,F22C),
  meta:(t,k)=>{const q=sal(li(.2,.75,k)),j=ss(.65,1,k);chibi(-120,312,1.42,{...CH15,sent:1,mx:lp(.1,.7,j),my:lp(.8,-.1,j),cejas:lp(1,.1,j),boca:lp(-.9,1.7,j),rot:.1*j,manoI:[-80,-128],manoD:[70,-132]});chibi(lp(560,186,q),312-70*Math.sin(Math.PI*q),1.42,{...AMIC,sent:1,mx:-.65,my:-.05,cejas:.1,boca:1.6,rot:-.08*j,manoI:[lp(-84,-168,j),lp(-150,-236,j)],manoD:[84,-128]});for(let i=0;i<4;i++){const v=(t*.6+i/4)%1;G(-70+i*70+14*Math.sin(t*3+i),-330-170*v,.2*Math.sin(t*3+i),1,()=>corazon(0,0,.6),{a:j*Math.sin(Math.PI*v)})}},my_:1096,mx_:745,ap:[-150,150],nE:.35,
  simb:t=>{const n=36,b=1+.04*Math.sin(t*6);for(let i=0;i<n;i++){const s=i/n*TAU,X=.95*Math.pow(Math.sin(s),3),Y=-(13*Math.cos(s)-5*Math.cos(2*s)-2*Math.cos(3*s)-Math.cos(4*s))/17,R=290*b,a=.46+.06*Math.sin(t*5+i);T(`M${X*R*a},${Y*R*a} L${X*R*.93},${Y*R*.93}`,'#ffffff',15);O(X*R,Y*R,15,15,'#ffffff')}corazon(0,-8,1.5*b)}};
