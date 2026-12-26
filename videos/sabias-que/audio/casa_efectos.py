"""Efectos y mezcla de LA CASA (corto de 30 s).  python casa_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
A1,A2,A3,A4=PARTES(.2,.42,.6,.86)     # las mismas partes que motor/casa.js
# 1 el cantante y su casa
q=pal('su casa…');z=pal('a su ex?');golpe(0,-14,nombre='arranque');publico(0,q-.1,-23,1,'el público');fila([.15,.45,.75,1.05],(60,64,67,72),-18);corte(q-.12,.2,3,-19);pop(q-.05,-14,1.1,'la casa');A(modal(np.array([2100,3300,4700]),[.09,.06,.04],[1,.6,.4],.3,.4,9),z,-16,.3,small=-12,name='las llaves');camp(z+.1,79,-18,.2,.8)
# 2 ya no eran pareja, pero amigos
n=pal('nunca dejaron…');corte(cor('b'),.2,8,-20);triste(cor('b')+.4,.8,-21);acorde(n-.05,1.9,-19,(60,64,67,72),11,2700,'amigos');toque(n+.7,-16,0,1.,'brindan',3)
# 3 en negro
arranque_negro()
# 4 sin voz: se separan; años después se le queda el carro bajo la lluvia y llega su ex con la sombrilla
corte(S4,.2,20,-20);crac(S4+(A1-S4)*.08,-13,4,'se separan');[toque(S4+(A1-S4)*(.45+.13*i),-21,-.3+.2*i,.7,'',i) for i in range(4)]
corte(A1,-.2,24,-20);lluvia11(A1,A4-.2,-25);A(norm(filt(np.sign(np.sin(TAU*70*tt(.5)))*np.sin(TAU*7*tt(.5)),60,900))*env(.5,[(0,0),(.05,1),(.42,.7),(.5,0)]),A1+.05,-17,.3,small=-12,name='el carro no prende')
for i in range(3):mal(A1+(A2-A1)*(.12+i*.24),-17+.4*i,'nadie contesta' if i==0 else '')
corte(A2,.2,26,-20);sube(A2+.05,(A3-A2)*.55,-19,260,1500,27,.4,'alguien llega');[toque(A2+.15+.2*i,-18,.5-.12*i,.8,'',i) for i in range(4)];brilla(A2+(A3-A2)*.55,-18);acorde(A2+(A3-A2)*.55,1.2,-18,(60,64,67,72,76),28,3000,'su ex')
corte(A3,-.2,30,-20);L_=A4-A3;A(tomar('q_risa',0,1.6,1.,150,7000,.02,.3),A3+.1,-18,0,small=-12,name='se ríen');clon(A3+L_*.4,-13,1.,0,'amigos');fila([A3+L_*.4,A3+L_*.4+.14,A3+L_*.4+.28,A3+L_*.4+.42],(60,64,67,72),-18)
corte(A4,.2,34,-19);acorde(A4+.05,1.1,-20,(48,55,60),35,1800);lat(A4+.5,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
