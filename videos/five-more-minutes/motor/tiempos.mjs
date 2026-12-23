// Linea de tiempo unica de FIVE MORE MINUTES. La leen las escenas (navegador) y la banda sonora (node tiempos.mjs > ../audio/tiempos.json)
// Todo se mide en pulsos de la cancion: P(n) = los dias en que se van yendo, V(n) = vuelve el ritmo (se prende la luz), R(n) = el gol.
// Entre P y V hay MUDO segundos sin musica; entre V(31) y R(0) hay AIRE segundos: la chilena en camara lenta.
export const PULSO=35/60,G0=2.9,MUDO=14.6,AIRE=4.0;
export const P=n=>G0+PULSO*n,S0=P(28),V0=S0+MUDO,V=n=>V0+PULSO*n,R0=V(31)+AIRE,R=n=>R0+PULSO*n,FIN=R(22)+1.41667;
export const E={base:0,salida:P(0),motiv:P(4),talent:P(10),excusas:P(16),ego:P(21.5),
 solo:S0,velador:S0+3.15,cinco:S0+5.65,calle:S0+7.95,duda:S0+12.55,
 m1:V(0),m2:V(2),m3:V(4),m4:V(6),
 estadio:V(8),fM:V(10),fT:V(11.5),fX:V(13),fE:V(14.5),banca:V(16),tablero:V(20),jugada:V(24.5),aire:V(31),
 gol:R(0),red:R(1.5),pasto:R(4),festejo:R(6.5),tunel:R(9),vacio:R(12),todos:R(16),negro:R(21),fin:FIN};
// instantes que comparten imagen y sonido
export const X={
 silbato:.12,nombres:[.55,.85,1.15,1.45,1.75],      // silbatazo final; cada nombre de la espalda se prende
 tiros:[1.5,1.75,2,2.25,2.6].map(P),                // los cinco disparan a gol
 sienta:P(6.2),apagaM:P(9.75),                      // MOTIVATION se sienta | se apaga su reflector
 trucos:[10.5,11,11.5,12,12.5].map(P),tiroT:P(14.4),apagaT:P(15.5),
 rayo:P(16),paraguas:P(17),apagaX:P(21),
 flash:[22,22.5,23,24,24.5,25].map(P),apagaE:P(27),
 brinca:S0+1.35,falla:S0+1.75,cae:S0+2.15,            // la chilena que no sale
 vete:S0+3.35,mano:S0+5.95,nino:S0+8.1,foco:S0+9.75,brincaN:S0+10.75,caeN:S0+11.35,
 prende:V(0),
 caida1:V(3.1),caida2:V(5.1),pega:V(7.5),
 roba:V(14.0),vuela:V(15),                          // EGO tira a la tribuna (micro-silencio)
 listo:V(16.4),parate:V(18),alza:V(20.25),mas5:V(20.6),guarda:V(23),
 pases:[24.7,26.0,27.3,28.5,30.0].map(V),           // robo, pase, regate, pase, centro
 despega:V(31)+1.35,contacto:R(0),entra:R(1.0),suelo:R(4.0),
 nadie:R(1.9),todosv:R(6.3),dedos:R(9.6),
 luces:[12.5,13,13.5,14].map(R),vete2:R(12.7),salen:[16,16.75,17.5,18.25].map(R),cinco2:R(16.6),
 apagon:R(21),pregunta:R(21.05),para:R(22)};
X.recu=[2.05,2.42,2.79,3.18].map(q=>V(31)+q);              // la misma chilena en otros lugares: lluvia, nieve, calle y otra vez el estadio
export const CORTES=[...new Set([...Object.values(E),...X.recu])].sort((a,b)=>a-b);
// el desenfoque de movimiento nunca mezcla dos planos
export const plano=t=>{let i=0;while(i<CORTES.length-2&&t>=CORTES[i+1]-1e-6)i++;return[CORTES[i],CORTES[i+1]-1e-3]};
// el pulso que se ve: la camara respira con cada golpe mientras hay ritmo. 0..1
export const pulso=t=>{const o=(q,a,b)=>{if(q<a||q>=b)return 0;const f=(q-Math.floor(q+1e-6))*PULSO;return Math.exp(-f*8.5)},A=(t-G0)/PULSO,B=(t-V0)/PULSO,Q=(t-R0)/PULSO;return Math.max(.8*o(A,0,15),.8*o(A,16,27),o(B,0,15),o(B,16,30.9),o(Q,0,15),.8*o(Q,16,21),.9*o(Q,22,23))};
if(typeof process!='undefined'&&process.argv?.[1]?.endsWith('tiempos.mjs'))console.log(JSON.stringify({PULSO,G0,MUDO,AIRE,S0,V0,R0,FIN,E,X}));
