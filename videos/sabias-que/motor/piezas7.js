// Piezas de la octava tanda
const piso=(co,y=1490)=>{RR(-W,y,W*3,1000,0,co);RR(-W,y,W*3,16,0,mz(co,'#ffffff',.2))};
// corazon al que le falta un pedazo; k 0 = falta, 1 = ya crecio (el pedazo nuevo brota desde la orilla)
const _MOR=[[4,-90],[12,-44],[2,-30],[19,-20],[13,-4],[36,0],[44,14],[100,6],[100,-90]];
function corMor(x,y,s,k,{lat=0,nuevo='#ff6f86',a=1,guia=1}={}){if(s<=0)return;const cam=()=>{c.beginPath();_MOR.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath()};G(x,y,0,s*(1+.05*lat),()=>{
  c.save();c.beginPath();c.rect(-200,-200,400,400);_MOR.slice().reverse().forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();c.clip('evenodd');corazon(0,0,1);c.restore();
  c.save();cam();c.clip();if(k<1&&guia){c.setLineDash([9,8]);T(COR,'rgba(255,255,255,.8)',5);c.setLineDash([])}if(k>0){c.beginPath();c.arc(14,-12,2+92*k,0,TAU);c.clip();corazon(0,0,1);c.globalAlpha=.6*(1-ss(.8,1,k));F(COR,nuevo)}c.restore()},{a})}
// el pedazo suelto
const pedazo=(x,y,s,r=0,a=1)=>G(x,y,r,s,()=>{c.save();c.translate(-32,34);c.beginPath();_MOR.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();c.clip();corazon(0,0,1);c.restore()},{a});
// avion de papel, mira a la derecha
const avion=(x,y,s,r=0,co='#ffffff')=>G(x,y,r,s,()=>{F('M-70,-46 L86,0 L-70,46 L-40,0Z',co);F('M-40,0 L86,0 L-70,46Z',mz(co,'#5a78b8',.32));F('M-40,0 L-52,52 L-14,18Z',mz(co,'#3a5090',.5))});
const estela=(x0,y0,x1,y1,al,u,col='rgba(255,255,255,.7)')=>{c.save();c.setLineDash([4,26]);c.beginPath();for(let i=0;i<=24;i++){const v=u*i/24,X=lp(x0,x1,v),Y=lp(y0,y1,v)-al*Math.sin(Math.PI*v);i?c.lineTo(X,Y):c.moveTo(X,Y)}T2(col,10);c.restore()};
// hoja de compartir: telefono con el video (dib) y el boton que se toca en t0; nom = a quien
function manda8(x,y,s,rot,t,t0,dib,nom,{co='#e8384f',cara}={}){const k=pop(t0,t,.25);tel(x,y,s,rot,()=>{dib();c.fillStyle='rgba(12,10,34,.35)';c.fillRect(-102,-198,204,396);RR(-94,58,188,150,22,'#fffaf0');G(-54,104,0,1,()=>{O(0,0,30,30,'#dfe4f6');c.save();c.beginPath();c.arc(0,0,29,0,TAU);c.clip();if(cara)cara();else busto(0,8,.17,{parte:'cabeza',boca:.4});c.restore()});c.font=MON(24,900);texto(nom,-16,112,24*Math.min(1,102/c.measureText(nom).width),'#17122b',{al:'left'});RR(-82,146,164,42,21,k>0?'#1fa35b':co);texto(k>0?'ENVIADO':'ENVIAR',0,175,23,'#fff');if(t>=t0-.12&&t<t0+.3){c.beginPath();c.arc(0,167,20+140*li(t0-.05,t0+.3,t),0,TAU);T2(`rgba(255,255,255,${1-li(t0-.05,t0+.3,t)})`,8)}},{luzp:.6})}
// hoja de calendario con numero grande
const calen=(x,y,s,arr,num,{co='#d8324a',r=0}={})=>G(x,y,r,s,()=>{c.shadowColor='rgba(10,6,30,.3)';c.shadowBlur=20;c.shadowOffsetY=8;RR(-150,-150,300,320,26,'#fffaf0');c.shadowColor='transparent';RR(-150,-150,300,92,[26,26,0,0],co);for(const l of[-1,1])RR(l*80-9,-184,18,62,9,'#5a5470');texto(arr,0,-86,50,'#fff');texto(num,0,96,num.length>2?116:150,'#17122b')});
