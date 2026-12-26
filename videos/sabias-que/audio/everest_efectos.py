"""Efectos y mezcla de EL EVEREST (corto de 30 s).  python everest_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/everest.js
# 1 la montaña mas alta todavia crece
z=pal('todavía está creciendo?')-.12;golpe(0,-15,nombre='arranque');viento10(0,cor('b'),-23,1,'viento de montaña');crece(z,.7,-13,0,'crece');temblor13(z,min(z+.8,cor('b')),-20);alegre(z+.5,-16)
# 2 milimetros al año; nadie se da cuenta
y=pal('nadie se da cuenta.')-.2;corte(cor('b'),.2,8,-20);viento10(cor('b'),cor('c')-.05,-26,3);tono(cor('b')+.25,max(.4,y-cor('b')-.5),500,640,-19,.3,'milímetro a milímetro');[tic(cor('b')+.3+.18*i,-15,1.1,.2) for i in range(max(3,int((y-cor('b')-.4)/.18)))];corte(y,-.2,10,-20);[foto(y+.15+.32*i,-13,-.3+.3*i,'fotos' if i==0 else '') for i in range(3)];pop(y+.35,-13,.8,'¿hola?')
# 3 en negro
arranque_negro()
# 4 sin voz: la marca de siempre; los dias; lo que ya puede; su sombra es una montaña
w=A1-S4;corte(S4,.2,20,-21);lapiz(S4+.1,S4+w*.4,-16,'la marca en la pared');mal(S4+w*.5,-17);triste(S4+w*.55,.8,-20)
w=(A2-A1)/3;corte(A1,-.2,22,-21);respi(A1+.05,-14,0,.6,'no puede');golpe(A1+w*.7,-14);corte(A1+w,.2,23,-22);hoja(A1+w*1.3,-14,0,'estudia de noche');tictac(A1+w,A1+2*w,.25,-19);corte(A1+2*w,-.2,24,-22);pasos(A1+2*w,A2,.2,-13,-.2,.2,'corre')
w=A3-A2;corte(A2,.2,26,-20);sube(A2+w*.08,w*.35,-15,240,1900,27,0,'lo levanta');golpe(A2+w*.46,-10,nombre='¡pude!');alegre(A2+w*.5,-14);brilla(A2+w*.65,-16,.2)
w=A4-A3;corte(A3,-.2,28,-20);viento10(A3,A4,-26,6);crece(A3+w*.05,w*.45,-13,0,'su sombra es una montaña');acorde(A3+w*.3,w*.68,-14,(55,60,64,67,72),29,2800);brilla(A3+w*.6,-16,-.2)
corte(A4,.2,34,-19);viento10(A4,CORTE,-23,7);lat(A4+.5,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
