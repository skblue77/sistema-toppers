"""Efectos y mezcla de RAUL JIMENEZ (la banda).  python raulj_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=cor
# 1 la banda de cerca; la radiografia y la grieta
a=pal('Debajo…')-.12;w=pal('se le rompió')-.08;m=pal('no la usa')
publico(0,a,-25,1,'el estadio, lejos');golpe(0,-12,nombre='arranque');roce(.05,.3,-17,300,2600,-.4,1,'se aprieta la banda');roce(.32,.25,-19,300,2600,.4,2);lat(.55,-15,'respira hondo');pop(m-.05,-15,.9,'etiqueta');mal(m+.40,-15,'no es moda')
corte(a,.2,3,-21);sube(a,.6,-15,300,2600,3,.2,'pasa la radiografía');zumbe(a+.1,C('b')-.05,-25,96,'luz de rayos X');crac(w+.05,-9,3,'la grieta');crac(w+.22,-13,5);golpe(w+.05,-11);brilla(w+.5,-20,.2);lat(w+.95,-14);lat(w+1.6,-16)
# 2 el partido; el choque se congela y el sonido se va
b=pal('En un partido')-.12;c_=pal('chocaron')-.12;x=c_+.80
corte(C('b'),-.2,8,-20);publico(C('b')+.05,x,-18,2,'el partido');golpe(C('b')+.12,-12,nombre='RAÚL JIMÉNEZ');corredores(C('b')+.1,b,-19,'entra corriendo')
corte(b,.2,10,-22);silbido(b+.12,-19,.3,'árbitro');pelota(b+.22,-12,.5,'viene el balón');corredores(b+.3,c_,-16,'los dos corren',-.5,.4,.14)
corte(c_,0,12,-21);sube(c_+.1,.68,-17,200,1500,12,0,'los dos saltan');congela(x,-11,0,'se congela');golpe(x,-9,f=80,nombre='el choque, sordo');A(modal([2930,2943],[1.3,1.2],[1,.8],1.9,.02,4),x+.06,-27,0,name='zumba el oído');lat(x+.95,-13,'un latido')
# 3 la camilla; ocho meses
d=pal('Y pasó')-.14;e=pal('sin poder jugar')-.1;corte(C('c'),-.2,14,-20)
corredores(C('c')+.05,d,-16,'corren con la camilla',-.4,.4,.17);maquina(C('c')+.1,d,.42,-20,.3,'máquina del hospital');[viaja14(C('c')+.18+.43*i,.3,-23,-.3,.3,i,'pasan las lámparas' if i==0 else '') for i in range(int((d-C('c'))/.43))];clon(C('c')+.95,-18,.9,.1,'se abren las puertas')
corte(d,.2,16,-22);[hoja(d+.08+(e+.15-d-.08)*i/8,-15,.3*(-1)**i,'pasan los meses' if i==0 else '') for i in range(1,8)];golpe(e+.02,-13,nombre='ocho');viento10(d,C('d'),-29,3,'detrás de la ventana');publico(d+.2,C('d')-.1,-33,9);triste(e+.35,1.0,-23,'sin jugar')
# 4 vuelve; se pone la banda; el espejo
f=pal('Con una banda');g=pal('justo donde')-.14;h=pal('donde se rompió')-.02;corte(C('d'),-.2,20,-21);pasos(C('d')+.1,f-.1,.30,-15,-.1,.1,'sale del túnel',4);publico(C('d'),g,-23,4,'lo esperan');golpe(C('d')+.14,-13,nombre='VOLVIÓ');roce(f,.4,-17,300,2400,0,6,'sube la banda');clon(f+.5,-11,.8,0,'como armadura');golpe(f+.5,-10);brilla(f+.62,-18,.2)
corte(g,.2,22,-22);toque(g+.25,-18,-.4,.8,'el vestidor');zumbe(h,h+.8,-26,220,'la grieta debajo');camp(h+.45,71,-17,.2,.8,'ya sanó');camp(h+.6,76,-17,.2,.9);lat(h+.8,-14)
# 5 el Mundial; el centro; el cabezazo; gol
i_=pal('metió su primer')-.14;j=pal('¿Con qué?')-.14;k=pal('Con la cabeza.')+.14;l=min(k+.46,C('f')-.75);corte(C('e'),-.2,30,-20);publico(C('e'),j,-17,5,'el estadio lleno');golpe(C('e')+.12,-12,nombre='11 de junio');aplausos(C('e')+.1,i_,-24)
corte(i_,.2,32,-22);pelota(i_+.05,-12,-.7,'el centro');viaja14(i_+.1,j-i_-.1,-18,-.7,.2,33,'viene en cámara lenta');lat(i_+.5,-14,'todo va lento');lat(i_+1.2,-13)
sube(j,k-j-.03,-15,180,1700,34,0,'crece');congela(j+.05,-20);pelota(k,-6,0,'¡con la cabeza!');golpe(k,-8);aire(k+.4,.3,-14,500,2600,0,35,'viene a la cámara');red(l,-9,.3,'¡entra!');publico(l,C('f')+.1,-10,6,'¡GOL!');gente22(l,C('f')-.05,-14,'gritan gol',3);tronpa(l+.1,.5,-17,-.3)
# 6 el corazon roto; brinca la grieta
n=pal('te rompieron')-.06;o=pal('también puedes')-.14;q=pal('volver a ganar');corte(C('f'),.2,40,-22);noche(C('f'),o,-34,2,'atardece');lat(C('f')+.25,-12);crac(n,-9,8,'el corazón');golpe(n,-13);roce(o-.52,.4,-15,300,2600,0,9,'se pone su banda')
corte(o,-.2,42,-20);pasos(o+.05,o+.45,.14,-13,-.6,-.3,'corre',5);sube(o+.4,.75,-17,400,2200,43,0,'brinca su grieta');golpe(q+.42,-11,nombre='cae del otro lado');acorde(q+.42,C('g')-q-.4,-14,(60,64,67,72,76),44,2900,'vuelve a ganar');metal19(q+.5,-15,.3,'la copa')
# 7 a esa persona
u=pal('a esa persona…');r=pal('que le tiene miedo')-.14;s=pal('a volver a intentarlo')+.05;corte(C('g'),0,56,-22);envia(u+.18,max(r,u+.6));corte(r,.2,58,-22);viento10(r,s,-24,7,'solo, con su miedo');rugido(r+.12,-21,.2,.6,'la sombra');notif(r+.38,-14)
aire(s+.2,.4,-17,300,2200,0,59,'la sombra se va');[pelota(s+.52*i,-13,.3,'bota el balón' if i==0 else '') for i in range(1,3)];camp(s+.1,72,-15,0,.8,'otra vez');camp(s+.25,79,-15,0,.9);lat(s+.5,-12)
redoble()
if __name__=='__main__':mezclar(sube=C('f')-.2)
