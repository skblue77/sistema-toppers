import {Out,post,postReset,cl,F} from './motor.js';import {plano} from './tiempos.mjs';
const q=new URLSearchParams(location.search),sc=+(q.get('sc')||1);
await Promise.all([F.t(40,800),F.t(40,500),F.t(40,600),F.s(40,500),F.s(40,700),F.s(40,400),F.i(40),F.m(40),F.m(40,700)].map(f=>document.fonts.load(f,'Claude 1·×')));
globalThis.__sc=2*sc;const out=new Out(sc);document.body.append(out.c);
const {tramos,listo}=await import(q.get('g')||'./guion.js');await listo;
// t = segundo del video. Cada escena recibe el tiempo ya recortado a su plano: el desenfoque nunca mezcla dos planos
window.frame=async(t,N)=>{const s=tramos.find(s=>t>=s[0]-1e-6&&t<s[1]-1e-6)||tramos.at(-1),[pa,pb]=plano(t);postReset();if(s[4])await s[4](t);out.frame(d=>s[2](cl(cl(t+d*post.shutter/30,pa,pb),s[0],s[1]-1e-3)),N||(t-pa<.24||pb-t<.22?Math.max(14,s[3]):s[3])||6,t);return out.c.toDataURL('image/jpeg',.96)};
window.guion={tramos:tramos.map(s=>[s[0],s[1],s[2].name])};window.ready=1;
