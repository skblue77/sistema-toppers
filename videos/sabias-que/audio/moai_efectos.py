"""Efectos y mezcla de LAS CABEZAS DE LA ISLA DE PASCUA (corto de 30 s).  python moai_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/moai.js
# 1 las cabezas; la camara baja y aparece el cuerpo
z=pal('tienen cuerpo?')-.1;golpe(0,-15,nombre='arranque');olas(0,z+.2,-27,1,'el mar');gaviota(.5,-22,.4);temblor13(z,min(cor('b')-.05,z+1.),-17,'la tierra se abre',1);golpe(z+.6,-10,nombre='¡el cuerpo!');brilla(z+.75,-17)
# 2 enterrado; casi nadie lo ve
q=pal('Por eso')-.12;corte(cor('b'),.2,8,-20);grillos(cor('b'),q,[(cor('b'),0),(cor('b')+.2,1),(q-.1,1),(q,0)],-32,2);golpe(cor('b')+.15,-14);corte(q,-.2,10,-20);olas(q,cor('c')-.05,-27,3);[pasito(q+.2+.22*i,-16,.5-.2*i,i,'turistas' if i==0 else '') for i in range(4)];foto(q+.75,-15,.3)
# 3 en negro
arranque_negro()
# 4 sin voz: sonrie por fuera; por dentro carga peso; un amigo cava; sale completo
w=A1-S4;corte(S4,.2,20,-20);alegre(S4+w*.1,-19);risas(S4+w*.3,-19,'todo bien',.2)
w=A2-A1;corte(A1,-.2,22,-20);sube(A1+.02,w*.32,-20,1200,200,22,0,'baja');[golpe(A1+w*(.44+.13*i),-9-i*.5,nombre=('cae un peso' if i==0 else '')) for i in range(3)];triste(A1+w*.8,.7,-20)
w=A3-A2;corte(A2,.2,24,-20);[roce(A2+w*(.08+.2*i),.2,-13,300,3200,.3,80+i,'un amigo cava' if i==0 else '') for i in range(5)];[viaja14(A2+w*(.38+.18*i),.35,-18,0,.2,i,'se va el peso' if i==0 else '') for i in range(3)];respi(A2+w*.85,-18,0,.7)
w=A4-A3;corte(A3,-.2,28,-19);campo(A3,A4,-29,.4);abrazo(A3+w*.3,-15,'se abrazan');acorde(A3+w*.25,w*.7,-16,(60,64,67,72,76),29,2900)
corte(A4,.2,34,-19);olas(A4,CORTE,-29,5);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
