// Linea de tiempo unica de LAST PLACE: la leen las escenas (navegador) y la banda sonora (node tiempos.mjs > ../audio/tiempos.json)
export const BEAT=.3875,BAR=4*BEAT;    // 154.84 pulsos por minuto; el compas dura 1.55 s
export const G0=2.2;                   // se apagan las luces: entra la musica
export const Q=n=>G0+BAR*n;            // compas n de la primera parte
export const E={grilla:0,salida:G0,lider:Q(2),espejo:Q(3),rival:Q(4),caida:Q(6),trompo:Q(9),ultimo:19.35,cabina:22.35,carton:26.0,llaves:30.2,costura:35.7,nota:41.4,radio:44.7,enciende:47.9+1/60};
export const R0=E.enciende+BAR,R=n=>R0+BAR*n;   // vuelve el ritmo: el carro YA va acelerando
Object.assign(E,{arranca:R0,pasa:R(2),muro:R(5),duelo:R(6),meta:R(10),trofeo:R(12),cierre:R(15),fin:R(18)+1.45});
export const X={luces:[.22,.60,.98,1.36,1.74]};
if(typeof process!='undefined'&&process.argv?.[1]?.endsWith('tiempos.mjs'))console.log(JSON.stringify({BEAT,BAR,G0,R0,E,X},null,1));
