import {Out,post,postReset,cl} from './motor.js';import {cargaFuentes,pinta,cajas} from './textos.js';
const q=new URLSearchParams(location.search),sc=+(q.get('sc')||1);await cargaFuentes();
const out=new Out(sc);out.pinta=pinta;document.body.append(out.c);
const {tramos,listo,rapidas}=await import(q.get('g')||'./guion.js');await listo;
window.frame=(t,N)=>{const s=tramos.find(s=>t>=s[0]-1e-6&&t<s[1]-1e-6)||tramos.at(-1);s[4]&&s[4](out,t);postReset();const n=N||(rapidas.some(r=>t>=r[0]&&t<r[1])?24:s[3]||4);out.frame(d=>s[2](cl(t+d*(post.shutter)/30,s[0],s[1]-1e-3)),n,t);return out.c.toDataURL('image/jpeg',.96)};
window.textos=()=>cajas.map(c=>({...c}));window.guion={tramos:tramos.map(s=>[s[0],s[1],s[2].name])};
window.ready=1;
