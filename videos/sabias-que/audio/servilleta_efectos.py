"""Efectos y mezcla de LA SERVILLETA (corto de 30 s).  python servilleta_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
A1,A2,A3,A4=PARTES(.2,.4,.6,.86)     # las mismas partes que motor/servilleta.js
# 1 a Messi lo ficharon en una servilleta
q=pal('lo ficharon…')-.12;z=pal('una servilleta?');golpe(0,-15,nombre='arranque');publico(0,q,-28,1,'la cancha');[pelota(t,-15,.1*(-1)**i,'dominadas' if i==0 else '') for i,t in enumerate(np.arange(.2,q-.1,.714))];corte(q,.2,3,-20);A(tomar('q_lapiz',0,.9,1.),q+.2,-14,.2,small=-12,name='firma en la servilleta');sello=z+.1;golpe(sello,-13,nombre='firmado')
# 2 tenia trece años, y le cumplieron
e=pal('le cumplieron.')-.25;corte(cor('b'),.2,8,-20);pop(pal('trece años.'),-15,1.2,'13');corte(e,-.2,10,-19);publico(e,cor('c')-.1,-20,3,'gol');silbido(e+.05,-20,.3);pelota(e+.1,-12);alegre(e+.25,-18)
# 3 en negro
arranque_negro()
# 4 sin voz: la promesa en la servilleta, se va, se le moja, y escribe la suya
corte(S4,.2,20,-20);w=A1-S4;A(tomar('q_lapiz',0,.9,1.05),S4+w*.12,-14,.1,small=-12,name='escribe SIEMPRE');A(tomar('q_lapiz',.2,.8,1.15),S4+w*.4,-16,.1,small=-12);amores(S4+w*.68,3,-20,76,'corazón')
corte(A1,-.2,22,-21);w=A2-A1;alegre(A1+.1,-21);corte(A1+w*.42,.2,24,-19);pasos(A1+w*.45,A2-.05,.3,-16,0,.6,'se va');A(tomar('q_puerta',0,.6,.8),A2-.35,-15,.5,small=-10,name='cierra');triste(A1+w*.5,.8,-21)
corte(A2,.2,26,-21);w=A3-A2;gotas(A2+.1,int(w/.2),-17,0,.2,'se moja la tinta');lluvia11(A2,A3,-30,4);vacio(A2,A3,-32)
corte(A3,-.2,28,-20);w=A4-A3;hoja(A3+w*.06,-14,0,'le da la vuelta')
for i in range(3):A(tomar('q_lapiz',.1*i,.7,1.05+.05*i),A3+w*(.18+.15*i),-14,.1*(-1)**i,small=-12,name='escribe la suya' if i==0 else '')
acorde(A3+w*.63,w*.36,-16,(60,64,67,72,76),31,3000,'me lo cumplo yo')
corte(A4,.2,34,-19);pop(A4+.1,-15,.8,'la servilleta');lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
