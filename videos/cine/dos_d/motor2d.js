// Motor 2D "de cine": capas con profundidad, luz por personaje, desenfoque, resplandor y grano.
const W=globalThis.ANCHO||1080,H=globalThis.ALTO||1920,CX=W/2,CY=H/2,TAU=Math.PI*2;
const lienzo=(w=W,h=H)=>new OffscreenCanvas(w,h).getContext('2d',{willReadFrequently:false});
let c=null,TT=0;                                   // c = contexto en el que se dibuja ahora
const lp=(a,b,k)=>a+(b-a)*k,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const rn=s=>{let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const osc=(t,f=1,p=0)=>Math.sin(t*f*TAU+p);
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mz=(a,b,k)=>{a=hex(a);b=hex(b);return'#'+a.map((v,i)=>Math.round(cl(lp(v,b[i],k),0,255)).toString(16).padStart(2,'0')).join('')};
const F=(p,f)=>{c.fillStyle=f;c.fill(new Path2D(p))},T=(p,f,w=6)=>{c.strokeStyle=f;c.lineWidth=w;c.lineCap=c.lineJoin='round';c.stroke(new Path2D(p))};
const O=(x,y,a,b,f,r=0)=>{c.fillStyle=f;c.beginPath();c.ellipse(x,y,Math.max(0,a),Math.max(0,b),r,0,TAU);c.fill()};
const R=(x,y,w,h,r,f)=>{c.fillStyle=f;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()};
const G=(x,y,r,s,f,a=1)=>{c.save();c.translate(x,y);if(r)c.rotate(r);if(Array.isArray(s))c.scale(s[0],s[1]);else if(s!==1)c.scale(s,s);c.globalAlpha*=a;f();c.restore()};
const gl=(x0,y0,x1,y1,l)=>{const g=c.createLinearGradient(x0,y0,x1,y1);l.forEach(([k,v])=>g.addColorStop(k,v));return g};
const gr=(x,y,r,l,r0=0)=>{const g=c.createRadialGradient(x,y,r0,x,y,r);l.forEach(([k,v])=>g.addColorStop(k,v));return g};
const LL=(x0,y0,x1,y1,l,X=-W,Y=-H,A=W*3,B=H*3)=>{c.fillStyle=gl(x0,y0,x1,y1,l);c.fillRect(X,Y,A,B)};
const luz=(x,y,r,col,a=1,op='screen')=>{c.save();c.globalCompositeOperation=op;c.fillStyle=gr(x,y,r,[[0,`rgba(${col},${a})`],[.25,`rgba(${col},${a*.5})`],[.6,`rgba(${col},${a*.12})`],[1,`rgba(${col},0)`]]);c.fillRect(x-r,y-r,r*2,r*2);c.restore()};
// camara: {x,y,z,r}  p = cuanto se mueve la capa (1 = primer plano, 0 = infinito)
let CAM={x:CX,y:CY,z:1,r:0};
function capa(p,borr,f){const A=lienzo(),v=c;c=A;const z=1+(CAM.z-1)*p;c.translate(W/2,H/2);c.rotate(CAM.r*Math.min(1,p+.3));c.scale(z,z);c.translate(-(CX+(CAM.x-CX)*p),-(CY+(CAM.y-CY)*p));f();c=v;pon(A.canvas,borr)}
function pon(C,borr=0,a=1,op='source-over'){c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=a;c.globalCompositeOperation=op;if(borr>3){const k=borr>12?8:4,B=lienzo(W/k,H/k);B.imageSmoothingQuality='high';B.filter=`blur(${borr/k}px)`;B.drawImage(C,0,0,W/k,H/k);c.imageSmoothingQuality='high';c.drawImage(B.canvas,0,0,W,H)}else if(borr>0){c.filter=`blur(${borr}px)`;c.drawImage(C,0,0)}else c.drawImage(C,0,0);c.restore()}
// dibuja f con luz propia: amb multiplica; luz = degradado que ilumina; borde = canto de luz [dx,dy,color,fuerza,ancho]
let FUERA=null;const sombra=(x,y,a,b,f,r=0)=>{const v=c;if(FUERA){c=FUERA;c.save();c.setTransform(v.getTransform())}O(x,y,a,b,f,r);if(FUERA)c.restore();c=v};   // la sombra del piso se dibuja fuera de la luz del personaje
function conLuz(f,{amb='#ffffff',luces=[],bordes=[],a=1,op='source-over'}={}){const A=lienzo(),v=c,m=c.getTransform();c=A;c.setTransform(m);const pf=FUERA;FUERA=FUERA||v;f();FUERA=pf;const B=lienzo();B.drawImage(A.canvas,0,0);c=B;c.globalCompositeOperation='multiply';c.fillStyle=amb;c.fillRect(0,0,W,H);
  c.setTransform(m);for(const [x,y,r,col,al,o] of luces){c.globalCompositeOperation=o||'screen';c.fillStyle=gr(x,y,r,[[0,`rgba(${col},${al})`],[.5,`rgba(${col},${al*.45})`],[1,`rgba(${col},0)`]]);c.fillRect(x-r,y-r,2*r,2*r)}
  c.setTransform(1,0,0,1,0,0);for(const [dx,dy,col,al,bl] of bordes){const S=lienzo();S.drawImage(A.canvas,0,0);S.globalCompositeOperation='source-in';S.fillStyle=col;S.fillRect(0,0,W,H);S.globalCompositeOperation='destination-out';S.filter=`blur(${bl||3}px)`;S.drawImage(A.canvas,dx,dy);c.globalCompositeOperation='screen';c.globalAlpha=al;c.drawImage(S.canvas,0,0);c.globalAlpha=1}
  c.globalCompositeOperation='destination-in';c.drawImage(A.canvas,0,0);c=v;c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=a;c.globalCompositeOperation=op;c.drawImage(B.canvas,0,0);c.restore()}
// acabado del cuadro
let GRANO=null;
function acabado(K,n,{brillo=.55,vin=.55,tono=null}={}){const k=4,B=lienzo(W/k,H/k);B.filter='brightness(.82) contrast(2.6) blur(5px)';B.drawImage(K.canvas,0,0,W/k,H/k);const D=lienzo(W/k,H/k);D.filter='blur(16px)';D.drawImage(B.canvas,0,0);K.save();K.setTransform(1,0,0,1,0,0);K.imageSmoothingQuality='high';K.globalCompositeOperation='screen';K.globalAlpha=brillo*.6;K.drawImage(B.canvas,0,0,W,H);K.globalAlpha=brillo*.75;K.drawImage(D.canvas,0,0,W,H);K.globalAlpha=1;
  if(tono){K.globalCompositeOperation='soft-light';const g=K.createLinearGradient(0,0,0,H);g.addColorStop(0,tono[0]);g.addColorStop(1,tono[1]);K.fillStyle=g;K.fillRect(0,0,W,H)}
  K.globalCompositeOperation='multiply';const VR=Math.max(W,H),g=K.createRadialGradient(W/2,H*.48,VR*.30,W/2,H*.48,VR*.68);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(1,`rgba(${[8,10,30].map(v=>Math.round(255-(255-v)*vin)).join()},1)`);K.fillStyle=g;K.fillRect(0,0,W,H);
  if(!GRANO){const q=lienzo(256,256),d=q.createImageData(256,256);let s=7;for(let i=0;i<d.data.length;i+=4){s=(s*16807)%2147483647;d.data[i]=d.data[i+1]=d.data[i+2]=s%256;d.data[i+3]=13}q.putImageData(d,0,0);GRANO=q.canvas}
  K.globalCompositeOperation='overlay';K.translate((n*97)%256-256,(n*57)%256-256);K.fillStyle=K.createPattern(GRANO,'repeat');K.fillRect(0,0,W+520,H+520);K.restore()}
// letras: "Una noche se |metieron *a la escuela*"  -> *rojo*
function letras(K,s,k=1){if(!s)return;K.save();K.font='800 54px Montserrat';K.textBaseline='middle';const P=s.split('*').map((x,i)=>[x,i%2]),w=P.reduce((a,[x])=>a+K.measureText(x).width,0),x0=CX-w/2,y=W>H?H-104:1420,e=(.86+.14*k)*Math.min(1,(W-60)/(w+60));K.translate(CX,y);K.scale(e,e);K.translate(-CX,-y);K.globalAlpha=k;K.shadowColor='rgba(0,0,0,.35)';K.shadowBlur=18;K.shadowOffsetY=6;K.fillStyle='#fffaf0';K.beginPath();K.roundRect(x0-30,y-45,w+60,90,18);K.fill();K.shadowColor='transparent';let x=x0;for(const [q,r] of P){K.fillStyle=r?'#d3122f':'#15132b';K.fillText(q,x,y+2);x+=K.measureText(q).width}K.restore()}
function marca(K){/* pedido de pipo, 2 ene: la mitad de chica y debajo de las letras, como en los videos que mando; otra arriba a la izquierda. Transparente, que se lea sin tapar */K.save();K.filter='none';K.globalCompositeOperation='source-over';K.textBaseline='alphabetic';K.shadowColor='rgba(0,0,0,.6)';K.shadowBlur=5;K.fillStyle='#fff';K.font='800 24px Montserrat';K.globalAlpha=.7;K.textAlign='left';K.fillText('@loqueteibaacontar',52,W>H?70:286);K.font='800 35px Montserrat';K.globalAlpha=.62;K.textAlign='center';K.fillText('@loqueteibaacontar',W/2,W>H?H*.97:H*.7825+12);K.restore()}
