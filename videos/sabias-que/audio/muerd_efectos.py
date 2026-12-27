"""Efectos y mezcla de LA MORDIDITA (agresion tierna, corto de 30 s).  python muerd_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
A1,A2,A3,A4=PARTES(.19,.38,.56,.74)     # las mismas partes que motor/muerd.js
# 1 ñam en el cachete; no esta loco
z=pal('no es que esté')-.14;mord(0,-9,.1,1.,'¡ñam!');golpe(0,-15,nombre='arranque');tono(.12,z*.36,240,560,-19,.4,'el cachete se estira');pop(z*.43,-9,.7,'¡se suelta!');jalea(z*.44,-13,-.1,'bamboleo');amores(z*.47,3,-20);mord(z*.64,-10,.2,1.2,'ñam');mord(z*.73,-12,.2,1.35);tono(z*.78,z*.15,260,470,-22,.4);pop(z-.12,-12,.8)
w=z+.49;corte(z,.2,3,-21);golpe(z+.06,-11,nombre='sello: LOCO');lapiz(z+.2,w-.05,-22,'apunta');roce(w,.2,-13,700,5000,.1,4,'tachado');camp(w+.25,84,-14,.3,.7,'no está loco')
# 2 el estudio; el ternurometro; por donde salir
y=pal('Es tanto')-.14;x=pal('que tiene que')-.14;d=pal('por algún lado.')-.06;corte(cor('b'),-.2,8,-21);[pop(cor('b')+.18+.21*i,-15-2*(i%3),1.1+.15*(i%4),'plástico de burbujas' if i==0 else '') for i in range(int((y-cor('b')-.2)/.21))];ladra(cor('b')+.75,-18,.4,1.7,'cachorrito');brilla(pal('agresión tierna.')-.05,-16,.2,'agresión tierna')
corte(y,.2,10,-21);sube_num(y+.05,y+.72*(x-y),14,-18,'sube el ternurómetro');sube(y+.1,.7*(x-y),-19,300,2600,2,0,'presión');chirrido(y+.4,-20,-.3,1.4,'ay, qué ternura');loza(y+.72*(x-y),-13,.4,'¡revienta!');amores(y+.76*(x-y),4,-19)
corte(x,-.2,12,-22);[jalea(x+.12+.3*i,-16,.5*(-1)**i,'busca por dónde salir' if i==0 else '',.9+.1*i) for i in range(int((d-x-.15)/.3))];latidos(x+.05,d,.4,-13);pop(d,-7,.6,'¡dientitos!');camp(d+.03,88,-13,.1,.8);mord(d+min(.62,(cor('c')-d)*.45),-9,.2,1.,'¡ñam!');tono(d+.7,max(.1,cor('c')-d-.8),240,430,-22,.4)
# 3 en negro
arranque_negro()
# 4 sin voz: la pareja; la abuela; el pie del bebe; los viejitos; la marca
v=A1-S4;corte(S4,.2,20,-21);mord(S4+.12,-10,.2,1.05,'mordidita');tono(S4+.2,.4,250,480,-22,.4);pop(S4+.25,-14,1.,'¡oye!');risas(S4+v*.55,-19,'risas',-.2);acorde(S4+.05,v,-19,(60,64,67),40,2300)
v=A2-A1;corte(A1,-.2,22,-22);aplasta21(A1+.1,-12,-.3,'aprieta cachetes',1.2,1);aplasta21(A1+.45,-12,.3,'',1.1,2);chirrido(A1+.3,-17,.1,1.5,'¡ay, ay!');acorde(A1+.05,v,-19,(62,65,69),41,2300)
v=A3-A2;corte(A2,.2,24,-22);[mord(A2+.12+.26*i,-14,-.2,1.5,'ñam en el piecito' if i==0 else '') for i in range(3)];bebe21(A2+.2,-13,.4,1.2,'el bebé se ríe');bebe21(A2+.62,-14,.4,1.35,'');acorde(A2+.05,v,-18,(64,67,72),42,2500)
v=A4-A3;corte(A3,-.2,28,-21);hojas16(A3,A4,-24,'otoño',3);mord(A3+.2,-13,.2,.95,'otra mordidita');acorde(A3+.05,v*.95,-13,(60,64,67,72,76),29,2800);amores(A3+v*.35,4,-20)
v=CORTE-A4;corte(A4,.2,34,-23);noche(A4,CORTE,-25,8);triste(A4+.15,.8,-20,'la marca se borra');gotas(A4+v*.45,1,-15,-.2,.3,'una lágrima');lat(A4+v*.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar(sube=cor('c'))
