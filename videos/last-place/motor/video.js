import {Out,post,postReset,cl,cam} from './motor.js';import {guion,plano,pulso} from './tiempos.mjs';import {cargaFuentes,pinta,cajas} from './textos.js';
const q=new URLSearchParams(location.search),sc=+(q.get('sc')||1);await cargaFuentes();
const out=new Out(sc);out.pinta=pinta;document.body.append(out.c);
const {tramos,listo,rapidas}=await import(q.get('g')||'./guion.js');await listo;
// t = segundo del video; las escenas reciben su propio tiempo (guion). El pulso de la cancion empuja un poco el lente
window.frame=(t,N)=>{const g=guion(t),s=tramos.find(s=>g>=s[0]-1e-6&&g<s[1]-1e-6)||tramos.at(-1),[pa,pb]=plano(g);s[4]&&s[4](out,g);postReset();const n=N||(rapidas.some(r=>t>=r[0]&&t<r[1])?24:s[3]||4);out.frame(d=>{const v=t+d*(post.shutter)/30,r=s[2](cl(cl(guion(v),pa,pb),s[0],s[1]-1e-3)),p=pulso(v);if(p>.01){cam.fov=2*Math.atan(Math.tan(cam.fov*Math.PI/360)/(1+.026*p))*360/Math.PI/2;cam.updateProjectionMatrix()}return r},n,t);return out.c.toDataURL('image/jpeg',.96)};
window.textos=()=>cajas.map(c=>({...c}));window.guion={hora:guion,tramos:tramos.map(s=>[s[0],s[1],s[2].name])};
window.ready=1;
