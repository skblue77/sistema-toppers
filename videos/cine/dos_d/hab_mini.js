// miniaturas de «7 habitos» (1920x1080)
const gordoH=(s,x,y,z,col,b='#1a0f2a',g=34,r=0)=>G(x,y,r,1,()=>{tx(s,8,14,z,b,{borde:b,g:g+8});tx(s,0,0,z,col,{borde:b,g})});
function n1(){const t=.6;cam({z:1});LL(0,0,0,1080,[[0,'#2b1bb0'],[1,'#7a1fd0']]);for(let i=0;i<22;i++)G(560,620,i*TAU/22,1,()=>F('M0,0 L2300,-160 L2300,160Z',i%2?'rgba(255,255,255,.12)':'rgba(255,255,255,.03)'));luz(520,560,820,'255,220,120',.65);
 conLuz(()=>G(330,1010,0,1.26,()=>{for(let i=7;i>=2;i--){const j=7-i,u=(i-2)/5;bloque(i,lp(-6,86,u*u)+(i%2?8:-8),-(i-1)*104-26,1,lp(.02,.16,u))}}),{bordes:[[-9,-7,'#fff2c0',.7,6]]});
 conLuz(()=>G(790,985,.10,1.42,()=>{bloque(1,0,0,1,0)}),{bordes:[[-9,-7,'#fff2c0',.7,6]]});
 for(let i=0;i<4;i++)T(`M${470-i*4},${925+i*38} l-${90-i*14},${-6+i*3}`,'#ffe83a',12);
 conLuz(()=>persona2h(1500,1290,1.78,{t,ab:1.3,mira:[-.85,.35],cara:-.3,boca:'oh',alza:1.5,cejas:.7,rubor:.3,brazos:[[[-66,-168],[-150,-150],[-108,-268]],[[66,-168],[150,-150],[112,-262]]],encima:[0,1]}),{bordes:[[-12,8,'#ffe9a0',.95,7],[10,8,'#ffc0f0',.7,7]]});
 gordoH('NO TE SALTES',1262,132,152,'#ffffff','#1a0f2a',36,-.015);gordoH('EL 1',880,420,330,'#ffe83a','#1a0f2a',42,-.05);return{brillo:.16,vin:.25}}
const persona2h=(x,y,s,o)=>G(x,y,0,s,()=>persona('nilo',o));
function n2(){const t=.6;cam({z:1});R(0,0,W,H,0,'#2a1a48');const cu=(x0,w,d,P,des)=>{c.save();c.beginPath();c.rect(x0,0,w,H);c.clip();depa(x0+w/2+(d?40:-40),640,1.85,t,{w:d?0.02:1,d:0,P,des,lam:d?0:1});c.restore()};c.save();c.filter='blur(5px)';cu(0,940,1,0,.8);cu(980,940,0,7,0);c.restore();c.fillStyle='rgba(14,16,60,.35)';c.fillRect(0,0,940,H);luz(1450,520,760,'255,190,90',.45);R(940,0,40,H,0,'#ffffff');
 conLuz(()=>persona2h(430,1270,1.9,{t,q:QB,ab:.6,mira:[.1,.7],baja:.6,cejas:1,boca:'triste',ojeras:1,revuelto:1,cab:.09,brazos:[[[-66,-168],[-120,-90],[-96,-10]],[[66,-168],[120,-90],[96,-10]]]}),{amb:'#8fa0d0',bordes:[[-10,8,'#a8c0ff',.8,7]]});
 conLuz(()=>persona2h(1490,1270,1.9,{t,ab:1.15,mira:[-.1,-.1],boca:'feliz',alza:1,rubor:.5,brazos:[[[-66,-168],[-150,-190],[-150,-330]],[[66,-168],[150,-190],[150,-330]]],encima:[0,1]}),{bordes:[[-10,8,'#fff6c8',.95,7],[10,8,'#fff6c8',.9,7]]});
 gordoH('7',960,660,640,'#ffe83a','#1a0f2a',42,0);gordoH('TÚ, EN UN AÑO',960,140,190,'#ffffff','#1a0f2a',38,-.012);return{brillo:.16,vin:.25}}
function miniH(i){TT=.6;c=K;K.setTransform(1,0,0,1,0,0);K.globalAlpha=1;K.globalCompositeOperation='source-over';acabado(K,3,[n1,n2][i]());return Q.toDataURL('image/png')}
