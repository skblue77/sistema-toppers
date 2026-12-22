// Formas y fusion: muchas partes en una sola malla (con color por vertice) y un solo contorno negro
import {T,V,C,cl,lp,ss,TAU,mat,inkMat,hull,canvas} from './motor.js';import {toCreasedNormals} from 'three/addons/utils/BufferGeometryUtils.js';import {cone,orient} from './personajes.js';
const _q=new T.Quaternion(),_o=new T.Object3D();
export const M4=(p=[0,0,0],r=[0,0,0],s=1,or='XYZ')=>new T.Matrix4().compose(V(...p),_q.setFromEuler(new T.Euler(...r,or)),typeof s=='number'?V(s,s,s):V(...s));
// malla a partir de anillos de puntos (todos con la misma cantidad)
export function tubo(R,o={}){const n=R[0].length,p=[],ix=[];R.forEach(r=>r.forEach(q=>p.push(...q)));const cr=o.abierto?n-1:n;for(let i=0;i<R.length-1;i++)for(let j=0;j<cr;j++){const a=i*n+j,b=i*n+(j+1)%n,c=a+n,d=b+n;ix.push(a,b,c,b,d,c)}
 if(o.tapa!==0)for(const[i,f]of[[0,1],[R.length-1,0]]){const c=p.length/3,m=[0,0,0];R[i].forEach(q=>q.forEach((v,k)=>m[k]+=v/n));p.push(...m);for(let j=0;j<n;j++){const a=i*n+j,b=i*n+(j+1)%n;f?ix.push(c,b,a):ix.push(c,a,b)}}
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(ix);if(o.flip){const a=g.index.array;for(let i=0;i<a.length;i+=3){const t=a[i];a[i]=a[i+1];a[i+1]=t}}
 g.setAttribute('uv',new T.Float32BufferAttribute(new Float32Array(p.length/3*2),2));g.computeVertexNormals();if(o.filo){g=toCreasedNormals(g,o.filo)}return g}
// cuerpo con secciones a lo largo de x: [x,y,z,medio ancho,medio alto,exp arriba,exp abajo]
const cr=(a,b,c,d,t)=>.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t*t*t);
export function secc(S,u){const k=cl(u,0,S.length-1.0001),i=Math.floor(k),t=k-i,g=j=>S[cl(j,0,S.length-1)];return S[0].map((_,j)=>cr(g(i-1)[j]??2.6,g(i)[j]??2.6,g(i+1)[j]??2.6,g(i+2)[j]??2.6,t))}
export function loft(S,o={}){S=S.map(q=>[q[0],q[1],q[2],q[3],q[4],q[5]??2.6,q[6]??q[5]??2.6]);const n=o.n||30,m=o.m||4,R=[];const N=(S.length-1)*m;for(let i=0;i<=N;i++){const q=secc(S,i/m),r=[];for(let j=0;j<n;j++){const a=j/n*TAU,c=Math.cos(a),s=Math.sin(a),e=s>=0?q[5]:q[6],f=Math.max(.0005,q[3]),h=Math.max(.0005,q[4]);r.push([q[0],q[1]+h*Math.sign(s)*Math.pow(Math.abs(s),2/e),q[2]+f*Math.sign(c)*Math.pow(Math.abs(c),2/e)])}R.push(r)}return tubo(R,{tapa:o.tapa,filo:o.filo,flip:S.at(-1)[0]>S[0][0]})}
// perfil de ala barrido a lo largo de z: f(u) -> {z,x,y,c cuerda,a angulo,g grosor,k comba}
export function ala(f,n=14){const R=[];for(let i=0;i<=n;i++){const q=f(i/n),r=[],A=q.a||0,g=(q.g??.012),k=q.k??.12;const P=[];for(let j=0;j<=8;j++){const t=j/8;P.push([t,k*4*t*(1-t)+g/q.c*(1.6*Math.sqrt(t+.001)*(1-t)+.25)])}for(let j=8;j>=0;j--){const t=j/8;P.push([t,k*4*t*(1-t)-g/q.c*(.5*Math.sqrt(t+.001)*(1-t)+.25)])}
  for(const[t,h]of P){const X=-(t-.5)*q.c,Y=-h*q.c;r.push([q.x+X*Math.cos(A)+Y*Math.sin(A),q.y-X*Math.sin(A)+Y*Math.cos(A),q.z])}R.push(r)}return tubo(R,{filo:.6})}
