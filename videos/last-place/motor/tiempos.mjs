// Linea de tiempo unica de LAST PLACE. La leen las escenas (navegador) y la banda sonora (node tiempos.mjs > ../audio/tiempos.json)
//
// Hay dos relojes:
//   guion  las escenas estan animadas en su propio tiempo (E, Q, R, BEAT, BAR, X). No depende de ninguna cancion.
//   video  lo que se ve y se oye. ANCLAS dice en que pulso de la CANCION cae cada momento del guion.
// Para cambiar de cancion o mover un golpe solo se tocan PULSO, G0, V0 y ANCLAS: la animacion, los motores y los efectos se acomodan solos.

// ---------- guion ----------
export const BEAT=.3875,BAR=4*BEAT;
export const G1=2.2;
export const Q=n=>G1+BAR*n;            // toma n de la primera parte
export const E={grilla:0,salida:G1,lider:Q(2),espejo:Q(3),rival:Q(4),caida:Q(6),trompo:Q(9),ultimo:19.35,cabina:22.35,carton:26.0,llaves:30.2,costura:35.7,nota:41.4,radio:44.7,enciende:47.9+1/60};
export const R0=E.enciende+BAR,R=n=>R0+BAR*n;   // toma n de la remontada
Object.assign(E,{arranca:R0,pasa:R(2),muro:R(5),duelo:R(6),meta:R(10),trofeo:R(12),cierre:R(15),fin:R(18)+1.45});
export const X={luces:[.22,.60,.98,1.36,1.74]};

// ---------- video: la cancion ----------
export const PULSO=35/60;              // 102.86 pulsos por minuto: dos pulsos son 35 cuadros exactos (la cancion original va a 102.54)
export const G0=2.2,V0=49.7;           // pulso 0 de la carrera (se apagan las luces) y pulso 0 de la remontada (VUELVE el ritmo)
export const P=n=>G0+PULSO*n,V=n=>V0+PULSO*n,FIN=V(53)+1.55-2/60;
const F=E.trofeo+6*BEAT,m=1/30;
export const ANCLAS=[   // cada linea es una toma: [segundo del guion, segundo del video]
 [[0,0],...X.luces.map((s,i)=>[s,P(-3.5+i/2)]),[E.salida,P(0)]],                         // cada luz roja, un golpe; despues aguanta
 [[E.salida,P(0)],[E.lider,P(5)]],
 [[E.lider,P(5)],[E.lider+.25,P(5.5)],[E.espejo,P(7.5)]],                                // P1
 [[E.espejo,P(7.5)],[E.rival,P(10)]],
 [[E.rival,P(10)],[Q(5),P(13)]],
 [[Q(5),P(13)],[Q(5)+.97,P(15)],[E.caida,P(16)]],                                        // el reloj 0:00; el susto cae en el silencio
 [[E.caida,P(16)],[E.caida+.44,P(16.5)],[Q(7),P(18.5)]],                                 // GOLPE: TOO LATE lo pasa. P2
 [[Q(7),P(18.5)],[Q(7)+.87,P(20)],[Q(7)+1.15,P(20.5)],[Q(8),P(21)]],                     // P3, P4
 [[Q(8),P(21)],[Q(8)+.475,P(22)],[Q(8)+.675,P(22.25)],[Q(8)+1.425,P(23.5)],[E.trompo,E.trompo+m]],   // P5 ... P11
 [[E.trompo,E.trompo+m],[E.enciende,E.enciende+m]],                                      // del trompo a la radio: sin ritmo, a su propio paso
 [[E.enciende,E.enciende+m],[E.enciende+.86,V(-1.5)],[R(0),V(0)]],
 [[R(0),V(0)],[R(1),V(3)]],
 [[R(1),V(3)],[R(2),V(5)]],
 [[R(2),V(5)],[R(2)+.93,V(7)],[R(3),V(8)]],                                              // PRESSURE se rompe
 [[R(3),V(8)],[R(3)+.70,V(9)],[R(4),V(10)]],                                             // DOUBT
 [[R(4),V(10)],[R(4)+.88,V(12)],[R(5),V(13)]],                                           // FEAR
 [[R(5),V(13)],[R(5)+.36,V(13.5)],[R(5)+.74,V(14)],[R(6),V(16)]],                        // el muro: pasan los dos
 [[R(6),V(16)],[R(7),V(18)]],
 [[R(7),V(18)],[R(7)+2*BEAT,V(19)],[R(7)+3*BEAT,V(20)],[R(8),V(21)]],                    // se miran | 0:00 | 0:01
 [[R(8),V(21)],[R(8)+.45,V(22)],[R(8)+.45+3/3.2,V(23.5)],[R(9),V(24)]],                  // cuatro reducciones, una por medio pulso
 [[R(9),V(24)],[R(9)+BEAT,V(25)],[E.meta-BEAT,V(27.25)],[E.meta,V(28)]],                 // NEVER | silencio
 [[E.meta,V(28)],[E.meta+.30,V(29)],[R(11),V(31)]],                                      // META | P1
 [[R(11),V(31)],[E.trofeo,V(34)]],
 [[E.trofeo,V(34)],[F,V(38)]],
 [[F,V(38)],[F+1.02,V(40)],[E.cierre,V(43)]],                                            // foto | se vuelve dibujo
 [[E.cierre,V(43)],[R(17),V(49)],[E.fin,FIN]]];                                          // SO YOU WOULD NEVER GIVE UP
