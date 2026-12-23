// Linea de tiempo de MADE BY CLAUDE en pulsos de la cancion (90 por minuto: cada pulso son 20 cuadros).
// 0-32 = el formato del ano, igual que la referencia | 32-64 = lo que ya hizo (videos oficiales) | 64-81.5 = el cierre de la referencia
export const PULSO=2/3,B=n=>n*PULSO;
export const E={uno:0,dos:4,dosuno:8,tres:12,tresmedio:15,tressiete:18,cuatro:20,opus45:22,cinco:24,opus55:26,opus56:27,chat:29,
 marte:32,robots:40,lento:48,bosque:52,puente:58,codigo:64,galaxia:67.25,editor:72,tramo:73.5,exporta:75,logo:76,negro:79,fin:80,sale:81.5};
for(const k in E)E[k]=B(E[k]);
// cortes de adentro del bloque de videos oficiales (en pulsos)
export const CLIPS=[34,35,37,38,39,41,42,44,45,47,49,50,51,53,54,55,56,57,60,61,62,63].map(B);
export const X={pill1:B(6),pill2:B(10),pasa:B(16),golpe:B(27),escribe:[B(29.25),B(30.55)],clic:B(30.9),piensa:B(31),teclas:[B(64.1),B(67)],junta:B(69),apaga:B(70.7),exp:[B(75),B(75.9)],nombre:B(77),firma:B(80.25)};
export const CORTES=[...new Set([...Object.values(E),...CLIPS,X.pill1,X.pill2])].sort((a,b)=>a-b);
export const plano=t=>{let i=0;while(i<CORTES.length-2&&t>=CORTES[i+1]-1e-4)i++;return[CORTES[i],CORTES[i+1]-1e-3]};
if(typeof process!='undefined'&&process.argv?.[1]?.endsWith('tiempos.mjs'))console.log(JSON.stringify({PULSO,E,CLIPS,X}));
