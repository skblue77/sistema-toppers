"""Efectos y mezcla de YOUTUBE (corto de 30 s).  python tubo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
A1,A2,A3,A4=PARTES(.2,.42,.66,.87)     # las mismas partes que motor/tubo.js
# 1 empezo como pagina para buscar pareja
q=pal('como una página')-.1;z=pal('buscar pareja?')-.1;golpe(0,-15,nombre='arranque');clon(.35,-15,1.3,.2,'play');corte(q,.2,3,-20);teclas(q+.1,6,-18,.09,'computadora');amores(z,5,-18)
# 2 en cinco dias nadie subio nada
b=pal('nadie subió')-.1;corte(cor('b'),.2,8,-20);[tic(cor('b')+.1+.24*i,-14,1+.08*i) for i in range(5)];mal(b+.05,-15);triste(b+.5,.9,-21)
# 3 en negro
arranque_negro()
# 4 sin voz: la cena, lo dejan plantado, la reparte, su puesto
corte(S4,.2,20,-20);w=A1-S4;loza(S4+.15,-15,.2,'platos');[tecla_p(S4+.2+w*.2*i,m,-19,0,1.4,'cena' if i==0 else '') for i,m in enumerate((64,67,71,72))]
corte(A1,-.2,22,-21);w=A2-A1;[tic(A1+.15+.2*i,-17,1+.1*(i%2),.4) for i in range(int(w/.2)-1)];notif(A1+w*.42,-13);triste(A1+w*.55,1.1,-19)
corte(A2,.2,24,-20);w=A3-A2;pasos(A2+.05,A2+w*.5,.17,-17,.8,.2,'llega gente');mord(A2+w*.55,-15,.2,1.,'come');mord(A2+w*.68,-16,-.1,1.1);alegre(A2+w*.6,-17)
corte(A3,-.2,28,-20);toque(A3+.1,-12,0,.8,'letrero',3);publico(A3,A4,-23,1,'clientes');acorde(A3+.1,A4-A3-.1,-18,(60,64,67,72,76),29,3000);brilla(A3+.4,-18)
corte(A4,.2,34,-19);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
