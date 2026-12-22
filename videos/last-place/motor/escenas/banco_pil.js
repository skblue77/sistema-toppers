import * as M from '../motor.js';import {T,V,C,cam,post,shot,mat,plane,light,cl,lp} from '../motor.js';import {Cabeza,mama,papa,piloto,nino,carton,Tela,onda,cuadros} from '../piloto.js';import {pose} from '../personajes.js';
const S=new T.Scene();S.background=C('#6a5a6a');const env=M.Env({amb:'#fff0dc',shade:'#8a7298',L:[.35,.8,.6],rim:'#ffc27a',rimD:[-.8,.5,-.3],fog:'#6a5a6a',fn:40,ff:90});env.uGlo={value:C('#fff0cc')};plane(S,80,80,mat(env,'#7a6a78',{soft:1}),[0,0,0],[-Math.PI/2,0,0]);
const K=new Cabeza(S,env),mo=mama(S,env,{eyes:1}),da=papa(S,env,{eyes:1}),pi=piloto(S,env),ni=nino(S,env),ca=carton(S,env),te=new Tela(S,env,.62,.44,cuadros(6,4));
const st=pose({hip:[0,.9,0],lean:.02,fl:[.03,.09,.1],fr:[-.02,.09,-.1],hl:[.1,.85,.28],hrr:[.1,.85,-.28]});
export function banco(t){const i=Math.round(t);const v=i<4;K.g.visible=v;[mo,da,pi,ni].forEach(c=>c.g.visible=!v);ca.visible=!v;te.m.visible=!v;
 if(v){K.g.position.set(0,1,0);K.set({visera:i==2?1:0,blink:i==3?1:0});shot(V(0,1,0),.95,26,[Math.PI/2*-1,-.9,-1.2,0][i],.05)}
 else{da.at(-1.7,0,0,0).set(st,{eyes:1});ni.at(0,.12,0,0).set(pose({hip:[-.35,.42,0],lean:-.12,fl:[.45,.12,.1],fr:[.45,.12,-.1],hl:[.12,.92,.14],hrr:[.12,.92,-.14]}),{eyes:1,smile:1});mo.at(1.6,0,0,Math.PI).set(st,{eyes:1});pi.at(3.2,0,0,-.5).set(st,{eyes:1,smile:.6});te.m.position.set(1.2,1.9,0);te.set(onda(.62,.44,t));i==4?shot(V(.7,.95,0),4.6*1.4,24,0,.06):i==5?shot(V(0,.6,0),2.4,26,-.6,.12):shot(V(2.4,1.1,0),2.6*1.4,24,-.9,.05)}
 Object.assign(post,{bloom:.4,bt:.92,vig:.3,ca:.3,grain:.01});return{scene:S}}
