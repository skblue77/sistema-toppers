"""Efectos y mezcla de LA FLOR (corto de 30 s).  python flor_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
S4=FR['d'][1]+.4;LA=CORTE-S4;A1,A2,A3,A4=[S4+LA*k for k in(.23,.43,.61,.84)]     # las mismas partes que motor/flor.js
# 1 se abre una sola noche
q=pal('se abre…');z=pal('una sola noche');golpe(0,-15,nombre='arranque');noche(0,cor('b'),-33,1,'noche en el desierto');sube(q-.15,.9,-20,300,2400,3,0,'se abre');roce(q,.5,-20,500,4200,0,4);acorde(q+.3,1.8,-19,(60,64,67,72,76),7,3200,'abierta');brilla(q+.75,-20,.1);pop(z-.03,-15,1.2);camp(z,84,-18,0,1.,'una noche')
# 2 sale el sol y se cierra
s=pal('sale el sol');c=pal('se cierra');corte(cor('b'),.2,8);amb('q_pajaros',cor('b'),cor('c'),-34,500,8000,0,'amanece');sube(s-.2,1.,-22,250,1500,9);roce(c-.1,.5,-18,300,2600,0,12,'se cierra');tono(c-.05,.7,392,220,-21,.2);golpe(c+.35,-16)
# 3 en negro
A(B('q_apaga'),cor('c')-.03,-10,small=-12,name='se apaga la luz');negro('c');negro('d',-11);lat(FR['d'][1]+.02,-13)
# 4 sin voz: se abre, espera, pasan las horas, amanece, llega tarde
corte(S4,.2,20,-19);noche(S4,A2,-32,2);sube(S4+.15,.9,-20,300,2400,21,0,'se abre otra vez');acorde(S4+.5,1.7,-19,(60,64,67,72,76),22,3000);pop(S4+1.0,-15,1.2,'piensa en esa persona');lat(S4+1.25,-14)
corte(A1,-.2,24,-20)
for i in range(int((A2-A1)/.22)):tic(A1+.08+.22*i,-15,1+.12*(i%2),.35*(-1)**i)
tono(A1+.1,A2-A1-.1,330,262,-24,.3,'pasan las horas')
corte(A2,.2,26,-20);amb('q_pajaros',A2,A4,-34,500,8000,3.);sube(A2,.9,-22,250,1300,27);u=A2+(A3-A2)*.5;roce(u,.6,-18,300,2600,0,28,'se cierra');gotas(u+.35,3,-18,-.1)
corte(A3,-.2,30,-20);L_=A4-A3;aleteo9(A3,A3+L_*.46,24,-22,.4,31,'llega la polilla');amores(A3+L_*.22,3,-21,76);mal(A3+L_*.56,-18,'¿?');pop(A3+L_*.58,-16,.9);triste(A3+L_*.66,.9,-20)
corte(A4,.2,34,-19);lat(A4+.12,-12);lat(A4+.72,-10);A(barrido(CORTE-A4-.1,[(0,140),(CORTE-A4-.1,1300)],1.1,[(0,.1),(CORTE-A4-.2,1),(CORTE-A4-.1,0)],35),A4+.1,-20,name='se enoja')
redoble()
if __name__=='__main__':mezclar()
