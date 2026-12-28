"""Efectos y mezcla de EL PAN RECALENTADO (corto de 30 s).  python recalen_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
A1,A2,A3,A4=PARTES(.24,.45,.66,.88)     # las mismas partes que motor/recalen.js
# 1 el pan duro cae como piedra; caliente es suavecito
g=pal('de ayer')-.1;z=pal('puede volver')-.14;w=pal('suavecito')-.12
golpe(.28,-9,nombre='¡CLONC!');loza(.29,-14,.1,'pan como piedra',1);madera(.3,-10,0,.7,'',2);toque(.55,-16,.1,.8,'',3);toque(.74,-20,-.1,.8,'',4);pop(g,-14,.8,'AYER')
corte(z,.2,3,-21);gas13(z,cor('b'),-27,'vaporcito',2);[jalea(z+.25+.45*i,-17,.2*(-1)**i,'lo aprieta' if i==0 else '',1.1) for i in range(int((cor('b')-z-.3)/.45))];brilla(w,-16,.2,'SUAVECITO');acorde(w,.8,-17,(60,64,67,72),60,2400)
# 2 al horno; se enfria y se hace piedra
c1=pal('Pero apenas')-.14;c2=pal('calentarlo')-.1;d=pal('se pone duro')-.12
corte(cor('b'),-.2,8,-21);viento10(cor('b'),c1,-22,5,'el fuego',180,900);sube(cor('b')+.2,1.1,-19,300,1900,5,.3,'sube el termómetro');pop(c2,-13,.8,'AL CALOR');brilla(c1-.45,-18,.2,'listo')
corte(c1,.2,10,-21);viento10(c1,cor('c'),-21,6,'se enfría');congela(c1+.35,-16,0,'se enfría');golpe(d,-8,nombre='DURO OTRA VEZ');loza(d+.02,-15,0,'',6)
# 3 en negro
arranque_negro()
# 4 sin voz: escribe de noche; caliente; tres dias despues; pan nuevo; se enoja
w=A1-S4;corte(S4,.2,20,-21);tictac(S4+.05,A1,.5,-18,.4,'las 11:47');notif(S4+.25,-13);notif(S4+.8,-14)
w=A2-A1;corte(A1,-.2,22,-22);abrazo(A1+.1,-13,'el abrazo');acorde(A1+.05,w*.95,-14,(60,64,67,72,76),29,2800);amores(A1+w*.3,4,-18)
w=A3-A2;corte(A2,.2,24,-22);viento10(A2,A3,-20,8,'el frío');toque(A2+.35,-13,-.4,.8,'deja de mirarte');triste(A2+w*.45,.9,-18)
w=A4-A3;corte(A3,-.2,28,-21);monedita(A3+.12,-14,.2,84,'la campanita');brilla(A3+.2,-16,.2,'PAN NUEVO');acorde(A3+.1,w*.9,-14,(60,64,67,72,76),42,2900)
corte(A4,.2,34,-20);loza(A4+.2,-17,0,'',9);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar(sube=cor('c'))
