"""Efectos y mezcla de DI MARÍA.  python dimari_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
C=lambda k:cor(k)
# 1 rompio una carta sin abrirla
a=pal('rompió una carta')-.12;golpe(0,-15,nombre='arranque');publico(0,a,-18,1,'el estadio');pelota(.25,-12,.2,'patea');pelota(.75,-13,.3);silbato(.1,.35,-21,.3);corte(a,.2,3,-20);rompe(pal('rompió una carta')+.15,-9,0,'rompe la carta');hoja(pal('sin abrirla?'),-15,.3)
# 2 de nino: carbon y bicicleta
b=pal('ayudaba a su papá')-.12;d=pal('Y su mamá')-.12;corte(C('b'),-.2,8,-21);campo(C('b'),b,-27,.3);[pelota(C('b')+.2+.35*i,-14,.2*(-1)**i,'de niño' if i==0 else '') for i in range(3)];corte(b,.2,10,-21);[roce(b+.25+.5*i,.32,-14,300,2600,.2*(-1)**i,i,'palea carbón' if i==0 else '') for i in range(max(2,int((d-b-.4)/.5)))];[madera(b+.5+.5*i,-17,.2,.6,'',i) for i in range(2)];corte(d,-.2,12,-21);lluvia11(d,C('c'),-23,2);pedalea(d+.1,C('c')-.1,-17,0,'en bicicleta');timbre(pal('en bicicleta.')+.05,-14,.3)
# 3 final del Mundial, lesionado
e=pal('Pero')-.15;corte(C('c'),.2,14,-20);publico(C('c'),e,-17,4,'la final');brilla(pal('a la final')+.1,-14,.3,'la copa');corte(e,-.2,16,-20);golpe(pal('lesionado.')-.05,-10,nombre='lesionado');triste(pal('lesionado.')+.3,.7,-20)
# 4 la carta: no la abrio, la rompio
f=pal('No la abrió.')-.12;g=pal('La rompió.')-.12;h=pal('Y dijo:')-.12;corte(C('d'),.2,20,-21);hoja(pal('una carta.')-.1,-12,.2,'llega la carta');corte(f,-.2,22,-21);mal(f+.3,-15,'no la abre');corte(g,.2,24,-19);rompe(g+.12,-7,0,'¡la rompe!');rompe(g+.4,-11,.3,'');corte(h,-.2,26,-21);golpe(pal('aquí decido yo.')-.05,-10,nombre='aquí decido yo');acorde(h+.05,C('e')-h-.1,-18,(52,59,64,67),46,2000)
# 5 no jugo; perdieron
j=pal('Y perdieron.')-.15;corte(C('e'),.2,34,-21);publico(C('e'),j,-23,6,'en la banca');lat(C('e')+.3,-13);corte(j,-.2,36,-21);silbato(j+.05,.8,-18,.1,'se acabó');gotas(j+.4,4,-14,0,.25,'lágrimas');triste(j+.3,.9,-19)
# 6 siete anos despues, el gol de otra final
k=pal('metió')-.15;l=pal('Y fueron campeones.')-.15;corte(C('f'),.2,40,-21);sube_num(C('f')+.05,k-.1,7,-15,'siete años');pasos(C('f')+.1,k,.2,-17,-.3,.3,'sigue');corte(k,-.2,42,-20);pelota(k+.12,-9,-.1,'¡tira!');aire(k+.15,.4,-15,500,2400,-.2,3);red(k+.55,-8,.3);publico(k+.5,C('g'),-13,8,'¡gol!');corte(l,.2,44,-20);aplausos(l,C('g'),-18,'campeones',6);acorde(l+.05,C('g')-l-.1,-14,(55,60,64,67,72,76),47,3000);brilla(l+.3,-14,.3)
# 7 que hoy no te toque
m=pal('no quiere decir')-.12;corte(C('g'),.2,46,-21);hoja(C('g')+.2,-15,.2,'la lista');triste(C('g')+.6,.8,-20);corte(m,-.2,48,-21);campo(m,C('h'),-26,.6);pasos(m+.1,C('h')-.1,.32,-13,-.3,.2,'sigue caminando');acorde(m+.05,C('h')-m-.1,-15,(60,64,67,72,76),49,2900);brilla(pal('que nunca.')+.1,-15,.3)
# 8 a tu amigo al que no le llega su dia
u=pal('a tu amigo…');z=pal('no le llega su día.');corte(C('h'),0,52,-22);envia(C('h')+.35,u+.4);notif(pal('al que todavía')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
