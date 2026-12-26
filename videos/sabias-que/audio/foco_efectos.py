"""Efectos y mezcla de EL FOCO (corto de 30 s).  python foco_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
S4=FR['d'][1]+.4;LA=CORTE-S4;A1,A2,A3,A4=[S4+LA*k for k in(.24,.47,.64,.84)]     # las mismas partes que motor/foco.js
# 1 los ojos te miran... y se cierran
q=pal('mucho menos…');A(B('q_prende'),0,-9,small=-10,name='se prende el foco');golpe(0,-15);vacio(0,cor('b'),-32,(40,47,51),'escenario');lat(.7,-16);lat(1.5,-15)
for i in range(6):bolita(q-.05+.05*i,-17-.4*i,.9+.12*i,-.6+.24*i)
roce(q,.4,-19,900,5200,0,3,'cierran los ojos');acorde(q+.3,1.5,-21,(60,64,67),4,2400)
# 2 efecto foco
e=pal('efecto foco');corte(cor('b'),.2,8);A(B('q_prende'),cor('b')+.08,-11,.1,small=-11);pop(e-.03,-15,1.1,'letrero');alegre(e+.1,-18,'efecto foco');brilla(e+.3,-21,.2)
# 3 en negro
A(B('q_apaga'),cor('c')-.03,-10,small=-12,name='se apaga la luz');negro('c');negro('d',-11);lat(FR['d'][1]+.02,-13)
# 4 sin voz: sube la historia, la ven 214, falta una, la vuelve a mirar, y del otro lado ni caso
corte(S4,.2,20,-19);fila([S4+.2+.22*i for i in range(4)],(60,64,67,72),-19,'pone la canción');k=S4+LA*.13;A(barrido(.38,[(0,500),(.33,2600),(.38,2600)],.7,[(0,0),(.08,1),(.38,0)],21),k-.3,-16);pop(k-.02,-14,1.2,'subida');camp(k+.05,84,-18,.2,.8)
corte(A1,-.2,24,-20);sube_num(A1+.05,A1+(A2-A1)*.82,18,-19,'los que la vieron')
for i in range(8):pop(A1+(A2-A1)*(.06+i*.085),-18,1+.06*i)
mal(A1+(A2-A1)*.72,-15,'falta una');golpe(A1+(A2-A1)*.72,-16)
corte(A2,.2,26,-20);vacio(A2,A3,-33,(38,45,50));
for i in range(3):roce(A2+.15+.5*i,.3,-20,600,3000,.2*(-1)**i,40+i,'actualiza' if i==0 else '')
A(tomar('q_control',0,.06,1.3,900,9000,.002,.02),A2+(A3-A2)*.6,-15,name='el foco parpadea');triste(A2+(A3-A2)*.55,.9,-21)
corte(A3,-.2,30,-20);A(tomar('q_risa',0,1.7,1.,150,7000,.02,.3),A3+.1,-19,-.1,small=-12,name='risas del otro lado')
for i in range(3):A(filt(norm(np.sign(np.sin(TAU*150*tt(.12)))*env(.12,[(0,0),(.01,1),(.1,.8),(.12,0)])),90,900),A3+(A4-A3)*.34+.2*i,-20,.5,name='vibra el teléfono' if i==0 else '')
corte(A4,.2,34,-19);A(B('q_apaga'),A4+(CORTE-A4)*.2,-12,.3,small=-12,name='el foco se apaga');lat(A4+.5,-11);A(barrido(CORTE-A4-.1,[(0,140),(CORTE-A4-.1,1300)],1.1,[(0,.1),(CORTE-A4-.2,1),(CORTE-A4-.1,0)],35),A4+.1,-20,name='se enoja')
redoble()
if __name__=='__main__':mezclar()
