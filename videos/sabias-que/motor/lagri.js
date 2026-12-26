// LLORAR EN EL ESPACIO (las lagrimas no caen: se pegan al ojo). Corto de 30 s. Las horas salen de la voz
const S1=cor('b'),S2=cor('c'),S3=cor('d'),S4=FR.d[1]+.4,LA=CORTE-S4,A1=S4+LA*.2,A2=S4+LA*.42,A3=S4+LA*.64,A4=S4+LA*.87;
const SINSUB=t=>t>=S2-.05;
const YO19={ro:'#3f78c4',ro2:'#2f5fa4'},AMI19=[{ro:'#e8485a',ro2:'#c02e44',pelo:'#8a5a2a'},{ella:1,ro:'#ffb03a',ro2:'#dc8a1a',pelo:'#5a3020'},{ro:'#5ac88a',ro2:'#3a9a68',pelo:'#2a1c1e'}];
// bolita de agua pegada al ojo
const gota19=(x,y,r,t)=>{const w=.06*Math.sin(t*4);G(x,y,0,[1+w,1-w],()=>{O(0,0,r,r*.94,'rgba(110,200,245,.72)');O(r*.2,r*.25,r*.62,r*.55,'rgba(40,120,200,.22)');O(-r*.36,-r*.36,r*.2,r*.28,'rgba(255,255,255,.95)',.6);O(r*.4,r*.4,r*.1,r*.1,'rgba(255,255,255,.8)')})};
const noche19=(t,n)=>{cuarto4(t,{x:800,y:520,tono:n})};
// ---------- 1. en el espacio las lagrimas no caen ----------
function e1(t){const z=pal('las lágrimas')-.12;if(t<z)CAM(540,1000,lp(1.1,1.0,ss(0,1.3,t)),.02*Math.sin(t),()=>{espa16(t);tierra16(900,1660,520);G(500+20*Math.sin(t),1160+26*Math.sin(t*1.3),-.2+.1*Math.sin(t*.9),1,()=>chibi(0,260,1.65,{...ASTR16(),mx:.2,my:.1,cejas:.5,boca:-.4,manoD:[150,-300],manoI:[-150,-220]}));T(`M640,${1300+20*Math.sin(t)} C820,1240 960,1100 1160,1180`,'#dfe4f4',11)});
  else{const u=li(z,S1,t);CAM(540,1000,lp(1.0,1.08,u),0,()=>{espa16(t,2);haces(540,900,18,1500,.14,t,3,'140,200,255');busto(540,1130,2.05,{...ASTR16(),mx:.1,my:.15,cejas:1,boca:-.7});gota19(612,1118,lp(16,66,sal(u)),t)})}
  pastilla('¿SABÍAS QUE…?',210,pop(-.12,t,.35)*(1-ss(z-.35,z-.15,t)));if(t>=z)letrero('NO CAEN',540,430,-.03,1.4*pop(z+.2,t),0,'#2a7ac8')}
// ---------- 2. se quedan pegadas, como una bolita ----------
function e2(t){const z=pal('como una')-.12;if(t<z)CAM(540,1010,lp(1.25,1.4,li(S1,z,t)),0,()=>{espa16(t,2);busto(540,1130,2.05,{...ASTR16(),mx:.4,my:.2,cejas:1,boca:-.8});gota19(618,1116,72+4*Math.sin(t*3),t)});
  else CAM(540,1000,lp(1.0,1.1,li(z,S2,t)),0,()=>{espa16(t,4);tierra16(180,1640,360);for(let i=0;i<6;i++)gota19(140+i*160+20*Math.sin(t+i),640+110*(i%3)+16*Math.sin(t*1.3+i),16+8*(i%3),t+i);lagi(540,1360+18*Math.sin(t*1.6),1.5*pop(z,t)+.001,{t,bola:1,pies:0,mx:.1,my:-.1,cejas:.5,boca:-.4,rot:.08*Math.sin(t*1.2)})})}
