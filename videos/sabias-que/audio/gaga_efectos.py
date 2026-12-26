"""Efectos y mezcla de LADY GAGA (corto de 30 s).  python gaga_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/gaga.js
# 1 un grupo que se llamaba nunca seras famosa
z=pal('le hicieron')-.12;q=pal('nunca serás famosa?')-.1;golpe(0,-14,nombre='arranque');publico(0,z,-22,1,'concierto');[golpe(.1+.5*i,-17) for i in range(max(2,int(z/.5)))];corte(z,.2,3,-20);noche(z,cor('b'),-33);teclas(z+.15,6,-19,.13,'computadora');golpe(q,-10,nombre='nunca serás famosa');mal(q+.12,-17);notif(q+.3,-17)
# 2 eran companeros de su universidad
corte(cor('b'),.2,8,-20);risas(cor('b')+.25,-14,'se ríen');risas(cor('b')+1.2,-17,'',.3);pasos(cor('b')+.05,cor('c')-.1,.3,-17,-.5,-.1,'pasa sola')
# 3 en negro
arranque_negro()
# 4 sin voz: se rien, practica, llena, hacen fila
w=A1-S4;corte(S4,.2,20,-20);campo(S4,A1,-30,.3);[rasga(S4+.08+.3*i,(48,55,60,64,67),-17,-.2,'guitarra' if i==0 else '') for i in range(2)];pasos(S4+.1,S4+w*.4,.15,-18,.8,.3);risas(S4+w*.45,-13,'se burlan',.3);triste(S4+w*.6,.7,-22)
w=A2-A1;corte(A1,-.2,22,-21);noche(A1,A2,-32,2);[cuerda(A1+.06+w*.9*i/10,(55,60,64,67,72,67,64,60,67,72)[i],-15,.1*(-1)**i,1.,'practica' if i==0 else '') for i in range(10)];sube_num(A1+.1,A2-.1,14,-22,'los días')
w=A3-A2;corte(A2,.2,24,-20);golpe(A2+.05,-11,nombre='el escenario');publico(A2,A3,-17,3,'lo aclaman');[rasga(A2+.05+.36*i,(55,59,62,67,71),-14,0,'') for i in range(max(2,int(w/.36)))]
w=A4-A3;corte(A3,-.2,28,-20);publico(A3,A4,-28,4,'afuera');pasos(A3,A3+w*.5,.14,-17,.8,.1,'hacen fila');golpe(A3+w*.47,-11,nombre='agotado');alegre(A3+w*.55,-17)
corte(A4,.2,34,-19);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
