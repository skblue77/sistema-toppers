"""Efectos y mezcla de PUNCH, el monito del peluche.  python punch_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
def monito(t,g=-16,p=0,k=1.,n='monito',m=2,triste=0):
    """gritito de macaco bebe hecho con codigo: 'cuu' corto que sube (contento) o baja (triste)"""
    for i in range(m):
        d=.17+.05*(i%2);q=tt(d)/d;f=(620+60*i)*k*((1.12-.30*q) if triste else (.86+.36*np.sin(np.pi*q*.7)));voz14(f,np.sin(np.pi*q)**.7,g-2*i,t+.24*i,p,n if i==0 else '',ar=(1,.5,.22,.1),s=2300+i)
def grune(t,g=-17,p=0,n='los otros monos',m=3):
    for i in range(m):
        d=.15;q=tt(d)/d;voz14((300+40*(i%2))*(1.1-.25*q),np.sin(np.pi*q)**.5,g-1.5*i,t+.19*i,p,n if i==0 else '',ruido=.35,s=2340+i)
# 1 el telefono: corazones y la camara entra
a=pal('Casi nadie')-.14;x=pal('abrazado')-.1
notif(.02,-13,-.2);[pop(.2+.17*i,-19,.9+.08*(i%4),'corazones' if i==0 else '') for i in range(8)];sube(.35,x-.2,-20,300,1500,1,0,'entra al teléfono');monito(1.35,-17,-.2,1.05,'monito contento');abrazo(x+.15,-16);amb('q_pajaros',.2,a,-33,500,8000)
# 2 se van
corte(a,.2,3,-21);publico(a,a+1.2,-26,2,'la gente se va');pasos(a+.1,C('b')-.4,.27,-19,-.6,.7,'se alejan',3);noche(a+.8,C('b'),-31,1,'noche');triste(pal('lo que pasó')-.05,1.1,-22,'¿y después?')
# 3 Punch y el biberon; la mama de espaldas
b=pal('y su mamá')-.14;corte(C('b'),-.2,8,-21);amb('q_pajaros',C('b'),b,-31,500,8000,3);cristal13(C('b')+.2,4,-20,76,'se llamaba Punch');[glup(C('b')+.9+.42*i,-16,.2,1.2,'toma leche' if i==0 else '') for i in range(3)];pop(pal('de Japón')-.05,-15,.9,'Japón');corte(b,.2,10,-22);viento10(b,C('c'),-22,4,'viento');monito(b+.75,-17,-.4,.95,'la llama',2,1);gotas(b+1.5,2,-20,-.3)
# 4 le dieron un peluche; lo corrian; se iba a abrazarlo
d=pal('Le dieron')+.1;e=pal('Y cuando los')-.14;f=pal('se iba')-.14;corte(C('c'),.2,14,-21);sube(d-.25,.55,-19,400,1900,4,.4,'llega el peluche');brilla(d+.4,-15,.3,'¡un peluche!');monito(d+.5,-16,-.3,1.15);corte(e,.25,16,-19);galope(e+.05,f-.05,-13,-.7,.5,'corren',4);grune(e+.25,-15,-.5);grune(pal('lo corrían')-.05,-14,-.4,'¡fuera!',4);monito(e+.85,-17,.5,1.1,'huye',3,1);corte(f,-.2,18,-22);espacio(f,C('d'),[(f,0),(f+.2,1),(C('d')-.2,1),(C('d'),0)],-34,(45,52,57),'su cueva');abrazo(pal('se iba')+.35,-14);respi(f+.75,-19,-.1,.6,'respira')
# 5 siempre volvia; uno lo abrazo
g=pal('Hasta que')-.14;h=pal('uno lo abrazó')-.12;corte(C('d'),.2,24,-21);tictac(C('d')+.1,g,.28,-20,.3,'pasan los días');u=(g-C('d'))/3;[pasos(C('d')+u*i+.08,C('d')+u*i+.36,.09,-15,-.6+.2*i,-.4+.2*i,'se acerca' if i==0 else '',5+i) for i in range(3)];corte(g,-.2,26,-22);tono(g+.1,h-g-.1,196,262,-25,.3,'¿y ahora?');abrazo(h,-11,'¡el abrazo!');lat(h+.1,-12);acorde(h+.05,C('e')-h-.1,-14,(60,64,67,71,76),50,2700);monito(h+.55,-17,.1,1.1,'feliz')
# 6 el peluche solo; la estrella; la familia (muy suave)
k=pal('Pero alcanzó')-.14;m=pal('lo que era')-.14;tecla_p(C('e')+.05,69,-17,-.1,2.2,'piano');tecla_p(C('e')+.75,65,-18,.1,2.0);tecla_p(C('e')+1.45,60,-19,0,2.0);viento10(C('e'),k,-29,6,'noche de invierno');[camp(k+.05+.14*i,[72,76,79,84,88][i],-19,.1*i-.2,1.6,'la estrella' if i==0 else '') for i in range(5)];corte(m,.2,34,-23);acorde(m+.05,C('f')-m-.1,-14,(57,60,64,69,72,76),52,2800);monito(m+.7,-18,-.3,1.1,'la familia');monito(m+1.1,-20,.4,.9,'');amores(m+.4,4,-22,79)
# 7 tu tambien; llega alguien
o=pal('mientras llega')-.14;w=pal('que te abrace')-.1;corte(C('f'),.2,40,-22);tictac(C('f')+.2,o,.55,-20,.4,'tu cuarto de noche');roce(C('f')+.35,.5,-19,300,1800,-.1,3,'abraza la almohada');respi(C('f')+1.0,-19,0,.7,'suspiro');corte(o,.2,42,-22);lluvia11(o,w+.2,-25,2.);pasos(o+.25,w-.3,.26,-14,.8,.2,'llega alguien',8);abrazo(w,-11,'te abraza');lat(w+.15,-12);acorde(w,C('g')-w,-14,(55,60,64,67,72,76),54,2900)
# 8 enviaselo
z=pal('a esa persona…');q=pal('cuando no tenías');corte(C('g'),0,56,-22);envia(C('g')+.35,z+.4);notif(pal('que te abrazó')+.05,-15);pop(q-.35,-16,.8,'se acuerda');abrazo(q,-15);lat(q+.3,-12);gotas(q+.7,2,-21,.1)
redoble()
if __name__=='__main__':mezclar(sube=C('f')-.2)
