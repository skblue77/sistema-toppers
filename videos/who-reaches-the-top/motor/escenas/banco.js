import * as M from '../motor.js';import {T,V,C,cl,lp,ss,post,shot,cam} from '../motor.js';import * as P from '../pared.js';import * as L from '../elenco.js';import {Q} from '../elenco.js';import {pose} from '../personajes.js';
const vistas=[[1.57,-.1,7,30],[0,0,7,20],[-.5,.1,9,34],[.4,.12,7,30],[0,-.1,14,40],[.9,.2,6,40]];
export function banco(t){const i=Math.floor(t+1e-6),v=vistas[i%6],u=t*2.1+4;P.luz(0);P.pared(20);P.piso.visible=false;L.apagaTodo();let j=0;
 for(const k of L.TODOS){const c=Q[k],r=L.trepa(u+j*.6,{wx:L.wxDe(c)});L.carril(c,18+[1.6,-.4,.7,-2.2,-1.1][j]+r.y*c.g.scale.x-.27*5,{});c.set(r.p,{eyes:1,cat:1,brow:k=='E'||k=='D'?-1:.4,smile:k=='F'?0:.7,t});L.vive(c,t,{viento:.6});L.tensa(k,c.g.position.y+1.9,t);j++}
 shot(i==3||i==4?V(-.5,Q.E.g.position.y+1,0):V(-.4,19,0),v[2],v[3],v[0],v[1],0,.3,t);for(const k of L.TODOS)L.alumbra(Q[k]);P.cielo(t,20,0);P.copos.set(t,V(-.5,19,.5),.85);
 M.light(P.env,0,L.faroW(Q.E).add(V(0,.6,0)),'#ffd9a0',2.6,.8);Object.assign(post,{bloom:.65,bt:.66,vig:1,dof:0});
 return{scene:P.S,texts:L.TODOS.map(k=>L.eti(Q[k],{z:30}))}}
