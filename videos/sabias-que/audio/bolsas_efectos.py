"""Efectos y mezcla de LAS BOLSAS (corto de 30 s).  python bolsas_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
A1,A2,A3,A4=PARTES(.2,.4,.64,.87)     # las mismas partes que motor/bolsas.js
# 1 empacaba bolsas mientras subia canciones
q=pal('mientras')-.12;z=pal('empacaba bolsas');golpe(0,-15,nombre='arranque');[bip(.25+.66*i,-19,.3,'caja del súper' if i==0 else '') for i in range(int((q-.3)/.66)+1)];[roce(.45+.66*i,.2,-18,900,5200,-.3,i,'bolsas' if i==0 else '') for i in range(int((q-.4)/.66)+1)];corte(q,.2,3,-20);sube_num(q+.2,cor('b')-.2,9,-21,'sube su canción');[golpe(q+.3+.42*i,-19) for i in range(int((cor('b')-q-.4)/.42))];notif(cor('b')-.25,-15)
# 2 casi nadie sabia quien era
e=pal('quién era.');corte(cor('b'),.2,8,-20);pasos(cor('b')+.1,cor('c')-.1,.21,-18,-.6,.6,'pasan de largo');bip(cor('b')+.5,-21);[pop(e-.05+.06*i,-17,.9+.15*i,'¿quién?' if i==0 else '') for i in range(3)]
# 3 en negro
arranque_negro()
# 4 sin voz: ensaya de noche, otra noche, cada noche un escalon, y el escenario
G_=[(45,52,57,60,64),(41,48,53,57,60),(48,55,60,64,67),(43,50,55,59,62)]
corte(S4,.2,20,-20);noche(S4,A2,-33,3);[rasga(S4+.1+.38*i,G_[i%4],-20,-.1,'guitarra a solas' if i==0 else '') for i in range(int((A1-S4-.1)/.38))];mal(S4+(A1-S4)*.6,-20,'cero vistas')
w=A2-A1
for i in range(4):hoja(A1+w*i/3.99+.02,-16,.2,'otra noche' if i==0 else '');rasga(A1+w*i/3.99+.12,G_[i],-20,-.1)
corte(A2,.2,24,-20);w=A3-A2;[madera(A2+.1+w*.115*i,-14,-.4+.1*i,.7+.09*i,'escalones' if i==0 else '',i) for i in range(8)];fila([A2+.1+w*.115*i for i in range(8)],(55,57,59,60,62,64,67,72),-18)
corte(A3,-.2,28,-19);w=A4-A3;publico(A3,A4,-19,5,'el público');[rasga(A3+.05+.4*i,G_[(i+2)%4],-16) for i in range(int((w-.1)/.4))];alegre(A3+w*.5,-17,'diez millones')
corte(A4,.2,34,-19);publico(A4,CORTE-.05,-30,6);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
