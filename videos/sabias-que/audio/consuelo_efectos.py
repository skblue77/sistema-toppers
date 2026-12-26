"""Efectos y mezcla de LOS ELEFANTES QUE SE CONSUELAN.  python consuelo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
C=lambda k:cor(k)
# 1 se asusta y los demas lo van a consolar
a=pal('se asusta…')-.12;b=pal('los demás')-.12;golpe(0,-15,nombre='arranque');campo(0,a,-26,.3);trompa(.5,-17,0,1.1);corte(a,.2,3,-20);trueno13(a+.04,-9,'susto');temblor13(a+.1,b-.02,-21,'',3);corte(b,-.2,5,-20);[golpe(b+.1+.28*i,-14,nombre='llegan' if i==0 else '') for i in range(max(2,int((C('b')-b-.3)/.28)))]
# 2 se acercan y le tocan la cara
q=pal('y le tocan')-.12;corte(C('b'),.2,8,-20);[golpe(C('b')+.08+.3*i,-15,nombre='se acerca' if i==0 else '') for i in range(max(2,int((q-C('b')-.2)/.3)))];corte(q,-.2,10,-20);tronpa(q+.05,.7,-12,.1,'le toca la cara');lat(q+.8,-12);acorde(q+.5,max(.8,C('c')-q-.6),-19,(60,64,67,72),21,2400)
# 3 se la ponen en la boca; es como dar la mano
m=pal('Es como')-.12;corte(C('c'),.2,14,-20);tronpa(C('c')+.2,.7,-12,.2,'trompa');glup(C('c')+.95,-15,0,.8,'en la boca');corte(m,-.2,16,-20);campo(m,C('d'),-30,.5);toque(m+.5,-14,0,.5,'se dan la mano');abrazo(m+.45,-19,'')
# 4 un sonidito que no hacen cuando estan solos
s=pal('que no hacen')-.12;corte(C('d'),.2,20,-20);campo(C('d'),s,-31,.7);chirrido(C('d')+.3,-13,-.2);chirrido(C('d')+1.15,-15,.2,1.1,'');corte(s,-.2,22,-20);noche(s,C('e'),-30,3,'silencio');[bolita(s+.35+.14*i,-17,.6,0) for i in range(3)];respi(s+.8,-19,0,.8)
# 5 tu tambien has tenido dias asi, y dijiste estoy bien
y=pal('Y dijiste:')-.12;e=pal('estoy bien.')-.12;corte(C('e'),.2,34,-21);lluvia11(C('e'),y,-22,1.,);triste(C('e')+.4,1.1,-22);corte(y,-.2,36,-21);notif(y+.05,-14,.2,0,'¿cómo estás?');teclas(y+.3,4,-20,.1);pop(e+.1,-14,1.1,'estoy bien');gotas(e+.5,3,-17,-.2,.3)
# 6 no siempre hay que decir algo; basta con acercarse
k=pal('a veces basta')-.12;d=pal('decir algo…')-.1;corte(C('f'),.2,44,-20);noche(C('f'),k,-32,4);teclas(C('f')+.2,5,-19,.16,'escribe y borra');mal(d+.05,-18);corte(k,-.2,46,-20);lluvia11(k,k+.4*(C('g')-k)+.3,-25,2.);w=C('g')-k;pasos(k+.05,k+w*.4,.17,-15,.8,.2,'se acerca');abrazo(k+w*.45,-15);acorde(k+w*.45,w*.5,-17,(60,64,67,72,76),45,2700)
# 7 a ese amigo
u=pal('ese amigo…');j=pal('cuando nadie');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que se acercó')+.1,-15);lat(j-.1,-12);lat(j+.5,-13)
redoble()
if __name__=='__main__':mezclar()
