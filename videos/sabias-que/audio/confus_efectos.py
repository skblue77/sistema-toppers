"""Efectos y mezcla de EL ANO DE LA CONFUSION (445 dias).  python confus_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
# 1 el ano eterno; 445 dias
a=pal('hubo uno')-.14;w=pal('445')-.1;golpe(0,-13,nombre='arranque');[madera(.15+.62*i,-14,-.2,.7,'empuja la piedra' if i==0 else '',i) for i in range(int(a/.62))];roce(.1,a-.2,-21,200,900,-.2,2,'piedra que se arrastra');golpe(pal('eterno')-.08,-12,nombre='ETERNO');corte(a,.2,3,-21);sube_num(a+.1,w+.7,16,-17,'los días suben');[hoja(a+.15+.22*i,-16,.3*(-1)**i,'hojas del calendario' if i==0 else '') for i in range(int((C('b')-a)/.22)-1)];golpe(w+.75,-9,nombre='445')
# 2 Roma; la fiesta sin cosecha
b=pal('El calendario')-.1;d=pal('que la fiesta')-.14;corte(C('b'),-.2,8,-21);publico(C('b'),d,-24,2,'la plaza');piedra=[martilla([b+.05],-13,.1,'la tabla')];pop(b+.55,-15,.8,'¿qué día es hoy?');corte(d,.2,10,-22);viento10(d,C('c'),-20,3,'campo vacío');mal(pal('sin cosecha')-.05,-16,'¿y la cosecha?')
# 3 Cesar no lo borro; +90
e=pal('no borró')-.1;f=pal('Le agregó')-.14;x=pal('90 días')-.1;corte(C('c'),-.2,14,-21);tronpa(C('c')+.15,.8,-16,0,'Julio César');mal(e+.12,-14,'no');corte(f,.2,16,-22);[golpe(x+.25*i,-12,nombre='+30' if i==0 else '') for i in range(3)];acorde(x+.5,C('d')-x-.6,-16,(55,60,64,67),40,2500);brilla(x+.8,-16,.2,'+90 días')
# 4 la confusion; todo en su lugar
g=pal('Después de')-.14;z=pal('en su lugar')-.1;corte(C('d'),.2,20,-21);publico(C('d'),g,-17,5,'nadie entiende');[pop(C('d')+.1+.12*i,-14,.8+.1*i) for i in range(4)];mal(pal('de la confusión')-.05,-14,'confusión');corte(g,-.2,22,-21);[toque(g+.4+.05*i,-13,.6*(-1)**i,.9+.03*i,'los meses encajan' if i==0 else '',i) for i in range(12)];acorde(z,C('e')-z-.1,-13,(60,64,67,72,76),42,2900);camp(z,84,-14,0,.9,'1 de enero')
# 5 tu tambien
h=pal('De esos en')-.14;y=pal('fuera de fecha')-.1;corte(C('e'),.2,30,-22);tictac(C('e')+.1,h,.5,-17,.2,'tu cuarto');corte(h,.2,32,-22);[golpe(h+.1+i*(y-h)/4,-13,nombre='sello' if i==0 else '') for i in range(4)];golpe(y,-9,nombre='fuera de fecha')
# 6 no fue perdido; te estaba acomodando
k=pal('A lo mejor',1)-.14;m=pal('acomodando')-.1;corte(C('f'),.2,40,-22);viento10(C('f'),k,-25,6,'el atardecer');corte(k,-.2,42,-21);[toque(k+.25+.09*i,-12,-.4+.2*i,.8+.06*i,'escalones' if i==0 else '',20+i) for i in range(5)];pasos(k+.6,C('g')-.1,.24,-15,-.5,.4,'sube',4);acorde(m-.1,C('g')-m,-13,(57,60,64,69,72,76),44,2900);brilla(m+.3,-15,.3,'la puerta')
# 7 a esa persona
u=pal('a esa persona…');q=pal('larguísimo.');corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(pal('que tuvo')+.05,-15);lat(q-.1,-12);lat(q+.6,-13)
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
