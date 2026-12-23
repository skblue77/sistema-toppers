import * as M from '../motor.js';import {V,C,cam,shot,post,ss,lp,TAU} from '../motor.js';import * as W from '../cancha.js';import {S,env} from '../cancha.js';import * as ES from '../estadio.js';import * as CA from '../calle.js';import * as L from '../elenco.js';import {Q,TODOS,pon,eti} from '../elenco.js';import * as F from '../futbol.js';import {lugar,refl,enfoca,pre,ZP} from './comun.js';
// 0: el estadio, varias vistas
export function a(t){lugar('estadio');ES.luz([1,1,1,1]);ES.anima(t,{an:t%4>2?1:.2,br:1,pan:'cinco'});const v=t|0;
 if(v==0){const c=Q.D;c.at(14,0,0,Math.PI);pon(c,F.parado(),t);W.balones[0].set(V(13.4,W.RB,.2));enfoca(V(14,0,0),4);shot(V(12,3.2,0),9,42,-Math.PI/2+.0,.02);W.hojas.set(V(15,0,0),t)}
 if(v==1){TODOS.forEach((k,i)=>{const c=Q[k];c.at(18-i*1.4,0,-2+i*.7,Math.PI);pon(c,F.corre(t*2+i*.3),t)});enfoca(V(15,0,0),5);shot(V(15,2,0),7.4,34,.35,.03);W.hojas.set(V(15,0,0),t)}
 if(v==2){const c=Q.D;c.at(ES.BANCA.x,0,ES.BANCA.z,-Math.PI/2);pon(c,F.sentado(t),t);enfoca(ES.BANCA.clone(),4);shot(V(ES.BANCA.x+.4,1.2,ES.BANCA.z),3.6,30,.35,.03);W.hojas.set(V(33,0,-20),t);ES.tablero.visible=true;ES.tablero.position.set(ES.BANCA.x+1.4,1.6,ES.BANCA.z+1);ES.tablero.p.material.map=ES.TAB.cinco}
 if(v==3){ES.tunel.visible=true;const c=Q.D;c.at(ES.TUN.x,0,ES.TUN.z+2.5,-Math.PI/2);pon(c,F.parado({hrr:[.12,1.95,-.22]}),t);c.mano.R.ver(true,Math.PI/2);enfoca(V(24,0,-22),4);shot(V(24,1.5,-22.5),3.2,42,Math.PI,.0);W.hojas.set(V(24,0,-18),t)}
 if(v==4){ES.confeti.set(t,V(14,4,0));enfoca(V(14,0,0),4);shot(V(30,6,0),34,46,-.9,.10);W.hojas.set(V(14,0,0),t)}
 return{scene:S,pre}}
export function b(t){const v=(t-10)|0;lugar('calle');CA.luzCalle(v==1?0:1);const n=L.NINO;n.at(-.1,0,.3,v==0?mirar(V(-.1,0,.3),CA.PUERTA):.6);pon(n,F.parado({hrr:[.12,2.0,-.16]}),t);n.mano.R.ver(true,Math.PI/2);const m=L.MAMA;m.at(CA.PUERTA.x-.05,CA.PUERTA.y,CA.PUERTA.z+.1,Math.PI+.5);pon(m,F.parado(),t);W.balones[0].set(V(.4,W.RB,.6));enfoca(V(.4,.6,0),3.2);
 if(v<2)shot(V(.8,1.6,0),4.6,34,.15,.03);else shot(V(0,2.4,0),9,34,-.2,.05);return{scene:S,pre}}
const mirar=(c,q)=>Math.atan2(-(q.z-c.z),q.x-c.x);
