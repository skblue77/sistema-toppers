"""Efectos y mezcla de NINTENDO (corto de 30 s).  python nivel_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/nivel.js
def juego(a,b,g=-18,n='juego viejo'):
    """bips de una pelotita que rebota"""
    t=a;i=0
    while t<b-.06:tono(t,.05,(480,960)[i%2],(480,960)[i%2],g,.3*(-1)**i,n if i==0 else '');t+=.34;i+=1
# 1 empezo haciendo cartas
z=pal('haciendo cartas?')-.12;m=pal('Nintendo')-.12;golpe(0,-15,nombre='arranque');juego(.08,m-.03);corte(m,.2,3,-20);roce(m+.08,.22,-15,700,5200,.1,4,'pincel');roce(m+.42,.22,-16,700,5200,-.1,6);corte(z,-.2,5,-20);golpe(z+.02,-11,nombre='cartas');[hoja(z+.05+.07*i,-13-i*.6,-.3+.15*i,'abanico' if i==0 else '') for i in range(5)];pop(z+.25,-13,1.2,'la carta');alegre(z+.4,-17)
# 2 pasan 88 anos; su primera consola
q=pal('hasta su')-.1;corte(cor('b'),.2,8,-20);sube_num(cor('b')+.1,q-.05,24,-17,'los años');[hoja(cor('b')+.15+.24*i,-20,.4*(-1)**i) for i in range(max(2,int((q-cor('b')-.2)/.24)))];corte(q,-.2,10,-20);golpe(q+.04,-9,nombre='la consola');juego(q+.35,cor('c')-.1,-19,'');acorde(q+.15,max(.8,cor('c')-q-.25),-18,(60,64,67,72),21,2700)
# 3 en negro
arranque_negro()
# 4 sin voz: a todos les va bien menos a el; hornea; abre su panaderia; sube de nivel
w=A1-S4;corte(S4,.2,20,-20);campo(S4,A1,-31,.4);[pop(S4+.12+w*.0+.22*i,-14,1.+.15*i,'los demás' if i==0 else '') for i in range(3)];triste(S4+w*.5,.8,-20)
w=A2-A1;corte(A1,-.2,22,-21);noche(A1,A2,-33,3);[golpe(A1+w*(.1+.09*i),-19,nombre='amasa' if i==0 else '') for i in range(5)];respi(A1+w*.2,-20,-.2,.7);loza(A1+w*.62,-22,.3);brilla(A1+w*.8,-15,.2,'le salió')
w=A3-A2;corte(A2,.2,24,-20);publico(A2,A3,-30,4,'la calle');camp(A2+w*.12,84,-16,.4,.8,'abre la panadería');pasos(A2+w*.05,A2+w*.7,.15,-17,-.7,.1,'llega gente');camp(A2+w*.55,88,-18,.4,.7);alegre(A2+w*.66,-16)
w=A4-A3;corte(A3,-.2,28,-19);fila([A3+.06+.07*i for i in range(6)],(60,64,67,72,76,84),-12,'¡sube de nivel!');golpe(A3+.1,-11);acorde(A3+.45,w*.6,-16,(60,64,67,72,76),29,3000);aplausos(A3+w*.25,A4,-20,'',4);sube_num(A3+w*.3,A3+w*.85,10,-22)
corte(A4,.2,34,-19);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
