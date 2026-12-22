import {Out,post,postReset,cl,cam,W,H} from './motor.js';
const q=new URLSearchParams(location.search),sc=+(q.get('sc')||1);await Promise.all([700,800].map(w=>document.fonts.load(w+' 46px Inter')));
const out=new Out(sc);document.body.append(out.c);
import {tramos,listo,rapidas} from './guion.js';await listo;
window.frame=(t,N)=>{const s=tramos.find(s=>t>=s[0]-1e-6&&t<s[1]-1e-6)||tramos.at(-1);postReset();const n=N||(rapidas.some(r=>t>=r[0]&&t<r[1])?22:s[3]||4);out.frame(d=>s[2](cl(t+d*(post.shutter)/30,s[0],s[1]-1e-3)),n,t);return out.c.toDataURL('image/jpeg',.96)};
window.ready=1;
