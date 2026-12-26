"""Efectos y mezcla de LA CULPA (la cara de culpa del perro).  python culpa_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
# 1 la cara de culpa no es culpa
n=pal('no es culpa?')-.12;golpe(0,-15,nombre='arranque');vacio(0,n,-34,(48,55,60));[roce(.15+.16*i,.12,-17,900,6500,.4,i,'rompe el cojín' if i==0 else '') for i in range(4)];gemido(1.1,-15,-.1);corte(n,.2,3,-20);pop(n+.05,-14,.8,'culpa');roce(n+.4,.22,-14,700,4200,0,5,'tachado')
# 2 el experimento: reganaron a perros inocentes
r=pal('regañaron')-.12;i_=pal('que no habían')-.12;h=pal('hecho nada.')-.05;corte(cor('b'),.2,8,-20);pop(cor('b')+.2,-15,1.1,'experimento');teclas(cor('b')+.4,5,-20,.1,'anota');ladra(cor('b')+.75,-15,.3);corte(r,-.2,10,-20);pop(r+.2,-13,.7,'¡malo!');[roce(r+.3+.22*i,.1,-17,500,3000,.3*(-1)**i,i+4,'regaña' if i==0 else '') for i in range(4)];gemido(r+.6,-15,-.2,1.1,'');corte(i_,.2,12,-20);brilla(h,-16,0,'inocente');acorde(i_+.2,cor('c')-i_-.25,-20,(60,64,67,72),13,2700)
# 3 la misma cara; hasta mas
m=pal('la misma cara.')-.1;s=pal('Hasta más.')-.12;corte(cor('c'),.2,14,-20);toque(cor('c')+.1,-15,-.4,1.,'se la comió',1);toque(cor('c')+.3,-15,.4,1.2,'',2);clon(m,-14,1.,0,'igual');corte(s,-.2,16,-20);gemido(s+.15,-13,.2,1.15,'hasta más',3)
# 4 no dicen perdon: ya no te enojes
p=pal('digan perdón…')-.05;q=pal('parece que digan:')-.12;y=pal('ya no te enojes.')-.05;corte(cor('d'),.2,20,-20);pop(p,-15,1.1,'perdón');roce(p+.6,.22,-15,700,4200,.1,6,'tachado');corte(q,-.2,22,-21);vacio(q,cor('e')-.05,-27);lat(q+.3,-13);pop(y,-15,1.2,'ya no te enojes');gemido(y+.35,-16,0,.95,'')
# 5 pediste perdon sin haber hecho nada
a=pal('sin haber hecho')-.12;b=pal('Solo para que')-.12;corte(cor('e'),.2,34,-21);teclas(cor('e')+.05,5,-19,.07,'escribe');[pop(cor('e')+.15+t_,-16,1+.06*i,'') for i,t_ in enumerate((0,.35,.75,1.15))];corte(a,-.2,36,-21);brilla(a+.2,-18,0,'no hiciste nada');triste(a+.6,.7,-21);corte(b,.2,38,-21);madera(b+.1,-14,.4,.6,'la puerta');pop(b+.2,-15,1.1,'perdón');pasos(b+.4,cor('f')-.1,.3,-19,.3,.5)
# 6 no es amor: es miedo
c_=pal('no es amor.')-.05;d=pal('Es miedo.')-.12;corte(cor('f'),.2,44,-20);[pop(cor('f')+.07*i,-18,.8+.05*i,'perdón, perdón' if i==0 else '') for i in range(12)];lat(c_,-12);roce(c_+.35,.25,-13,700,4200,0,7,'no es amor');corte(d,-.2,46,-20);vacio(d,cor('g')-.05,-23,(33,39,45));golpe(d+.1,-10,nombre='miedo');lat(d+.45,-11);lat(d+.85,-11)
# 7 a esa persona
u=pal('esa persona…');z=pal('perdón primero.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('que siempre')+.1,-15);lat(z+.1,-12);lat(z+.7,-13)
redoble()
if __name__=='__main__':mezclar()
