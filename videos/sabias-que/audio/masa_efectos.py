"""Efectos y mezcla de LA PLASTILINA (corto de 30 s).  python masa_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/masa.js
# 1 la mas famosa; nacio para limpiar paredes
z=pal('nació para')-.14;golpe(0,-15,nombre='arranque');aplasta21(.3,-11,-.1,'plastilina');aplasta21(.75,-12,.1,'',1.2,2);pop(pal('más famosa')-.05,-14,1.1,'¡pop!');corte(z,.2,3,-20);[roce(z+.25+.36*i,.3,-14,500,3200,.25*(-1)**i,i,'limpia la pared' if i==0 else '') for i in range(max(2,int((cor('b')-z-.4)/.36)))]
# 2 nadie la compraba; una maestra se la dio a los ninos
y=pal('Hasta que')-.14;x=pal('se la dio')-.12;corte(cor('b'),-.2,8,-22);triste(cor('b')+.25,.9,-18);roce(cor('b')+.5,.3,-20,900,4000,.2,4,'polvo');corte(y,.2,10,-21);brilla(y+.35,-14,.2,'una maestra');corte(x,-.2,12,-21);risas(x+.15,-14,'los niños');[aplasta21(x+.2+.3*i,-13,.25*(-1)**i,'' if i else 'a jugar',1.2+.1*i,i+4) for i in range(3)];acorde(x+.05,cor('c')-x-.15,-15,(60,64,67,72,76),41,2900)
# 3 en negro
arranque_negro()
# 4 sin voz: en la oficina no encaja; una puerta; la cocina; ¡que rico!
w=A1-S4;corte(S4,.2,20,-20);teclas(S4+.1,6,-19,.13,'oficina');mal(S4+w*.35,-14,'no sirve');mal(S4+w*.6,-15);triste(S4+w*.65,.5,-20)
w=A2-A1;corte(A1,-.2,22,-22);pasos(A1+.05,A1+w*.55,.33,-15,-.3,.1,'camina',3);madera(A1+w*.6,-12,.2,1.3,'abre la puerta',2);acorde(A1+w*.6,w*.38,-18,(57,60,64,69),43,2300)
w=A3-A2;corte(A2,.2,24,-21);roce(A2+.05,w*.9,-19,2500,9000,.2,5,'el sartén');metal19(A2+w*.3,-15,.2,'cocina');metal19(A2+w*.62,-16,.2,'');brilla(A2+w*.4,-14,.2)
w=A4-A3;corte(A3,-.2,28,-20);aplausos(A3,A4,-17,'¡qué rico!',2);acorde(A3+.05,w*.95,-13,(60,64,67,72,76),29,3000);[camp(A3+w*(.15+.1*i),[76,79,84,88,91][i],-16,.2*(i-2),.5) for i in range(5)]
corte(A4,.2,34,-20);aplasta21(A4+.2,-15,0,'');lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
