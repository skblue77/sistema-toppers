"""Efectos y mezcla de LA ORCA (corto de 30 s).  python orca_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
A1,A2,A3,A4=PARTES(.2,.38,.62,.86)     # las mismas partes que motor/orca.js
# 1 perdio a su bebe y lo cargo diecisiete dias
q=pal('perdió a su bebé…');z=pal('diecisiete días?');golpe(0,-15,nombre='arranque');olas(0,cor('b'),-27,1,'el mar');ballena(.45,-15,0,1.,'canto de orca');ballena(q+.1,-17,-.2,1.25,'llora');triste(q+.4,1.,-21);sube_num(z-.3,z+.35,9,-19,'17 días');golpe(z+.38,-15)
# 2 mas de mil kilometros
k=pal('mil kilómetros');corte(cor('b'),.2,8,-20);olas(cor('b'),cor('c'),-26,2);sube_num(cor('b')+.2,k+.4,14,-20,'kilómetros');A(B('q_chapuzon'),cor('b')+.3,-20,-.3,small=-13,name='nada');ballena(pal('así.'),-18,.2,1.2)
# 3 en negro
arranque_negro()
# 4 sin voz: carga una piedra, duerme con ella, la pone en el agua y la suelta, y las orcas saltan
corte(S4,.2,20,-20);[golpe(S4+.12+.42*i,-17,nombre='pasos pesados' if i==0 else '') for i in range(int((A1-S4)/.42))];tono(S4+.1,A1-S4-.1,165,147,-23,.3)
corte(A1,-.2,24,-21);vacio(A1,A2,-31,(38,45,50),'no duerme');gotas(A1+.4,3,-18,-.2);lat(A1+.9,-14)
corte(A2,.2,26,-20);olas(A2,CORTE-.1,-25,3);w=A3-A2;A(B('q_chapuzon'),A2+w*.38,-15,.1,small=-11,name='la suelta en el agua');acorde(A2+w*.45,w*.6,-18,(60,64,67,72),28,2700);brilla(A2+w*.6,-19,.4,'se va');respi(A2+w*.8,-17,0,.9,'respira')
corte(A3,-.2,30,-20);w=A4-A3;j=lambda d:A3+w*(.12+.78*d)
for i,(d,p) in enumerate(((0,.1),(.2,.4),(.1,-.3))):
    A(B('q_chapuzon'),j(d)+.02,-16-i,p,small=-11,name='saltan' if i==0 else '')
    if j(d+.8)<A4-.1:A(B('q_chapuzon'),j(d+.8)-.05,-17-i,p+.2,small=-12)
ballena(A3+w*.35,-14,.1,.85,'contentas');ballena(A3+w*.6,-17,.4,.7);fila([A3+w*.3+.15*i for i in range(4)],(64,67,72,76),-19)
corte(A4,.2,34,-19);ballena(A4+.1,-16,0,1.1);lat(A4+.6,-10);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
