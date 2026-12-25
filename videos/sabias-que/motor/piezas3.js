// Piezas que comparten los videos de la tercera tanda (sus escenas ya estan escritas con los tiempos de la voz de Brian)
const fondo=(cols,y1=1920)=>{c.fillStyle=grad(0,0,0,y1,cols);c.fillRect(-W*2,-H*2,W*5,H*5)};
function texto(s,x,y,px,col='#fff',o={}){c.save();c.font=MON(px,o.w||900);c.textAlign=o.al||'center';c.textBaseline='alphabetic';if(o.bor){c.lineJoin='round';c.lineWidth=o.gb||px*.2;c.strokeStyle=o.bor;c.strokeText(s,x,y)}c.fillStyle=col;c.fillText(s,x,y);c.restore()}
function reloj(x,y,r,h,m,{cara='#fffaf0',aro='#ffd34f',punt=1}={}){G(x,y,0,r/100,()=>{O(0,0,112,112,aro);O(0,0,96,96,cara);if(punt)for(let i=0;i<12;i++){const a=i/12*TAU;O(Math.sin(a)*78,-Math.cos(a)*78,i%3?4:7,i%3?4:7,'#17122b')}G(0,0,m,1,()=>T('M0,8 L0,-68','#d8324a',9));G(0,0,h,1,()=>T('M0,8 L0,-46','#17122b',13));O(0,0,11,11,'#17122b')})}
// telefono suelto; pant() dibuja dentro de la pantalla (centro en 0,0, 200 x 380)
function tel(x,y,s,rot,pant,{luzp=.5,col='150,210,255',fondoP='#dff1ff'}={}){G(x,y,rot,s,()=>{if(luzp>0)luz(0,0,460,col,luzp);RR(-116,-216,232,432,38,'#17122b');c.save();c.beginPath();c.roundRect(-102,-198,204,396,26);c.clip();c.fillStyle=fondoP;c.fillRect(-102,-198,204,396);if(pant)pant();c.restore();RR(-26,-192,52,10,5,'#17122b')})}
// globo de chat: mio (azul, a la derecha) o de ella (crema)
function chat(x,y,txt,k,mio=1,px=40,o={}){globoT(x,y,txt,k,{col:mio?'#4f8fe0':'#fffaf0',ct:mio?'#fff':'#17122b',px,cola:mio?[70,58]:[-70,58],...o})}
// ventana de cuarto con cielo adentro
function ventana(x,y,w,h,dentro){RR(x-w/2-22,y-h/2-22,w+44,h+44,14,'#f3e2c8');c.save();c.beginPath();c.rect(x-w/2,y-h/2,w,h);c.clip();dentro();c.restore();RR(x-7,y-h/2,14,h,0,'#f3e2c8');RR(x-w/2,y-7,w,14,0,'#f3e2c8');RR(x-w/2-44,y+h/2+16,w+88,26,8,'#e0c8a2')}
// planeta con sombra
function planeta(x,y,r,a,b,{anillo,franjas=[],luna=0}={}){if(anillo)G(x,y,-.32,[1,.28],()=>{c.beginPath();c.arc(0,0,r*1.85,Math.PI,TAU);T2(anillo,r*.34)});O(x,y,r,r,a);c.save();c.beginPath();c.arc(x,y,r,0,TAU);c.clip();for(const[q,h,co]of franjas)c.fillStyle=co,c.fillRect(x-r,y+q*r,2*r,h*r);O(x+r*.42,y+r*.30,r*1.08,r*1.08,'rgba(10,8,50,0)');c.fillStyle=rad(x-r*.35,y-r*.4,r*1.75,[[0,'rgba(255,255,255,.22)'],[.5,'rgba(255,255,255,0)'],[1,'rgba(10,6,50,.55)']]);c.fillRect(x-r,y-r,2*r,2*r);c.restore();if(anillo)G(x,y,-.32,[1,.28],()=>{c.beginPath();c.arc(0,0,r*1.85,0,Math.PI);T2(anillo,r*.34)})}
const sacude=(t,t0,a=16,d=9)=>t<t0?[0,0]:[a*Math.exp(-(t-t0)*d)*Math.sin((t-t0)*70),a*.8*Math.exp(-(t-t0)*d)*Math.cos((t-t0)*83)];
function humo(x,y,r,n,k,sd,col='#fff',sube=1){if(k<=0||k>=1)return;for(let i=0;i<n;i++){const a=az(i,sd)*TAU,d=r*(.3+.9*sal(k))*(.4+.6*az(i,sd+1));c.globalAlpha=(1-k)*.9;O(x+Math.cos(a)*d,y+Math.sin(a)*d*.7-sube*r*.5*k,r*.42*(1-.55*k),r*.42*(1-.55*k),col)}c.globalAlpha=1}
