"""Efectos y mezcla de LA URRACA (corto de 30 s).  python urraca_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
A1,A2,A3,A4=PARTES(.22,.42,.66,.87)     # las mismas partes que motor/urraca.js
# 1 es mentira que robe cosas brillantes
q=pal('es mentira')-.05;z=pal('cosas brillantes?')-.1;golpe(0,-15,nombre='arranque');campo(0,z,-29,.3);pio(.3,-18,.2,'urraca',.6);golpe(q,-12,nombre='mentira');[brilla(z+.12*i,-17,.3*(-1)**i,'brillantes' if i==0 else '') for i in range(3)];mal(z+.45,-17)
# 2 en un estudio casi ni las tocaron
b=pal('Les daban')-.12;corte(cor('b'),.2,8,-20);[toque(cor('b')+.08+.12*i,-17,.3*(i-1),1.2,'platos' if i==0 else '',i) for i in range(3)];pop(cor('b')+.5,-15,1.,'2 de 64');corte(b,-.2,10,-20);aletazo(b+.15,-14,-.2,'se hace para atrás');pop(b+.35,-14,.8,'¿y eso?')
# 3 en negro
arranque_negro()
# 4 sin voz: el chisme, la dejan sola, alguien le pregunta, tira el antifaz
corte(S4,.2,20,-20);w=A1-S4;[(respi(S4+w*(.08+.24*i),-15,.4*(i-1),.5,'chisme' if i==0 else ''),pop(S4+w*(.08+.24*i),-16,1+.15*i)) for i in range(3)];jiji(S4+w*.8,-18,.3)
corte(A1,-.2,22,-21);golpe(A1+.15,-13,nombre='ladrona');pasos(A1+.2,A1+(A2-A1)*.7,.2,-18,-.2,-.8,'se van');triste(A1+(A2-A1)*.55,1.1,-20)
corte(A2,.2,24,-20);w=A3-A2;pasos(A2,A2+w*.36,.2,-16,.8,.2,'llega alguien');madera(A2+w*.38,-16,.2,.8,'se sienta');pop(A2+w*.42,-14,.9,'¿y tú qué dices?');acorde(A2+w*.55,w*.45,-19,(57,60,64,69,72),25,2600)
corte(A3,-.2,28,-20);viaja14(A3+.05,.7,-16,0,.2,5,'tira el antifaz');alegre(A3+.35,-16);amores(A3+.5,4,-20)
corte(A4,.2,34,-19);pio(A4+.1,-19,0,'',.6);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
