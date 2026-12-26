"""Efectos y mezcla de SADIO MANÉ.  python mane_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
C=lambda k:cor(k)
# 1 millonario, con el telefono roto
a=pal('andaba con')-.14;golpe(0,-15,nombre='arranque');publico(0,a,-13,1,'¡gol!');dinero(pal('millonario…')-.05,-13,.2,'millonario');[monedita(pal('millonario…')+.15+.12*i,-15,.3*(-1)**i,88+i,'') for i in range(4)];corte(a,.2,3,-21);r=pal('el teléfono roto?')-.08;crac13(r,-9,.2,'¡crac!');vidrio(r+.03,-13,1.2,3,.2,'el teléfono');mal(r+.6,-17)
# 2 se llama Sadio Mane; a los siete, su papa se enfermo
b=pal('Cuando tenía')-.14;d=pal('su papá se')-.1;corte(C('b'),-.2,8,-20);golpe(pal('Se llama')+.35,-10,nombre='Sadio Mané');publico(C('b'),b,-20,2);acorde(C('b')+.05,b-C('b')-.1,-16,(50,57,62,65,69),40,2500);corte(b,.2,10,-21);campo(b,d,-25,.3);[pelota(b+.2+.42*i,-13,.2,'su pelota' if i==0 else '') for i in range(max(2,int((d-b-.2)/.42)))];corte(d,-.2,12,-23);latidos(d+.1,C('c')-.1,.85,-12,'');triste(d+.3,.8,-19)
# 3 no habia hospital; ya no regreso
e=pal('Y su papá…')-.14;f=pal('ya no regresó.')-.1;corte(C('c'),.2,20,-22);noche(C('c'),e,-23,3);viento10(C('c'),e,-23,4);mal(pal('no había')-.02,-15,'no había');corte(e,-.2,22,-23);pasos(e+.1,f+.3,.4,-17,.1,.3,'se va',2);viento10(e,C('d'),-22,6);piano([f+.1,f+.45,f+.8],[69,65,60],-15,'no regresó');vacio(f,C('d'),-24)
# 4 lo que gano en el futbol; el mismo lo pago
g=pal('él mismo')-.14;h=pal('lo pagó.')-.1;corte(C('d'),.2,32,-20);w=.77
for i in range(max(1,int((g-C('d'))/w))):pelota(C('d')+.1+i*w,-10,-.1,'patea' if i==0 else '');red(C('d')+.55+i*w,-16,.3,'¡entra!' if i==0 else '')
publico(C('d')+.6,g,-16,5);corte(g,-.2,34,-20);martilla([g+.1,g+.28,g+.46,g+.64],-13,.1,'se levanta');golpe(h,-8,nombre='¡el hospital!');publico(h,C('e'),-14,6,'su pueblo');acorde(h,C('e')-h-.1,-12,(55,60,64,67,72,76),43,3100)
# 5 los lujos; ¿para que diez Ferraris?
i=pal('¿para qué')-.14;corte(C('e'),.2,42,-21);auto20(C('e')+.1,1.0,-13,.1,'carro de lujo',64);cristal13(pal('por los lujos.')-.05,5,-15,86,'brillos');corte(i,-.2,44,-21);[(bip(pal('diez Ferraris')-.06+.07*j,-17,.4*(-1)**j,'diez carros' if j==0 else ''),toque(pal('diez Ferraris')-.06+.07*j,-16)) for j in range(10)];pop(i+.15,-13,.9,'¿para qué?')
# 6 lo que te falto se lo puedes dar a alguien mas
j=pal('se lo puedes')-.14;k=pal('a alguien más.')-.12;corte(C('f'),.2,50,-22);triste(pal('te faltó…')-.05,.9,-18);viento10(C('f'),j,-26,8);corte(j,-.2,52,-21);aire(j+.2,.35,-17,600,2200,.2,3,'se lo da');brilla(k,-13,.3,'un regalo');acorde(j+.2,C('g')-j-.3,-13,(60,64,67,72,76),46,2900);lat(k+.4,-10)
# 7 a tu amigo, que nunca se olvida de su gente
u=pal('a tu amigo…');z=pal('de su gente.');corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(pal('que nunca')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
