"""Efectos y mezcla de LA TORRE EIFFEL (corto de 30 s).  python eiffel_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
A1,A2,A3,A4=PARTES(.2,.44,.66,.87)     # las mismas partes que motor/eiffel.js
# 1 la iban a desarmar a los veinte anos
q=pal('la iban a desarmar')-.1;z=pal('los veinte años?')-.1;golpe(0,-15,nombre='arranque');[tecla_p(.1+.3*i,m,-20,0,1.3,'París' if i==0 else '') for i,m in enumerate((64,69,72,76))];corte(q,.2,3,-20);martilla([q+.15+.2*i for i in range(max(2,int((cor('b')-q-.3)/.2)))],-13,.2,'la desarman');golpe(z,-11,nombre='20 años')
# 2 la salvo una antena
corte(cor('b'),.2,8,-20);tono(cor('b')+.15,.35,300,1200,-15,.3,'sale la antena');[bip(cor('b')+.55+.3*i,-16,.3*(-1)**i,'señal' if i==0 else '') for i in range(max(2,int((cor('c')-cor('b')-.8)/.3)))];alegre(cor('b')+.6,-18)
# 3 en negro
arranque_negro()
# 4 sin voz: nadie lo mira, le piden que arregle la cometa, vuela, llega la fila
corte(S4,.2,20,-20);campo(S4,A1,-29,.3);pasos(S4,A1-.05,.22,-16,-.6,.6,'pasan de largo');triste(S4+(A1-S4)*.5,1.,-21)
corte(A1,-.2,22,-21);w=A2-A1;pasos(A1,A1+w*.3,.16,-16,.8,.3,'llega una niña');pop(A1+w*.38,-14,1.2,'¿usted sabe arreglarla?');lat(A1+w*.5,-12);acorde(A1+w*.55,w*.45,-19,(60,64,67,72),25,2600)
corte(A2,.2,24,-20);w=A3-A2;viaja14(A2+w*.3,w*.6,-15,0,.5,5,'vuela la cometa');alegre(A2+w*.3,-16);risas(A2+w*.4,-18)
corte(A3,-.2,28,-20);w=A4-A3;pasos(A3,A3+w*.6,.13,-17,.8,.1,'llega la fila');[pop(A3+w*(.25+.14*i),-16,1.1+.1*i) for i in range(3)];acorde(A3+w*.4,w*.6,-18,(60,64,67,72,76),29,2900);amores(A3+w*.5,4,-20)
corte(A4,.2,34,-19);[bip(A4+.1+.25*i,-20) for i in range(3)];golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
