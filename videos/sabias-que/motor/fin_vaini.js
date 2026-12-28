// fin_vaini.js: el final propio de LA FLOR DE UN SOLO DIA: la enredadera de noche; revienta el letrero de MANANA y las flores vuelven a abrir
FIN2.vaini={K:'#ffd21f',mov:'gira',gy:1450,h:600,sinloma:1,mundo:(t,n)=>{jungla(t,{n:Math.max(n,.8)});lejos(.5,()=>estrellas(80,6,t,1000,1));enred(40,1050,1,t);enred(1050,1000,1.05,t+1);for(let i=0;i<12;i++){const a=t*.5+i*2.1;O(540+470*Math.sin(a*.7+i),900+400*Math.cos(a*.5+i*1.3),6,6,'#fff6a0');luz(540+470*Math.sin(a*.7+i),900+400*Math.cos(a*.5+i*1.3),50,'255,246,150',.6)}},cx:785,cy:890,R:290,
  cosa:t=>G(0,0,.05*Math.sin(t*3),1,()=>{RR(-270,-220,540,440,36,'#5a3a7a');RR(-270,-220,540,90,[36,36,0,0],'#8a62b4');for(const e of[-120,120])RR(e-12,-260,24,80,10,'#e8d8f4');texto('MAÑANA',0,34,98,'#fff4dc');texto('LE DIGO',0,140,84,'#ffd95a')}),
  testigos:(t,z)=>testP(t,z,[EDM_,ELA,ABO]),
  meta:(t,k)=>{const q=ss(.15,.7,k);T('M0,330 C-14,200 14,90 0,-30','#4f9a3f',34);G(0,-110,.04*Math.sin(t*3),1.35,()=>{florV(lp(.1,1,q),1-q);if(q>.5){mirada(0,-10,44,34,{mx:-.5,my:.1,cejas:-.2,piel:'#e8c850',t});boquita(0,50,26,1.6,'#4a180e',9)}});if(q>.6)brillos(0,-110,300,300,12,t,1,3,1.8)},mx_:740,my_:1120,ap:[-60,-60],nE:.4,
  simb:t=>G(0,20,.05*Math.sin(t*2),1.25,()=>florV(1,0))};
const EDM_={ro:'#f4ead8',pelo:'#2a1612',est:'rizo'};
