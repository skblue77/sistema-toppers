"""Efectos y mezcla de LA CARTA (corto de 30 s).  python carta_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
A1,A2,A3,A4=PARTES(.24,.43,.62,.85)     # las mismas partes que motor/carta.js
# 1 Beethoven escribe una carta de amor... y no la manda
q=pal('carta de amor…');z=pal('nunca mandó?');golpe(0,-15,nombre='arranque');piano([.1,.3,.5,.7,.9,1.1],(57,64,69,57,64,69),-20,'piano')
A(tomar('q_lapiz',0,.9,1.),.35,-15,.2,small=-12,name='escribe con pluma');A(tomar('q_lapiz',.2,1.,1.1),1.25,-16,.2,small=-12);amores(q,3,-21,76,'carta de amor');roce(z-.25,.4,-18,700,4200,0,3,'la guarda en el sobre');triste(z+.1,1.,-20)
# 2 la encontraron en su escritorio
e=pal('su escritorio…');m=pal('cuando murió.');corte(cor('b'),.2,6,-20);A(tomar('q_puerta',0,.6,.85),e-.2,-14,0,small=-11,name='se abre el cajón');brilla(e+.35,-20);golpe(m-.05,-14);piano([m,m+.02,m+.04],(45,57,60),-17,'cuando murió')
# 3 en negro
arranque_negro()
# 4 sin voz: escribe el mensaje, duda, lo borra, y del otro lado lo estaban esperando
corte(S4,.2,20,-20);noche(S4,A3,-35,2);n=int((A1-S4)*.78/.1)
for i in range(n):tic(S4+(A1-S4)*.08+.1*i,-16,1+.1*(i%3==0),.15*(-1)**i)
corte(A1,-.2,22,-21);pop(A1+.1,-15,1.1,'¿enviar?')
for i in range(3):lat(A1+.25+.5*i,-12+.6*i)
corte(A2,.2,24,-21);w=A3-A2;[tic(A2+w*.1+.05*i,-18,.8,.1*(-1)**i) for i in range(int(w*.56/.05))];tono(A2+w*.1,w*.56,520,180,-23,.25,'lo borra');clon(A2+w*.72,-13,1.,0,'borrador')
corte(A3,-.2,28,-20);L_=A4-A3;[pop(A3+.12+.2*i,-19,1.3+.1*(i%2)) for i in range(int(L_*.5/.2))];alegre(A3+.1,-20,'escribiendo');tono(A3+L_*.55,.7,392,220,-19,.25,'se detiene');mal(A3+L_*.66,-17);triste(A3+L_*.7,.8,-20)
corte(A4,.2,32,-19);piano([A4+.1,A4+.12,A4+.14],(45,57,64),-16);lat(A4+.5,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
