"""Efectos y mezcla de LLORAR EN EL ESPACIO (corto de 30 s).  python lagri_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/lagri.js
# 1 en el espacio las lagrimas no caen
z=pal('las lágrimas')-.12;golpe(0,-15,nombre='arranque');vacio(0,cor('b'),-21,nombre='el espacio');nave15(0,z,-27,'nave');respi(.4,-15,0,.9,'respira');corte(z,.2,3,-21);gotas(z+.2,3,-14,.1,.3,'lágrimas');triste(z+.7,.8,-20)
# 2 se quedan pegadas, como una bolita
y=pal('como una')-.12;corte(cor('b'),-.2,8,-22);vacio(cor('b'),cor('c')-.02,-24);jalea(cor('b')+.4,-13,0,'se pega al ojo',.9);jalea(cor('b')+1.0,-16,.1,'',1.1);corte(y,.2,10,-20);bur(y+.1,-12,.1,.1,.8,'bolita de agua');pop(y+.15,-12,1.2);jalea(y+.5,-15,0,'',1.2)
# 3 en negro
arranque_negro()
# 4 sin voz: se rie con todos; dice que esta bien; llora solo; alguien lo nota
w=A1-S4;corte(S4,.2,20,-20);campo(S4,A1,-28,1.);risas(S4+.05,-15,'risas');risas(S4+w*.5,-18,'',.4);gotas(A1-.3,1,-15,.1,.2,'')
w=A2-A1;corte(A1,-.2,22,-22);notif(A1+.1,-14,-.2,0,'¿cómo estás?');teclas(A1+w*.35,5,-17,.08,'escribe');pop(A1+w*.65,-12,1.1,'estoy bien')
w=A3-A2;corte(A2,.2,24,-21);noche(A2,A3,-27,4);gotas(A2+w*.1,5,-13,0,.26,'llora solo');acorde(A2+.05,w*.95,-20,(57,60,64,69),28,1700)
w=A4-A3;corte(A3,-.2,28,-21);pasos(A3,A3+w*.3,.2,-15,.8,.2,'llega');abrazo(A3+w*.36,-14);acorde(A3+w*.3,w*.65,-15,(60,64,67,72,76),29,2700);amores(A3+w*.5,4,-17,76)
corte(A4,.2,34,-20);vacio(A4,CORTE,-24);bur(A4+.15,-15,.1,.1,.8);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
