// banco de pruebas del circuito
import * as M from '../motor.js';import {T,V,C,cam,post,shot,cl,lp} from '../motor.js';import {Auto,Futuro,YO,RIV} from '../autos.js';import * as P from '../pista.js';
const A=new Auto(P.G,P.env,YO),Z=new Futuro(P.G,P.env),R=Object.entries(RIV).map(([k,v])=>new Auto(P.G,P.env,v));
const pon=(c,s,o,x={})=>c.set(P.pos(s,o,0),P.rumbo(s)+(x.d||0),{giro:s,...x});
const mira=(s,o,y,s2,o2,y2,fov)=>{const a=P.pos(s,o,y),b=P.pos(s2,o2,y2);cam.fov=fov;cam.position.copy(a);cam.up.set(0,1,0);cam.lookAt(b);cam.updateProjectionMatrix();cam.updateMatrixWorld()};
const V_=[()=>{pon(A,-8,-3);pon(Z,-60,3);R.forEach((r,i)=>pon(r,-16-i*8,i%2?-3:3));mira(-17,-2.2,2.6,20,0,2.2,60);P.luz5(3);return 0},
 ()=>{pon(A,60,0);pon(Z,40,3);R.forEach((r,i)=>pon(r,45-i*9,i%2?-2:2));mira(60,12,1.6,60,0,.7,42);return 0},
 ()=>{pon(A,300,0);pon(Z,290,3.4);R.forEach((r,i)=>pon(r,280-i*9,i%2?-2:2));mira(308,1.2,.9,298,.6,.8,52);return 0},
 ()=>{const s=P.CURVAS.ultima+40;pon(A,s,2);pon(Z,s-3,-2.4);R.forEach((r,i)=>pon(r,s-30-i*9,i%2?-2:2));mira(s-16,1,9,s+8,1,0,55);return 0},
 ()=>{pon(A,760,-2);pon(Z,745,2);R.forEach((r,i)=>pon(r,735-i*9,i%2?-2:2));mira(748,-1.0,1.9,775,-1,1.2,60);return .5},
 ()=>{pon(A,80,0);pon(Z,60,3);R.forEach((r,i)=>pon(r,40-i*9,i%2?-2:2));mira(94,-1.5,.7,70,.5,1.4,50);return 1},
 ()=>{pon(A,-20,0);pon(Z,-60,3);R.forEach((r,i)=>pon(r,-50-i*9,i%2?-2:2));mira(-75,0,46,60,0,0,50);return 0},
 ()=>{pon(A,-20,0);pon(Z,-60,3);R.forEach((r,i)=>pon(r,-50-i*9,i%2?-2:2));mira(-75,0,46,60,0,0,50);return 1}];
export function banco(t){const i=Math.round(t);P.luz5(0);const k=V_[i%V_.length]();P.clima(k);Object.assign(post,{bloom:.5,bt:.85,vig:.45,ca:.4,grain:.015});return{scene:P.S,refl:P.refl,pre:P.tam}}
