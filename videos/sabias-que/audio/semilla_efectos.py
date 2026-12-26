"""Efectos y mezcla de LA SEMILLA (corto de 30 s).  python semilla_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
A1,A2,A3,A4=PARTES(.22,.42,.62,.87)     # las mismas partes que motor/semilla.js
# 1 dos mil anos y nace
q=pal('de dos mil años…');z=pal('sí nació?');golpe(0,-15,nombre='arranque');vacio(0,z,-31,(38,45,50));sube_num(q-.45,q+.5,12,-20,'dos mil años');A(tomar('q_huevo',0,.5,1.1),z-.05,-15,0,small=-11,name='se abre');sube(z,.45,-16,400,2600,4,0,'brota');alegre(z+.35,-17)
# 2 en el desierto; hoy es una palmera
b=pal('Y hoy')-.12;d=pal('en el desierto.');p=pal('es una palmera.');corte(cor('b'),.2,8,-20);viento10(cor('b')+.05,b,-26,2,'viento del desierto');roce(cor('b')+.3,.3,-17,500,3200,.1,9,'escarba');brilla(d+.1,-17,.1,'la encontraron');corte(b,-.2,9,-20);sube(p-.35,.6,-15,220,1700,10,0,'crece');acorde(p,cor('c')-p-.1,-19,(60,64,67,72),11,2700)
# 3 en negro
arranque_negro()
# 4 sin voz: a todos les va bien, la semilla lo llama, caminan, brota
corte(S4,.2,20,-20);w=A1-S4;[pop(S4+.1+.22*i,-16,1+.15*i,'todos florecen' if i==0 else '') for i in range(3)];triste(S4+w*.6,.8,-20)
corte(A1,-.2,22,-21);w=A2-A1;pasos(A1+w*.1,A1+w*.4,.14,-16,.7,.3,'llega la semilla');brilla(A1+w*.52,-17,.2,'ven')
corte(A2,.2,24,-20);w=A3-A2;pasos(A2+.05,A2+w*.65,.19,-16,-.2,.3,'se van a otra tierra');campo(A2+w*.4,A4,-33,2);fila([A2+w*.6+.13*i for i in range(3)],(64,67,72),-19)
corte(A3,-.2,28,-20);w=A4-A3;lluvia11(A3,A3+w*.45,-28,1);sube(A3+w*.25,w*.3,-15,250,2200,33,0,'brota');alegre(A3+w*.55,-16,'florece');acorde(A3+w*.5,w*.48,-18,(60,64,67,72,76),29,3000)
corte(A4,.2,34,-19);viento10(A4,CORTE-.05,-28,6);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
