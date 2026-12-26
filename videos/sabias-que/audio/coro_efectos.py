"""Efectos y mezcla de EL CORO (corto de 30 s).  python coro_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
A1,A2,A3,A4=PARTES(.21,.42,.6,.87)     # las mismas partes que motor/coro.js
# 1 Shakira; el coro; como cabra
q=pal('no la dejaron')-.12;z=pal('porque decían')-.12;w=pal('cantaba como');golpe(0,-15,nombre='arranque');publico(0,q,-24,1,'concierto');rasga(.1,(45,52,57,60,64),-19,0,'guitarra');rasga(.7,(48,55,60,64,67),-20);corte(q,.2,3,-20);acorde(q+.1,max(.5,z-q-.2),-22,(60,64,67),4,2200,'coro del colegio');mal(q+.5,-14,'no la dejan');corte(z,-.2,5,-20);balido(w-.02,-13,.3,1.05,'cabra',2)
# 2 era una nina, no cambio su voz
y=pal('Y no cambió')-.12;corte(cor('b'),.2,8,-20);triste(cor('b')+.15,.8,-19,'triste');corte(y,-.2,9,-19);fila([y+.15+.11*i for i in range(7)],(60,64,67,72,76,79,84),-17,'canta igual')
# 3 en negro
arranque_negro()
# 4 sin voz: se rien, se calla, le pasan el microfono, canta
corte(S4,.2,20,-20);w=A1-S4;fila([S4+.1,S4+.24,S4+.38],(67,71,74),-19,'canta');risas(S4+w*.36,-14,'se ríen');mal(S4+w*.5,-16,'raro')
corte(A1,-.2,22,-21);vacio(A1,A2,-30);roce(A1+.1,.22,-15,900,5600,0,31,'se tapa la boca');gotas(A1+(A2-A1)*.5,3,-20,.1)
corte(A2,.2,24,-20);w=A3-A2;pasos(A2+.05,A2+w*.32,.15,-16,.7,.4,'llega Shakira');sube(A2+w*.38,w*.3,-17,500,2600,32,0,'le tira el micrófono');clon(A2+w*.72,-13,1.2,-.2,'lo atrapa')
corte(A3,-.2,28,-19);w=A4-A3;publico(A3,A4,-20,5,'el público');rasga(A3+.05,(48,55,60,64,67),-16);rasga(A3+.6,(53,60,65,69,72),-16);rasga(A3+1.15,(55,62,67,71,74),-16);fila([A3+.1+.15*i for i in range(9)],(60,64,67,72,71,67,72,76,79),-17,'canta fuerte');balido(A3+w*.62,-19,-.5,1.1,'',4)
corte(A4,.2,34,-19);publico(A4,CORTE-.05,-30,6);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
