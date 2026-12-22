// Linea de tiempo unica del video: la leen las escenas (navegador) y la banda sonora (node tiempos.mjs > ../audio/tiempos.json)
export const BEAT=.58547;              // 102.48 pulsos por minuto (el bucle de 16 pulsos dura 9.3675 s)
export const E={                       // inicio de cada escena, en segundos
 lucha:0,cuarto:12*BEAT,mama:12.40,papa:15.60,espaldas:18.95,telefono:21.35,dios:24.35,luz:28.65,cordones:35.75,perilla:36.65,carrera:37.35};
export const Q=n=>E.carrera+.27+BEAT*n; // pulso n contado desde el primer golpe fuerte del regreso
Object.assign(E,{flexiones:Q(7.55),pesas:Q(11.55),cocina:Q(15),regreso:Q(19.55),atrapa:Q(27),subida:Q(28),cima:Q(43),cierre:Q(56),fin:Q(56)+1.8});
// sucesos: el instante exacto de cada golpe. La animacion y el sonido usan los mismos numeros
export const X={
 tiron:9*BEAT,cama:E.cuarto+.2,hojas:[8.30,9.08,9.86,10.64],
 toc:[12.783,12.95,13.117],plato:14.95,
 zapatos:15.92,palma:17.95,
 llanto:[19.3,19.65,19.95,20.4,20.75],envio:20.70,llega:21.12,
 vibra:21.55,muere:23.70,
 suelta:24.62,dios:25.05,ayuda:26.55,lagrima:27.35,
 lagrimaSeca:E.luz+5.0,toque:E.luz+1.8,venda:E.luz+2.05,hijo:E.luz+3.0,ojos:E.luz+3.45,porque:E.luz+5.95,agarre:E.luz+6.25,
 cordon:E.cordones+.56,clic:E.perilla+.30,abre:E.perilla+.38,
 bocado:Q(15.8),risa:Q(16),
};
Object.assign(X,{resbala:E.atrapa,sostiene:E.atrapa+.215,amanece:Q(34),abrazo:Q(42.75),aleja:Q(44),digitos:[46,46.5,47,47.5].map(Q),frase:Q(49),rompe:Q(52.5),ahora:Q(54.25),golpe:Q(56),fundido:E.fin-.55,
 manotazo:Q(24),agarra:Q(26.5),fuegos:[48,49.5,51,52,53,54,55,56,56.06,56.12].map(Q)});
if(typeof process!='undefined'&&process.argv?.[1]?.endsWith('tiempos.mjs'))console.log(JSON.stringify({BEAT,E,X,Q0:Q(0)},null,1));
