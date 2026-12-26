// Piezas de la quinta tanda
const sl=(a,b,t)=>sal(li(a,b,t)),el=(a,b,t)=>ent(li(a,b,t));   // salida y entrada suaves entre dos horas
// fondo del mar; prof 0 cerca de la superficie, 1 en lo profundo
function mar(t,{prof=0,suelo=0,s=0,rayos=1}={}){const m=(a,b)=>mz(a,b,prof);fondo([[0,m('#7fd6e8','#123a6a')],[.55,m('#2f94c4','#0c2450')],[1,m('#17609a','#060f2c')]]);if(rayos)haces(620,-260,9,1900,.30*(1-prof*.75),t,s+2,'220,250,255',.9,2.3);
  for(let i=0;i<26;i++){const u=(t*(.05+.06*az(i,s+51))+az(i,s+52))%1;O(az(i,s+53)*1300-110+24*Math.sin(t+i),1900-2000*u,3+7*az(i,s+54),3+7*az(i,s+54),`rgba(220,245,255,${.34*Math.sin(Math.PI*u)})`)}
  if(suelo){for(let i=0;i<7;i++){const x=-60+i*200+60*az(i,s+55),h=170+230*az(i,s+56);c.beginPath();c.moveTo(x-22,suelo+40);c.bezierCurveTo(x-60+20*osc(t,.2,i*.1),suelo-h*.4,x+50+26*osc(t,.2,i*.1),suelo-h*.6,x+30*osc(t,.2,i*.1),suelo-h);c.bezierCurveTo(x+80+26*osc(t,.2,i*.1),suelo-h*.6,x+10,suelo-h*.3,x+30,suelo+40);c.closePath();c.fillStyle=m(['#2f9f8a','#e0708a','#3fae7a'][i%3],['#164a5a','#5a3560','#1a5058'][i%3]);c.fill()}
    c.fillStyle=m('#e8d3a0','#2a3a66');c.beginPath();c.moveTo(-W,2900);for(let x=-W;x<=2*W;x+=30)c.lineTo(x,suelo+18*Math.sin(x*.006+s));c.lineTo(2*W,2900);c.fill();for(let i=0;i<26;i++)O(az(i,s+57)*1300-110,suelo+50+az(i,s+58)*620,9+12*az(i,s+59),5+5*az(i,s+59),m('#cfb67e','#1f2d55'))}}
// burbujas que suben desde un punto
const burbus=(x,y,t,n=6,h=360,s=1,sd=0)=>{for(let i=0;i<n;i++){const u=(t*.55+i/n+az(i,sd)*.1)%1,r=(8+13*az(i,sd+1))*s;c.beginPath();c.arc(x+(az(i,sd+2)-.5)*70*s+16*Math.sin(u*9+i),y-h*u,r*(.5+.5*u),0,TAU);T2(`rgba(235,250,255,${.8*Math.sin(Math.PI*u)})`,4*s)}};
// ondas de sonido hacia un lado (o en todas direcciones)
const ondas=(x,y,t,{col='255,255,255',n=4,r0=60,r1=420,a0=-.6,a1=.6,g=10,v=.7,a=.8}={})=>{for(let i=0;i<n;i++){const u=(t*v+i/n)%1;c.beginPath();c.arc(x,y,lp(r0,r1,u),a0,a1);T2(`rgba(${col},${a*Math.sin(Math.PI*u)})`,g)}};
// lagrima que cae
const lagrima=(x,y,k,s=1)=>{if(k<=0||k>=1)return;G(x,y+k*k*260*s,0,s*(.6+.4*Math.min(1,k*4)),()=>F('M0,-26 C16,-2 18,18 0,20 C-18,18 -16,-2 0,-26Z','#8fd4ff'),{a:Math.min(1,(1-k)*4)})};
// tarjeta de periodico
function diario(x,y,s,rot,tit,dib,k=1){if(k<=0)return;G(x,y,rot,s*k,()=>{c.shadowColor='rgba(10,6,30,.4)';c.shadowBlur=30;c.shadowOffsetY=12;RR(-330,-400,660,800,10,'#f6efdd');c.shadowColor='transparent';texto('NOTICIAS',0,-320,64,'#2a2340');RR(-290,-296,580,7,0,'#2a2340');tit.forEach((q,i)=>texto(q,0,-218+i*66,58,'#17122b'));const y0=-218+tit.length*66-30;c.save();c.beginPath();c.rect(-290,y0,580,300);c.clip();dib(0,y0+150);c.restore();for(let i=0;i<4;i++)if(y0+330+i*34<380){RR(-290,y0+326+i*34,270,14,4,'#cfc6b0');RR(20,y0+326+i*34,i==3?160:270,14,4,'#cfc6b0')}})}
// pasto y cielo sencillos
function campo(t,{suelo=1400,a='#8fd0f0',b='#eaf6dc',v='#7cbf6a',v2='#5fa355',s=0,sol=1}={}){fondo([[0,a],[.7,b]]);if(sol)luz(820,330,480,'255,246,205',.7);for(let i=0;i<3;i++){const x=((i*480+t*14+az(i,s)*200)%1700)-300,y=330+150*i;for(const[p,q,r]of[[-70,0,54],[0,-26,76],[74,0,56]])O(x+p,y+q,r,r*.72,'rgba(255,255,255,.75)')}loma(suelo-90,34,s+1,mz(v,'#ffffff',.22),0);loma(suelo,14,s+2,v,0);for(let i=0;i<24;i++){const x=az(i,s+71)*1500-200,y=suelo+50+az(i,s+72)*520,l=26+34*az(i,s+73);T(`M${x},${y} q-6,${-l*.6} -12,${-l} M${x+10},${y} q6,${-l*.5} 14,${-l*.8}`,v2,7)}}
// barra que sube o baja (0..1)
function barra(x,y,w,h,k,col){RR(x-w/2-8,y-h/2-8,w+16,h+16,w/2+8,'#fffaf0');c.save();c.beginPath();c.roundRect(x-w/2,y-h/2,w,h,w/2);c.clip();c.fillStyle='#d9d3e6';c.fillRect(x-w/2,y-h/2,w,h);c.fillStyle=col;c.fillRect(x-w/2,y+h/2-h*clamp(k),w,h);c.restore()}
