"""Efectos y mezcla de LAS PIEDRAS.  python piedra_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
def arrastra(a,b,g=-15,s=0,n='',p0=-.3,p1=.3):   # piedra que se desliza en barro
    d=b-a;q=tt(d);r=filt(rng(740+s).standard_normal(n_(d)),90,1500);x=np.random.default_rng(s).random(n_(d))>.9985;A(norm(r*(.6+.4*np.sin(TAU*3.1*q+s))+filt(x*1.,300,3500)*3)*env(d,[(0,0),(min(.2,d*.3),1),(d*.85,1),(d,0)]),a,g,(p0+p1)/2,small=-12,name=n)
# 1 se mueven solas
q=pal('se mueven solas');golpe(0,-15,nombre='arranque');viento10(0,cor('b'),-31,1,'el desierto');pop(.5,-19,.8);arrastra(q-.1,q+1.3,-13,2,'se mueve sola');camp(q+.3,79,-20,.3,.8)
# 2 mas de trescientos kilos y dejan su camino
k=pal('trescientos kilos');d=pal('Y dejan')-.12;corte(cor('b'),.2,5);A(B('q_jadeo',a=0,b=.9),cor('b')+.2,-20,-.4,small=-14,name='la empuja y no puede');golpe(k,-10,nombre='pesa');sube_num(k-.6,k,9,-21);corte(d,-.2,7,-21);arrastra(d+.1,cor('c')-.3,-15,8,'deja su camino',-.4,.4)
# 3 nadie las vio moverse, nadie sabia como
v=pal('nadie las vio');n=pal('Nadie sabía')-.12;corte(cor('c'),.2,10,-20)
for i in range(5):hoja(cor('c')+.15+.24*i,-17,.1*i,'pasan los años' if i==0 else '')
corte(n,-.2,12,-22);tono(n+.1,1.5,440,520,-24,.4,'¿ovnis?');tono(n+.15,1.4,447,530,-26,.4);grillos(n,cor('d'),[(n,0),(n+.2,1),(cor('d')-.2,1),(cor('d'),0)],-34,1)
# 4 era hielo y un viento suave
h=pal('Era hielo');f=pal('muy fina');w=pal('y un viento')-.12;corte(cor('d'),.2,16,-20);A(B('q_hielo'),h+.05,-14,-.1,small=-11,name='hielo');fila([h+.2,h+.32,h+.44],(76,79,84),-20);A(B('q_hielo2'),f,-18,.2,small=-13);corte(w,-.2,18,-21);viento10(w,cor('e'),-22,19,'el viento');arrastra(w+.3,cor('e')-.1,-15,20,'la empuja',-.5,.5)
# 5 tu tambien avanzas asi
a=pal('no revisas')-.5;l=pal('no lloras')-.5;y=pal('Y juras')-.12;m=pal('el mismo lugar');corte(cor('e'),.2,22,-21);arrastra(cor('e')+.3,a-.1,-19,23,'',-.1,.4);pasos(cor('e')+.4,a,.36,-19,-.4,.1,'avanzas',24);corte(a,-.2,26,-22);A(tomar('q_control',.0,.06,1.,900,9000,.002,.02),a+.7,-15,.2,small=-13,name='apaga el teléfono');corte(l,.2,28,-23);respi(l+.2,-18,0,1.1,'respira');corte(y,-.2,30,-22);triste(m,1.,-20,'aquí sigo')
# 6 voltea: mira lo que ya caminaste
o=pal('Voltea');z=pal('Mira todo')-.12;corte(cor('f'),.2,34,-20);aire(o+.15,.4,-16,500,2600,.4,35,'voltea');corte(z,-.2,36,-20);sube(z,.9,-19,300,2600,37);fila([z+.2+.17*i for i in range(7)],(60,64,67,72,76,79,84),-18,'todo el camino');acorde(pal('lo que ya'),cor('g')-pal('lo que ya'),-18,(60,64,67,72,76),38,3300)
# 7 a esa persona que cree que no ha avanzado
u=pal('a esa persona');t_=pal('que cree')-.12;j=pal('no ha avanzado');corte(cor('g'),0,44,-22);envia(cor('g')+.35,u+.4);corte(t_,.2,46,-22);notif(t_+.15,-15);arrastra(j+.2,j+.9,-19,47);alegre(j+.45,-19);lat(j+.6,-16)
redoble()
if __name__=='__main__':mezclar()
