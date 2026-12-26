"""Efectos y mezcla de KANTÉ.  python kante_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
C=lambda k:cor(k)
# 1 lo rechazaban por pequeno; campeon
a=pal('y terminó')-.14;golpe(0,-15,nombre='arranque');campo(0,a,-28,.2);pelota(.3,-12,.2,'pelota');pelota(.75,-13,-.1);mal(pal('por pequeño')-.02,-14,'muy pequeño');corte(a,.2,3,-19);publico(a,C('b'),-13,1,'¡campeón!');acorde(a+.05,C('b')-a-.1,-14,(55,60,64,67,72,76),40,3000);brilla(a+.5,-13,.3,'la copa')
# 2 de nino, entre la basura; a su mama
b=pal('y ayudarle')-.14;corte(C('b'),-.2,8,-21);viento10(C('b'),b,-25,2);arruga(C('b')+.3,-14,.3,'las bolsas');arruga(C('b')+.9,-15,.4,'',3);vidrio(C('b')+1.3,-17,1.1,4,.2,'botellas');vidrio(C('b')+1.8,-18,1.3,5,.3);corte(b,.2,10,-22);[monedita(b+(C('c')-b)*.3+.12*i,-13,.1,86+2*i,'monedas' if i==0 else '') for i in range(4)];abrazo(b+(C('c')-b)*.55,-16,'su mamá');acorde(b+.1,C('c')-b-.2,-18,(57,60,64,69),41,2100)
# 3 tres puertas; nadie lo quiso
P=[C('c'),pal('Y de otro.')-.12,pal('Y de otro.',1)-.12,pal('Nadie lo quiso.')-.12]
for i in range(3):
    s=P[i];d=P[i+1]-s;corte(s,.2*(-1)**i,16+i,-21);[madera(s+.08+.13*j,-10,.1,.8,'toca la puerta' if i==0 and j==0 else '',j) for j in range(max(2,int(d*.35/.13)))];golpe(s+d*.5,-9,nombre='no' if i==0 else '');mal(s+d*.5+.03,-18-i)
corte(P[3],-.2,20,-21);lluvia11(P[3],C('d'),-21,2);triste(P[3]+.15,.9,-18)
# 4 en monopatin; los demas en carros
e=pal('Los demás,')-.14;corte(C('d'),.2,26,-21);patin(C('d')+.1,e,-14);campo(C('d'),e,-28,.5);timbre(pal('en monopatín.'),-14,.3);corte(e,-.2,28,-21);auto20(e+.05,.9,-13,.2,'carros de lujo',60);brilla(pal('en carros de lujo.'),-14,.3);patin(e+(C('e')-e)*.3,e+(C('e')-e)*.8,-18,-.6,-.4,'')
# 5 gano el mundial; le daba pena
f=pal('le daba')-.14;corte(C('e'),.2,36,-19);publico(C('e'),f,-12,5,'¡el Mundial!');aplausos(C('e'),f,-18,'',6);acorde(C('e')+.05,f-C('e')-.1,-14,(55,60,64,67,72,76),43,3000);corte(f,-.2,38,-21);publico(f,C('f'),-21,7);pop(pal('pedir la copa.')-.05,-13,.9,'¿me la prestan?');risas(pal('pedir la copa.')+.4,-18,'')
# 6 todavia no te han visto jugar
g=pal('Es que todavía')-.14;corte(C('f'),.2,44,-21);sube_num(pal('eres pequeño.')-.1,pal('eres pequeño.')+.5,6,-16,'crece');acorde(C('f')+.2,g-C('f')-.3,-18,(57,60,64,69),45,2100);corte(g,-.2,46,-21);[pelota(g+.15+.31*i,-12,.15*(-1)**i,'domina la pelota' if i==0 else '') for i in range(max(2,int((C('g')-g-.2)/.31)))];golpe(pal('no te han visto')-.05,-11,nombre='se prenden las luces');publico(pal('no te han visto'),C('g'),-15,8,'¡míralo!');acorde(pal('no te han visto'),C('g')-pal('no te han visto')-.1,-14,(60,64,67,72,76),46,3000)
# 7 a tu amigo, el de la banca
u=pal('a tu amigo…');z=pal('dejan en la banca.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('al que siempre')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
