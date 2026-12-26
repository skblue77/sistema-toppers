// final2_comun.js: piezas que usan los finales de final2_9.js y final2_10.js
const noche=(n,co='14,16,58')=>{c.fillStyle=`rgba(${co},${.62*n})`;c.fillRect(-W,-600,W*3,3200)};
const tabla=(tx,co='#c98a4a',px=84)=>{for(const l of[-1,1])RR(l*150-14,60,28,300,8,'#7a5030');RR(-280,-110,560,220,22,co,'#6a4226',12);for(const[x,y]of[[-250,-80],[250,-80],[-250,80],[250,80]])O(x,y,9,9,'#5a3a22');tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.05+px*.35,px,'#fffaf0'))};
const nube9=(tx,co='#fffaf0',ct='#2a2748',px=84)=>{F('M-90,110 L-150,220 L10,120Z',co);RR(-280,-130,560,260,70,co);tx.forEach((z,i)=>texto(z,0,(i-(tx.length-1)/2)*px*1.1+px*.35,px,ct))};