// placa: contorno (x,y) extruido en z
export function placa(pts,d,o={}){const s=new T.Shape();pts.forEach((p,i)=>i?(p.length>2?s.quadraticCurveTo(p[2],p[3],p[0],p[1]):s.lineTo(p[0],p[1])):s.moveTo(p[0],p[1]));const g=new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:!!o.b,bevelThickness:o.b||0,bevelSize:o.b||0,bevelSegments:2,curveSegments:o.cs||8});g.translate(0,0,-d/2);return g}
export const vara=(a,b,r,r2)=>{const L=V(...a).distanceTo(V(...b));orient(_o,V(...a),V(...b));_o.updateMatrix();return[cone(r,r2??r,L,10),_o.matrix.clone()]};
export function curva(P,r,n=40,m=10,cerrada=false){return new T.TubeGeometry(new T.CatmullRomCurve3(P.map(p=>V(...p)),cerrada,'catmullrom',.5),n,r,m,cerrada)}
const _c=new T.Color(),_nm=new T.Matrix3(),_v=V();
export class Fusion{constructor(){this.P=[]}
 // o: p,r,s,or | m matriz, glow 0..1, liv (usa la pintura proyectada), ink=0 sin contorno. c: color o funcion(x,y,z)
 add(g,c='#ffffff',o={}){if(Array.isArray(g)){o={...o,m:g[1]};g=g[0]}this.P.push({g,c,m:o.m||M4(o.p,o.r,o.s,o.or),gl:o.glow||0,liv:o.liv||0,ink:o.ink??1});return this}
 vara(a,b,r,c,o={}){return this.add(vara(a,b,r,o.r2),c,o)}
 caja(w,h,d,c,p,o={}){return this.add(new T.BoxGeometry(w,h,d),c,{p,...o})}
 junta(F,m){for(const q of F.P)this.P.push({...q,m:m.clone().multiply(q.m)});return this}
 // z -> -z : la otra mitad del carro
 espejo(){const S=new T.Matrix4().makeScale(1,1,-1);for(const q of[...this.P])this.P.push({...q,m:S.clone().multiply(q.m)});return this}
 geo(){if(this.G)return this.G;let nv=0,ni=0,hv=0,hi=0;const L=this.P.map(q=>{const g=q.g,h=q.ink?hull(g):null,n=g.attributes.position.count;nv+=n;ni+=g.index?g.index.count:n;if(h){hv+=h.attributes.position.count;hi+=h.index.count}return[q,g,h]});
  const p=new Float32Array(nv*3),N=new Float32Array(nv*3),t=new Float32Array(nv*4),l=new Float32Array(nv),u=new Float32Array(nv*2),ix=new Uint32Array(ni),hp=new Float32Array(hv*3),hn=new Float32Array(hv*3),hx=new Uint32Array(hi);let a=0,b=0,ha=0,hb=0;
  const pon=(g,m,P,Nn,o)=>{const A=g.attributes.position,B=g.attributes.normal;_nm.getNormalMatrix(m);for(let i=0;i<A.count;i++){_v.fromBufferAttribute(A,i).applyMatrix4(m).toArray(P,(o+i)*3);_v.fromBufferAttribute(B,i).applyMatrix3(_nm).normalize().toArray(Nn,(o+i)*3)}return A.count};
  const ind=(g,m,X,o,k)=>{const neg=m.determinant()<0,I=g.index,n=I?I.count:g.attributes.position.count;for(let i=0;i<n;i+=3){const q=[0,1,2].map(j=>o+(I?I.getX(i+j):i+j));X[k++]=q[0];X[k++]=neg?q[2]:q[1];X[k++]=neg?q[1]:q[2]}return k};
  for(const[q,g,h]of L){const n=pon(g,q.m,p,N,a);const fn=typeof q.c=='function';if(!fn)_c.set(q.c);const U=g.attributes.uv;for(let i=0;i<n;i++){if(fn)_c.set(q.c(p[(a+i)*3],p[(a+i)*3+1],p[(a+i)*3+2]));t.set([_c.r,_c.g,_c.b,q.gl],(a+i)*4);l[a+i]=q.liv;if(U){u[(a+i)*2]=U.getX(i);u[(a+i)*2+1]=U.getY(i)}}b=ind(g,q.m,ix,a,b);a+=n;if(h){const k=pon(h,q.m,hp,hn,ha);hb=ind(h,q.m,hx,ha,hb);ha+=k}}
  const mk=(P,Nn,X)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(Nn,3));g.setIndex(new T.BufferAttribute(X,1));return g};
  const g=mk(p,N,ix);g.setAttribute('tinte',new T.BufferAttribute(t,4));g.setAttribute('liv',new T.BufferAttribute(l,1));g.setAttribute('uv',new T.BufferAttribute(u,2));return this.G={g,h:hv?mk(hp,hn,hx):null}}
 mesh(env,o={},par){const{g,h}=this.geo(),m=new T.Mesh(g,o.mat||mat(env,o.c||'#ffffff',{vc:1,...o}));if(h&&o.ink!==0){const k=new T.Mesh(h,o.inkMat||inkMat(env,o.ink??.014,{c:o.inkC}));m.add(k);m.ink=k}par&&par.add(m);return m}
 // muchas copias: L = lista de matrices
 varias(env,L,o={},par){const{g,h}=this.geo(),mk=(G,M)=>{const m=new T.InstancedMesh(G,M,L.length);L.forEach((x,i)=>m.setMatrixAt(i,x));return m};const m=mk(g,mat(env,o.c||'#ffffff',{vc:1,...o}));if(h&&o.ink!==0)m.add(m.ink=mk(h,inkMat(env,o.ink??.014,{c:o.inkC})));par&&par.add(m);return m}}