// ---------- en negro ----------
function e3(t){negro10(t,'c',[['HAY GENTE'],['QUE LLORA ASÍ…']],-1)}
function e4(t){negro10(t,'d',[['Y NADIE'],['SE DA CUENTA.']],1,'#7ad0ff')}
// ---------- sin voz: se rie con todos; dice que esta bien; llora solo; alguien si lo nota ----------
function a1(t){const u=li(S4,A1,t);CAM(540,1000,lp(1.0,1.1,u),0,()=>{parque14(t,{n:0});chibi(210,1640,1.45,{...AMI19[0],mx:.5,cejas:-.2,boca:1.8});chibi(880,1640,1.45,{...AMI19[1],dir:-1,mx:.5,cejas:-.2,boca:1.8});chibi(540,1700,1.75,{...YO19,mx:.1,my:0,cejas:-.1,boca:1.5});gota19(540+54,1700-1.75*346,20+6*u,t)});globoT(220,780,'JA JA',pop(S4+.1,t),{px:54,cola:[20,90]});globoT(860,820,'JA JA',pop(S4+.3,t),{px:54,cola:[-20,90]})}
function a2(t){const u=li(A1,A2,t);CAM(540,1000,lp(1.0,1.06,u),0,()=>{fondo([[0,'#4a5a9a'],[1,'#a8a0d0']]);haces(540,1000,16,1500,.12,t,3);tel(540,960,2.6,.02*Math.sin(t),()=>{c.fillStyle='#eef2ff';c.fillRect(-110,-200,220,420);RR(-110,-200,220,50,0,'#5a6ac8');texto('Mi amiga',0,-166,20,'#fff',{w:900});const g=(k,x,y,w,tx,co,ct)=>{if(k>0)G(x,y,0,k,()=>{RR(-w/2,-22,w,44,16,co);texto(tx,0,7,18,ct,{w:800})})};g(pop(A1+.15,t),-22,-110,140,'¿Estás bien?','#fff','#2a2440');g(pop(A1+(A2-A1)*.4,t),28,-44,128,'Sí, todo bien','#5a9af0','#fff');g(pop(A1+(A2-A1)*.55,t),64,8,56,'🙂','#5a9af0','#fff')})});gota19(700,1240,58*pop(A1+(A2-A1)*.62,t)+.01,t)}
function a3(t){const u=li(A2,A3,t);CAM(540,1000,lp(1.0,1.12,u),0,()=>{noche19(t,0);sofa6(520,1560,1.2,'#5a5a94',800);chibi(500,1530,1.7,{...YO19,sent:1,mx:0,my:.6,cejas:1,boca:-.8});gota19(553,1530-1.7*330,lp(20,66,u),t)})}
function a4(t){const u=li(A3,A4,t),k=ss(.3,.55,u);CAM(540,1000,lp(1.0,1.1,u),0,()=>{noche19(t,.7*k);sofa6(520,1560,1.2,mz('#5a5a94','#c9586a',k),800);luz(520,1080,520,'255,200,190',.2+.4*k);chibi(400,1530,1.6,{...YO19,sent:1,mx:.5,my:lp(.5,-.1,k),cejas:lp(1,.1,k),boca:lp(-.8,1.4,k)});chibi(lp(1250,680,sal(li(0,.3,u))),1530,1.6,{...AMI19[1],sent:1,dir:-1,mx:.5,my:.1,cejas:.5,boca:.6,manoD:u>.3?[160,-240]:undefined});if(u<.5)gota19(450,1530-1.6*330,64,t);else for(let i=0;i<10;i++){const v=li(.5,.9,u);if(v<1)O(450+Math.cos(i*.63)*180*v,1002+Math.sin(i*.63)*150*v+120*v*v,12*(1-v)+2,12*(1-v)+2,'#8ad8fa')}});globoT(690,780,'Te conozco.',pop(A3+(A4-A3)*.32,t),{px:54,cola:[10,100]})}
function a5(t){const u=li(A4,CORTE,t),k=ss(0,.8,u);CAM(540,lp(1000,980,k),lp(1.0,1.12,k),0,()=>{espa16(t,4);tierra16(180,1640,360);lagi(540,1420,1.75,{t,bola:1,pies:0,mx:lp(.3,0,k),my:0,cejas:lp(.3,-1,ss(.35,.8,u)),boca:lp(.8,-.2,k),ab:lp(1,.75,k)})})}
const ESC=[[0,S1,e1],[S1,S2,e2],[S2,S3,e3],[S3,S4,e4],[S4,A1,a1],[A1,A2,a2],[A2,A3,a3],[A3,A4,a4],[A4,CORTE,a5]];
const RAP=[];
const BARR=[[S1,1],[A2,1]];
