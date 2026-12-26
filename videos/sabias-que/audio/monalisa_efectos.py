"""Efectos y mezcla de LA MONA LISA (corto de 30 s).  python monalisa_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
A1,A2,A3,A4=PARTES(.2,.44,.64,.87)     # las mismas partes que motor/monalisa.js
# 1 el robo y la pared vacia
q=pal('la gente iba')-.12;z=pal('la pared vacía?');golpe(0,-15,nombre='arranque');vacio(0,q,-31,(38,44,50));[madera(t,-17,.2*(-1)**i,.6+.05*(i%2),'pasos del ladrón' if i==0 else '',i) for i,t in enumerate(np.arange(.2,q-.1,.37))];corte(q,.2,3,-20);publico(q+.1,cor('b')-.1,-32,2,'gente en el museo');pasos(q+.1,z,.17,-17,-.5,.5,'llegan a verla');mal(z+.05,-15,'nada')
# 2 perdida mas de dos anos
e=pal('más de dos años.');corte(cor('b'),.2,8,-20);roce(cor('b')+.15,.3,-16,700,4200,0,9,'cartel');clon(e,-13,1.,.2,'más de dos años')
# 3 en negro
arranque_negro()
# 4 sin voz: se lleva la foto, pasan los dias mirando el hueco, llega la Mona Lisa, cuelga otra foto
corte(S4,.2,20,-20);pasos(S4+.2,A1-.1,.17,-17,.1,.8,'se va');triste(S4+(A1-S4)*.5,.8,-21);corte(A1,-.2,22,-21);w=A2-A1
for i in range(int(w/.22)):tic(A1+.1+.22*i,-18-.1*i,1+.12*(i%2),.3*(-1)**i)
gotas(A1+w*.5,3,-19,-.1);corte(A2,.2,24,-20);w=A3-A2;pasos(A2+.05,A2+w*.4,.15,-16,.8,.3,'llega la Mona Lisa');brilla(A2+w*.55,-17,.2,'lo saluda');alegre(A2+w*.6,-19)
corte(A3,-.2,28,-20);w=A4-A3;madera(A3+w*.32,-11,-.2,.8,'cuelga el cuadro');acorde(A3+w*.35,w*.62,-18,(60,64,67,72,76),29,3000);amores(A3+w*.45,6,-20);risas(A3+w*.5,-20)
corte(A4,.2,34,-19);vacio(A4,CORTE-.05,-30);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
