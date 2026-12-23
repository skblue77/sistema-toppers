// Linea de tiempo unica de WHO REACHES THE TOP? La leen las escenas (navegador) y la banda sonora (node tiempos.mjs > ../audio/tiempos.json)
// Todo se mide en pulsos de la cancion: P(n) = la competencia, V(n) = la vuelta. En medio, MUDO segundos sin musica.
// Para cambiar de cancion se tocan PULSO, G0 y MUDO; la animacion se acomoda sola.
export const PULSO=35/60,G0=2.2,MUDO=14;
export const P=n=>G0+PULSO*n,V0=P(28)+MUDO,V=n=>V0+PULSO*n,FIN=V(44)+1.3;
const S0=P(28);
export const E={base:0,salida:P(0),orden:P(4),motiv:P(8),talent:P(16),ego:P(21),caida:S0,repisa:S0+2.70,oracion:S0+5.55,luz:S0+9.05,salto:S0+11.45,
 agarra:V(0),sube:V(4),egocae:V(8),disc:V(11),manos:V(16),juntos:V(20),cima:V(24),despierta:V(32),pies:V(37.5),negro:V(44),fin:FIN};
// instantes que comparten imagen y sonido
export const X={
 lamp:[-3.5,-3,-2.5,-2,-1.5].map(P),        // se enciende cada faro y aparece su nombre
 cinco:P(-1),                               // 4:59 -> 5:00
 resbala:P(6),                              // a FAITH se le va un pie
 suelta:P(15),apaga:P(16)-.0333,            // MOTIVATION suelta la cuerda (micro-silencio)
 duerme:P(18),nieve:P(19.5),apagaT:P(20.5), // TALENT
 navaja:P(24.5),corta:P(27),                // EGO saca la navaja | corta (micro-silencio)
 falla:S0+1.02,                             // la mano de DISCIPLINE no llega
 golpe:S0+2.70,muere:S0+4.35,               // cae en la repisa | se le apaga el faro
 dios:S0+5.75,nover:S0+6.55,yosi:S0+9.45,tengo:S0+11.60,paso:S0+11.55,brinca:S0+13.05,
 grieta:V(9.5),rompe:V(10),                 // la cornisa de EGO
 nopuedo:V(11.4),resbalaD:V(15),atrapa:V(16),yotengo:V(16.6),
 nubes:V(21.5),cumbre:V(24),
 alarma:V(31),ojos:V(32),todos:V(32.6),cual:V(38.3),nombres:[40,40.5,41,41.5,42].map(V),saltan:[33.5,34,34.5,35,35.5].map(V),pisa:V(38),para:V(44)};
export const CORTES=[...Object.values(E)].sort((a,b)=>a-b);
// el desenfoque de movimiento nunca mezcla dos planos
export const plano=t=>{let i=0;while(i<CORTES.length-2&&t>=CORTES[i+1]-1e-6)i++;return[CORTES[i],CORTES[i+1]-1e-3]};
// el pulso que se ve: la camara respira con cada golpe mientras hay ritmo. 0..1
export const pulso=t=>{const o=(q,a,b)=>{if(q<a||q>=b)return 0;const f=(q-Math.floor(q+1e-6))*PULSO;return Math.exp(-f*8.5)},A=(t-G0)/PULSO,B=(t-V0)/PULSO;return Math.max(.8*o(A,0,15),.8*o(A,16,27),o(B,0,15),o(B,16,30.9),.7*o(B,32,43),.9*o(B,44,45))};
if(typeof process!='undefined'&&process.argv?.[1]?.endsWith('tiempos.mjs'))console.log(JSON.stringify({PULSO,G0,MUDO,V0,FIN,E,X}));
