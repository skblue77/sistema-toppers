// fin_jona.js: el final propio de LA TORTUGA DE 194 ANOS (ver final2.js): de noche, en su colina frente al mar; se rompe el reloj de piedra que dice EL FINAL,
// la miran gentes de tres epocas, el rayo hace salir el sol y en el cielo queda un sol naciente que es tambien una tortuga
FIN2.jona={K:'#3dffc0',mov:'quieto',gy:1436,h:560,hC:500,sinloma:1,
  // n baja solo en el cambio (41.07-42.67): ahi amanece de verdad; despues queda la hora antes del sol
  mundo:(t,n)=>{const am=t>=41.07&&t<42.67,q=am?clamp((.85-n)/.75):0,f=t<41.07?lp(.86,1.06,ss(.55,.85,n)):am?lp(1.06,2.72,q):t<44.47?1.5:1.62;camJn(6*Math.sin(t*.5),4*Math.sin(t*.4),1);
    islaJn(t,f,{y:1400,hy:1040,sx:am?636:760,sol:am&&q>.05?lp(-130,196,sal(ss(.05,1,q))):undefined,R:128,co:t<41.07?3:0,sd:7,nub:1});if(am&&q>.3){const k=ss(.3,1,q);c.save();c.beginPath();c.rect(-W,-H,W*3,H+1036);c.clip();haces(636,1040-lp(-130,196,sal(ss(.05,1,q))),17,1700,.30*k,t,7,'255,232,170');c.restore()}farJn(t,f)},
  cx:772,cy:905,R:292,
  // reloj de arena de piedra, casi sin arena
  cosa:t=>{const p='#8f8aa6',pc='#b6b0c8',ps='#5f5a7a',u=(t*.7)%1;for(const e of[-1,1]){RR(e*186-20,-214,40,350,8,ps);RR(e*186-20,-214,15,350,8,p);for(const y of[-120,-20,80])RR(e*186-25,y,50,16,5,p)}
    F('M-128,-212 C-132,-104 -30,-70 -13,-38 C-30,-6 -132,28 -128,136 L128,136 C132,28 30,-6 13,-38 C30,-70 132,-104 128,-212Z','rgba(196,232,255,.34)');F('M-62,-122 C-40,-84 -18,-66 -9,-40 L9,-40 C18,-66 40,-84 62,-122 Q0,-104 -62,-122Z','#ffc45a');F('M-124,136 C-122,96 -60,74 0,46 C60,74 122,96 124,136Z','#ffb13c');F('M-60,96 Q-20,62 0,52 Q-6,90 -20,120Z','rgba(255,240,190,.5)');RR(-3,-42,6,96,3,'#ffd98a');for(let i=0;i<4;i++)O(5*Math.sin(i*3+t*9),lp(-30,52,(u+i/4)%1),4,4,'#ffe7b0');
    T('M-100,-190 C-98,-130 -60,-96 -36,-74 M-104,120 C-100,70 -66,34 -40,10','rgba(255,255,255,.75)',9);
    RR(-228,-296,456,88,14,ps);RR(-228,-296,456,70,14,p);RR(-228,-296,456,18,10,pc);T('M-150,-280 l14,26 l-10,20 M120,-226 l20,-24 l-6,-22','#5a5474',5);
    RR(-235,130,470,162,16,ps);RR(-235,130,470,140,16,p);RR(-235,130,470,18,10,pc);T('M206,146 l-20,30 l12,24','#5a5474',5);T('M-214,262 l22,-26','#5a5474',5);texto('EL FINAL',3,212,80,'#4b4566',{w:900});texto('EL FINAL',0,208,80,'#fff6dc',{w:900});musJn([[-214,-292,14],[-190,-300,18],[-164,-298,13],[196,134,14],[218,140,11]],t)},
  testigos:(t,z)=>gente15(t,z,[{...HOMJn},{...CINJn},{...CH15}]),
  // el muchacho triste frente al mar: el rayo hace salir el sol y brotan las flores
  meta:(t,k)=>G(236,352,0,1,()=>{const q=ss(.2,.75,k);O(14,232,170,16,'rgba(10,20,40,.30)');for(let i=0;i<11;i++){const p=pop(0,ss(.25,1,k)*1.2-.05*i-.1,.2),x=-215+i*42,y=240+26*Math.sin(i*2.1)+(i%2)*26;if(p>0)G(x,y,.08*Math.sin(t*2+i),p,()=>{T('M0,0 Q5,-24 0,-52','#4a8f3c',7);O(11,-22,13,6,'#6ab04e',-.5);florJn(0,-60,1.75,['#fffaf0','#ffb3c6','#ffe48a','#c9b0ff'][i%4],i)})}
    chibi(0,226,1.14,{...CH15,mx:lp(-.1,-.6,q),my:lp(.7,-.5,q),cejas:lp(.95,-.3,q),boca:lp(-.7,1.8,q),ab:lp(.75,1,q),rot:lp(.05,0,q),...(q>.6?{manoI:[-108,lp(-250,-412,ss(.6,1,q))],manoD:[108,lp(-250,-412,ss(.6,1,q))]}:{})})}),
  mx_:636,my_:846,ap:[0,0],nE:.1,hE:430,
  // sol naciente con cuerpo de tortuga
  simb:t=>G(-6,70,.02*Math.sin(t*2),1.02,()=>{const b='#ffffff',s='#1fa27e';for(let i=0;i<9;i++){const a=Math.PI+(i+.5)/9*Math.PI,l=(i%2?96:132)+10*Math.sin(t*4+i);G(Math.cos(a)*208,Math.sin(a)*208,a+Math.PI/2,1,()=>F(`M-15,0 L15,0 L4,${-l} L-4,${-l}Z`,b))}
    for(const x of[-112,92])RR(x-32,-26,64,66,22,b);G(206,-62+4*Math.sin(t*2.2),-.12,1,()=>{F('M-74,58 C-40,52 -28,20 -30,-8 L26,20 C10,58 -30,84 -70,88Z',b);O(10,-22,56,46,b);O(24,-32,8,10,s);T('M34,-6 q-12,12 -28,8',s,6)});F('M-190,-8 q-34,0 -46,22 q34,4 58,-8Z',b);
    F('M-184,0 C-184,-216 184,-216 184,0Z',b);T('M-184,0 H184',s,8);T('M-52,-142 L52,-142 L84,-70 L46,-4 L-46,-4 L-84,-70Z M-52,-142 L-76,-156 M52,-142 L76,-156 M84,-70 L158,-84 M-84,-70 L-158,-84',s,8);
    for(let i=0;i<2;i++)T(`M${-250+i*50},${74+i*36} q31,-22 62,0 t62,0 t62,0 t62,0 t62,0 ${i?'':'t62,0 t62,0 t62,0'}`,b,12-2*i)})};
