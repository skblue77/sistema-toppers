"""Efectos y mezcla de LA BALLENA QUE ALIMENTA.  python caida_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
C=lambda k:cor(k)
# 1 cuando muere le da de comer a cientos
a=pal('le da de comer')-.12;golpe(0,-15,nombre='arranque');fondo_mar(0,C('b'),-23,1,'bajo el mar');ballena(.3,-12,-.2,.7,'canto de ballena');bur(.2,-17,.3,.1,.9);triste(pal('una ballena muere…')+.4,.9,-20);corte(a,.2,3,-21);sube_num(a+.05,pal('a cientos')+.6,16,-17,'cientos de animales');[bur(a+.2+.35*i,-16,.4*(-1)**i,.1,.6) for i in range(4)];alegre(pal('a cientos')+.1,-16)
# 2 se hunde despacio, hasta el fondo
b=pal('Hasta el fondo…')-.12;corte(C('b'),-.2,8,-22);fondo_mar(C('b'),C('c'),-24,2);viaja(C('b')+.05,max(.8,b-C('b')-.1),-15,300,110,-.3,.3,'se hunde');ballena(C('b')+.3,-19,.3,.55);corte(b,.2,10,-21);golpe(b+.1,-11,nombre='el fondo');[patita(b+.5+.12*i,-15,.2*(-1)**i,i,'cangrejo' if i==0 else '') for i in range(6)];mal(pal('casi no hay comida.')-.05,-16,'nada')
# 3 tiburones, cangrejos, gusanos
d=pal('los cangrejos.')-.35;e=pal('Y al final…')-.12;corte(C('c'),.2,14,-21);fondo_mar(C('c'),C('d'),-25,3);viaja(C('c')+.1,max(.7,d-C('c')-.2),-15,170,330,-.7,.3,'tiburones');corte(d,-.2,16,-21);[patita(d+.08+.07*i,-13-(i%3),.5*(-1)**i,i,'cangrejos' if i==0 else '') for i in range(max(6,int((e-d-.2)/.07)))];corte(e,.2,18,-21);crece(e+.3,.9,-14,0,'salen gusanos',4);[pop(e+.35+.14*i,-15,1.2+.08*i) for i in range(5)];cristal13(pal('de sus huesos.')-.1,4,-17,76,'')
# 4 hasta por cincuenta anos
corte(C('d'),.2,24,-21);fondo_mar(C('d'),C('e'),-25,4);w=C('e')-C('d');sube_num(C('d')+w*.15,C('d')+w*.85,25,-15,'50 años');acorde(C('d')+.05,w-.1,-17,(57,60,64,69,72),44,2400);amores(C('d')+w*.5,5,-17,76)
# 5 personas asi: ya no estan y te sostienen
f=pal('Ya no están…')-.12;g=pal('y todavía te sostienen.');corte(C('e'),.2,34,-21);campo(C('e'),f,-28,.4);amores(C('e')+.2,3,-17,76,'la abuela');corte(f,-.2,36,-22);vacio(f,g,-23);triste(f+.2,.8,-19);abrazo(g,-14,'la sostiene');acorde(g-.05,C('f')-g-.05,-15,(60,64,67,72,76),46,2600)
# 6 un consejo, una receta, una forma de abrazar
h=pal('Una receta.')-.12;k=pal('Una forma de abrazar.')-.12;corte(C('f'),.2,40,-21);pop(C('f')+.12,-11,1.,'un consejo');camp(C('f')+.2,79,-16,-.2,.6);corte(h,-.2,42,-21);bur(h+.1,-13,.2,.1,.9,'la sopa');loza(h+.35,-16,-.2,'',2);camp(h+.15,83,-16,.2,.6);corte(k,.2,44,-21);abrazo(k+.35,-13);acorde(k+.05,C('g')-k-.1,-14,(60,64,67,72,76),48,2800);amores(k+.5,4,-17,78)
# 7 a alguien que tambien extrana
u=pal('a alguien…');z=pal('a esa persona.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que también extraña')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
