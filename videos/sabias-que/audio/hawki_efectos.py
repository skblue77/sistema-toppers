"""Efectos y mezcla de STEPHEN HAWKING.  python hawki_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
C=lambda k:cor(k)
# 1 dos anos de vida, y vivio 55
a=pal('y vivió 55?')-.14;golpe(0,-15,nombre='arranque');maquina(.15,a,.95,-22,.3,'el consultorio');hoja(.5,-16,.2);golpe(pal('dos años')-.05,-10,nombre='dos años');triste(pal('dos años')+.2,.7,-20);corte(a,.2,3,-20);sube_num(a+.05,a+.75,10,-16,'cincuenta y cinco');acorde(a+.05,C('b')-a-.1,-15,(48,55,60,64,67,72),40,2900)
# 2 21 anos; la enfermedad
b=pal('Y una enfermedad')-.14;corte(C('b'),-.2,8,-21);campo(C('b'),b,-26,.3);pasos(C('b')+.05,b-.1,.3,-15,-.2,.3,'camina');brilla(pal('21 años.'),-15,.2);corte(b,.2,10,-22);latidos(b+.1,C('c')-.5,.8,-11);[mal(b+.5+.45*i,-19-i,'se apaga' if i==0 else '') for i in range(4)];vacio(b,C('c'),-24)
# 3 dejo de caminar, de escribir, sin voz
d=pal('Dejó de escribir.')-.12;e=pal('Y un día')-.12;corte(C('c'),.2,16,-21);golpe(C('c')+.1,-13);roce(C('c')+.55,.22,-14,600,4200,.1,1,'caminar');corte(d,-.2,18,-21);madera(d+(e-d)*.7,-14,.3,1.8,'cae la pluma',4);roce(d+.5,.22,-14,600,4200,.1,2,'escribir');corte(e,.2,20,-22);q=pal('se quedó sin voz.');[pip(e+.1+.13*i,-22,.07,520+60*(i%3),'su voz' if i==0 else '',.1) for i in range(max(1,int((q-e-.2)/.13)))];mal(q-.05,-13,'silencio');triste(q+.2,.9,-19)
# 4 desde esa silla nos explico el universo
f=pal('nos explicó')-.14;corte(C('d'),-.2,26,-22);vacio(C('d'),C('e'),-20,(38,45,52),'espacio');brilla(C('d')+.5,-15,.3,'estrellas');corte(f,.2,28,-20);golpe(pal('el universo.')-.05,-10,nombre='¡el universo!');acorde(f+.05,C('e')-f-.1,-13,(45,52,57,60,64,69),42,3000);diamantes(f+.1,C('e')-.2,-21,'',6,2)
# 5 todo lo demas fue un regalo
g=pal('Y que todo')-.14;corte(C('e'),-.2,34,-21);hoja(C('e')+.3,-14,.3,'el calendario');triste(C('e')+.5,.8,-20);corte(g,.2,36,-20);[(pop(g+.08+.13*i,-15,.9+.04*i,'regalos' if i==0 else ''),camp(g+.1+.13*i,64+[0,3,5,8,10,12,15,17,20,22][i],-17,.2*(-1)**i,.5)) for i in range(10)];acorde(g+.1,C('f')-g-.2,-15,(60,64,67,72,76),45,2900)
# 6 tu hoy despertaste
h=pal('Y casi')-.14;corte(C('f'),-.2,42,-21);bip(C('f')+.12,-15,-.3,'alarma');bip(C('f')+.3,-15,-.3);pio(C('f')+.6,-16,.3,'amanece');brilla(pal('despertaste.'),-14,.2,'despiertas');corte(h,.2,44,-22);[roce(h+.25+.4*i,.14,-18,1200,6500,.2,i,'desliza el teléfono' if i==0 else '') for i in range(4)];aire(h+.9,.4,-19,300,1500,0,5)
# 7 a esa persona que sigue aqui
u=pal('a esa persona…');z=pal('contra todo.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que sigue aquí,')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
