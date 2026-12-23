import {Out,post,postReset,cl,cam} from './motor.js';import {plano,pulso} from './tiempos.mjs';import {cargaFuentes,pinta,cajas} from './textos.js';
const q=new URLSearchParams(location.search),sc=+(q.get('sc')||1);await cargaFuentes();
const out=new Out(sc);out.pinta=pinta;document.body.append(out.c);
const {tramos,listo}=await import(q.get('g')||'./guion.js');await listo;
// t = segundo del video. El pulso de la cancion empuja un poco el lente
window.frame=(t,N)=>{const s=tramos.find(s=>t>=s[0]-1e-6&&t<s[1]-1e-6)||tramos.at(-1),[pa,pb]=plano(t);postReset();out.frame(d=>{const v=t+d*(post.shutter)/30,r=s[2](cl(cl(v,pa,pb),s[0],s[1]-1e-3)),p=pulso(v);if(p>.01){cam.fov=2*Math.atan(Math.tan(cam.fov*Math.PI/360)/(1+.026*p))*360/Math.PI/2;cam.updateProjectionMatrix()}return r},N||s[3]||4,t);return out.c.toDataURL('image/jpeg',.96)};
window.textos=()=>cajas.map(c=>({...c}));window.guion={tramos:tramos.map(s=>[s[0],s[1],s[2].name])};
window.ready=1;
