"""Efectos y mezcla de EL CHEQUE DE JIM CARREY.  python cheque_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
C=lambda k:cor(k)
# 1 se hizo un cheque de diez millones cuando no tenia dinero
a=pal('se hizo')-.12;n=pal('cuando no tenía')-.12;golpe(0,-15,nombre='arranque');publico(0,a,-27,1,'el público');risas(.5,-19,'',.3);corte(a,.2,3,-20);lapiz(a+.1,a+.9,-13,'escribe el cheque');brilla(a+1.,-16,.2);acorde(a+.6,max(.7,n-a-.7),-18,(60,64,67,72),3,2700);corte(n,-.2,5,-20);noche(n,C('b'),-32,2);roce(n+.1,.2,-14,300,2600,-.3,12,'bolsillos vacíos');roce(n+.3,.2,-14,300,2600,.3,13);mal(n+.55,-17)
# 2 le puso una fecha y lo guardo en su cartera
b=pal('Y lo guardó')-.12;corte(C('b'),.2,8,-20);hoja(C('b')+.12,-13,.3,'la fecha');roce(C('b')+.5,.4,-13,900,5200,.3,18,'la marca');corte(b,-.2,10,-20);w=C('c')-b;roce(b+w*.2,w*.35,-14,400,4200,0,20,'a la cartera');golpe(b+w*.58,-13);lat(b+w*.65,-12)
# 3 pasaron los anos; el papel se gastaba y el seguia trabajando
g=pal('se iba gastando…')-.12;s=pal('seguía trabajando.')-.12;corte(C('c'),.2,14,-20);w=g-C('c');[hoja(C('c')+.08+w*.22*i,-13-.5*i,.3*(-1)**i,'pasan los años' if i==0 else '') for i in range(4)];corte(g,-.2,16,-21);arruga(g+.1,-15,0,'se gasta',2,6);triste(g+.5,.8,-21);corte(s,.2,17,-20);risas(s+.25,-14,'risas',.3);aplausos(s+.6,C('d')-.05,-19,'aplausos',6)
# 4 poquito antes de la fecha le pagaron diez millones
d=pal('le pagaron diez')-.12;p=pal('por una película.')-.12;corte(C('d'),.2,20,-20);tictac(C('d')+.1,d-.05,.26,-13,.2,'ya casi');corte(d,-.2,22,-19);dinero(d+.06,-10);golpe(d+.1,-10);acorde(d+.1,max(.8,p-d-.1),-14,(60,64,67,72,76),22,3000);[monedita(d+.8+.2*i,-19,-.5+.3*i,88+i,'') for i in range(3)];corte(p,.2,24,-20);publico(p,C('e')-.05,-24,5,'el cine');alegre(p+.2,-17)
# 5 tu tambien guardaste un sueno
c1=pal('En un cuaderno.')-.12;c2=pal('En un cajón.')-.12;c3=pal('Donde ya nadie')-.12;corte(C('e'),.2,34,-21);brilla(C('e')+.2,-14,0,'tu sueño');triste(C('e')+.9,.8,-22);corte(c1,-.2,36,-21);lapiz(c1+.05,c1+.6,-15,'lo escribiste');corte(c2,.2,38,-21);cajon(c2+(c3-c2)*.35,(c3-c2)*.38,-13,.1);corte(c3,-.2,40,-21);noche(c3,C('f'),-30,6);viento10(c3,C('f'),-30,7);triste(c3+.4,.9,-22)
# 6 no basta con sonarlo, pero tampoco lo tires
k=pal('pero tampoco')-.12;corte(C('f'),.2,44,-21);ronca(C('f')+.15,-16,-.3,'duerme');ronca(C('f')+.95,-17,-.3);cristal13(C('f')+.4,4,-22,84,'sueña');corte(k,-.2,46,-20);w=C('g')-k;roce(k+w*.12,.22,-13,500,3600,.3,50,'lo saca de la basura');sube(k+w*.15,w*.38,-18,260,1900,46);acorde(k+w*.5,w*.46,-14,(60,64,67,72,76),47,3000);brilla(k+w*.55,-14);alegre(k+w*.6,-17)
# 7 a tu amigo
u=pal('tu amigo…');z=pal('en su sueño.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('el que todavía')+.1,-15);lat(z-.1,-12);lat(z+.5,-13)
redoble()
if __name__=='__main__':mezclar()