// dentro de cada toma el paso cambia suave (cubica monotona): nunca hay un tiron, y los cortes caen exactos
const cub=(L,k)=>{const x=L.map(a=>a[1-k]),y=L.map(a=>a[k]),h=x.slice(1).map((v,i)=>v-x[i]),d=h.map((v,i)=>(y[i+1]-y[i])/v),n=x.length,p=[d[0]];for(let i=1;i<n-1;i++){const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1];p.push((a+b)/(a/d[i-1]+b/d[i]))}p.push(d[n-2]);
 return{a:x[0],b:x[n-1],f:t=>{let i=0;while(i<n-2&&t>=x[i+1])i++;const s=(t-x[i])/h[i],q=1-s;return n==2?y[0]+(t-x[0])*d[0]:y[i]*(1+2*s)*q*q+p[i]*h[i]*s*q*q+y[i+1]*s*s*(3-2*s)-p[i+1]*h[i]*s*s*q}}};
// cortes de camara dentro de una toma: el desenfoque de movimiento nunca mezcla dos planos
const CORTES=[...ANCLAS.map(L=>L[0][0]),Q(5)+.97,E.enciende+.86,R(7)+2*BEAT,R(7)+3*BEAT,E.meta-BEAT,E.fin].sort((a,b)=>a-b);
export const plano=g=>{let i=0;while(i<CORTES.length-2&&g>=CORTES[i+1]-1e-6)i++;return[CORTES[i],CORTES[i+1]-1e-3]};
const ida=ANCLAS.map(L=>cub(L,0));
export const guion=t=>{for(const c of ida)if(t<c.b-1e-9)return c.f(Math.max(t,c.a));return E.fin};   // video -> guion
export const video=g=>{let a=0,b=FIN;for(let i=0;i<44;i++){const c=(a+b)/2;guion(c)<=g+1e-9?a=c:b=c}return a};   // guion -> video
// el pulso que se ve: la camara respira con cada golpe de la cancion mientras hay ritmo. 0..1
export const pulso=t=>{const o=(q,a,b)=>{if(q<a||q>=b)return 0;const i=Math.floor(q+1e-6),f=(q-i)*PULSO;return Math.exp(-f*8.5)},A=(t-G0)/PULSO,B=(t-V0)/PULSO;
 return Math.max(.75*o(A,0,15.2),.75*o(A,16,23.9),.38*(A>=0&&A<15.2||A>=16&&A<23.9?o(A*2%2,1,2):0),o(B,0,15.2),o(B,16,27.2),.8*o(B,28,39.9),.7*o(B,49,52.2),.9*o(B,53,54))};
if(typeof process!='undefined'&&process.argv?.[1]?.endsWith('tiempos.mjs')){const W=[];for(let i=0;i<=Math.round(FIN*120);i++)W.push(+guion(i/120).toFixed(5));console.log(JSON.stringify({BEAT,BAR,G1,R0,E,X,PULSO,G0,V0,FIN,ANCLAS,W}))}
