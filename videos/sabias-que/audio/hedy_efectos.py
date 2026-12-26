"""Efectos y mezcla de HEDY LAMARR.  python hedy_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
C=lambda k:cor(k)
# 1 una estrella de cine ayudo a crear la idea del wifi
a=pal('ayudó a crear')-.12;n=pal('usa tu wifi?')-.12;golpe(0,-15,nombre='arranque');aplausos(.05,a,-21,'estreno',1);[foto(.25+.42*i,-14,.5*(-1)**i,'fotos' if i==0 else '') for i in range(max(2,int((a-.3)/.42)))];corte(a,.2,3,-20);lapiz(a+.1,n-.1,-17,'dibuja la idea');brilla(a+.3,-15,0,'idea');corte(n,-.2,5,-20);[bip(n+.2+.3*i,-17,.3) for i in range(3)];alegre(n+.35,-16)
# 2 todos hablaban de su cara, nadie de sus ideas
b=pal('de su cara…')-.12;c=pal('nadie de sus ideas.')-.15;corte(C('b'),.2,8,-21);acorde(C('b')+.05,max(.8,b-C('b')-.1),-18,(57,60,64,69),8,2400);brilla(C('b')+.3,-16,0,'Hedy Lamarr');corte(b,-.2,10,-20);publico(b,c,-22,2);[pop(b+.12+.28*i,-14,.9+.12*i,'¡qué ojos!' if i==0 else '') for i in range(3)];foto(b+.5,-15,-.4,'');corte(c,.2,12,-21);hoja(c+.1,-14,-.2,'sus ideas');hoja(c+.3,-16,.2);cig(c+.5,C('c')-.05,-25,.8);triste(c+.6,.9,-20)
# 3 en plena guerra invento una señal que saltaba
s=pal('iba saltando…')-.12;p=pal('nadie la bloqueara.')-.15;corte(C('c'),.2,14,-21);avion15(C('c'),s,-19,-.7,.6,'aviones');lapiz(C('c')+.2,s-.2,-20,'');radio(C('c')+.5,s,-25,'la radio');corte(s,-.2,16,-20);salta18(s+.02,p,.385,-13);corte(p,.2,18,-20);salta18(p+.02,C('d'),.385,-15,'',3);aplasta(p+.02,C('d'),.385,-13)
# 4 no le hicieron caso; nunca le pagaron
g=pal('nunca le pagaron.')-.12;corte(C('d'),.2,20,-21);hoja(C('d')+.15,-14,-.2,'enseña su idea');mal(C('d')+.45,-14,'no, gracias');triste(C('d')+.8,.8,-20);corte(g,-.2,22,-21);noche(g,C('e'),-30,4);monedita(g+.15,-15,.3,84,'cero');golpe(g+.12,-13);respi(g+.7,-17,0,.9)
# 5 a ti tambien te han visto solo por fuera
k1=pal('Qué bonita.')-.1;k2=pal('Qué callado.')-.1;k3=pal('Qué raro.')-.1;corte(C('e'),.2,34,-21);vacio(C('e'),k1,-27);[pop(C('e')+.4+.3*i,-16,.8,'te señalan' if i==0 else '') for i in range(2)]
for i,t in enumerate((k1,k2,k3)):corte(t,.2*(-1)**i,36+i,-20);golpe(t+.1,-11,nombre='le pegan la etiqueta' if i==0 else '');roce(t+.05,.12,-15,900,6500,0,40+i)
mal(k3+.45,-17)
# 6 nadie te pregunta que llevas en la cabeza
q=pal('qué llevas')-.12;corte(C('f'),.2,44,-21);pasos(C('f'),q,.24,-18,-.6,.6,'pasan de largo');triste(C('f')+.4,.9,-21);corte(q,-.2,46,-20);[pop(q+.1+.07*i,-15,.8+.09*i,'todo lo que piensas' if i==0 else '') for i in range(7)];acorde(q+.1,C('g')-q-.15,-14,(60,64,67,71,76),47,3000);brilla(q+.5,-15);alegre(q+.6,-16)
# 7 a esa persona
u=pal('esa persona…');z=pal('de lo que le dicen.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que vale más')+.05,-15);lat(z-.1,-12);lat(z+.5,-13)
redoble()
if __name__=='__main__':mezclar()
