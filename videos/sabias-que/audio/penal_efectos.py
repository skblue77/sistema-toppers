"""Efectos y mezcla de EL PENAL (Baggio, corto de 30 s).  python penal_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
A1,A2,A3,A4=PARTES(.22,.4,.64,.87)     # las mismas partes que motor/penal.js
# 1 llevo a Italia a la final; fallo el penal
q=pal('y lo recuerdan')-.12;z=pal('fallar un penal')-.1;golpe(0,-15,nombre='arranque');publico(0,q,-25,1,'estadio');silbato(.12,.35,-22,-.2);pasos(.5,q-.1,.16,-18,-.3,.3,'corre');corte(q,.2,3,-20);publico(q,cor('b')-.1,-31,2);pelota(z+.12,-10,0,'patea');aire(z+.18,.4,-17,600,2600,.2,3);mal(z+.6,-14,'falló')
# 2 cinco goles
L=cor('c')-cor('b');d=min(.36,(L-.6)/5);b=cor('b')+.1;corte(cor('b'),.2,8,-20);publico(cor('b'),cor('c')-.1,-23,3,'gol')
for i in range(5):pelota(b+d*i,-13,.3*(-1)**i,'gol' if i==0 else '');pip(b+d*i+d*.7,-19,.12,700+90*i)
# 3 en negro
arranque_negro()
# 4 sin voz: mil cosas bien, un plato roto, un nino le devuelve la pelota, gol
D=(A1-S4)/3
for i in range(3):corte(S4+D*i,.2*(-1)**i,20+i,-20);pop(S4+D*i+.12,-14,1+.15*i,'bien' if i==0 else '');pip(S4+D*i+.3,-18,.14,880+110*i)
corte(A1,-.2,24,-21);w=A2-A1;loza(A1+w*.34,-9,0,'se rompe un plato',4);mal(A1+w*.55,-15)
corte(A2,.2,26,-20);w=A3-A2;triste(A2+.05,.7,-21);publico(A2,A2+w*.6,-36,5);pasos(A2+w*.3,A2+w*.54,.16,-17,.7,.3,'llega un niño');pop(A2+w*.55,-15,1.2,'¿jugamos?');pelota(A2+w*.62,-14,.1,'le pasa la pelota');brilla(A2+w*.75,-18)
corte(A3,-.2,28,-20);w=A4-A3;pelota(A3+w*.05,-10,0,'patea');roce(A3+w*.34,.3,-16,900,6000,.2,8,'red');publico(A3+w*.35,A4,-20,6,'gol');alegre(A3+w*.4,-16);risas(A3+w*.55,-19)
corte(A4,.2,34,-19);vacio(A4,CORTE-.05,-30);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
