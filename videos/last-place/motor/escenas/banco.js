// banco de pruebas de los modelos (no sale en el video)
import * as M from '../motor.js';import {T,V,C,cam,post,shot,mat,plane,light} from '../motor.js';import {Auto,Futuro,YO,RIV} from '../autos.js';
const S=new T.Scene();S.background=C('#39415c');const env=M.Env({amb:'#dfe4f4',shade:'#6d7399',L:[.35,.8,.6],rim:'#ffd9a8',rimD:[-.8,.5,-.3],fog:'#39415c',fn:40,ff:90});
plane(S,80,80,mat(env,'#4a5068',{soft:1}),[0,0,0],[-Math.PI/2,0,0]);
const A=new Auto(S,env,YO),Z=new Futuro(S,env),F_=new Auto(S,env,RIV.FEAR),D_=new Auto(S,env,RIV.DOUBT),P_=new Auto(S,env,RIV.PRESSURE);
const V_=[[V(0,.55,0),11.5,20,0,.04],[V(0,.5,0),6.4,30,.75,.22],[V(0,.5,0),6.4,30,-.75,.22],[V(0,.5,0),6.4,30,1.5,.10],[V(0,.5,0),5.4,34,-1.45,.12],[V(0,.3,0),18,20,0,1.45],[V(.3,.75,0),2.6,30,-.5,.25],[V(2.2,.3,0),2.6,30,-.9,.3]];
export function banco(t){const i=Math.round(t),v=V_[i%V_.length],k=i>>3;[A,Z,F_,D_,P_].forEach((c,j)=>{c.ver(j==k);c.set(V(0,0,0),0,{giro:.3,dir:i==1?.2:0,mira:k==1&&i%8<3?-1.3:0})});shot(v[0],v[1],v[2],v[3],v[4]);Object.assign(post,{bloom:.35,bt:.9,vig:.3,ca:.3,grain:.01});return{scene:S}}
