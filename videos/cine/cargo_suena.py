"""python cargo_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos y musica propia de «La ultima vez que te cargo»"""
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'corto_suena.py')).read())
def lapiz(a,b,g,nombre='',s=0):n=n_(b-a);q=np.arange(n)/SR;cubre(a,b,[(a,0),(a+.04,1),(b-.06,1),(b,0)],norm(filt(R(s).standard_normal(n),1800,7500)*(.15+np.clip(np.sin(q*TAU*7.5),0,1))),g,nombre)
def serie(a,b,w,fase=0.):   # un paso cada media vuelta de la zancada (sin(f) con f=w*t)
    t=a+(fase if fase>.05 else math.pi/w);o=[]
    while t<b-.06:o.append(t);t+=math.pi/w
    return o
import math;d=lambda n,m:E[m]-E[n]
# la tarde en que lo bajo
amb('chirping_birds',0,E['foto']+.05,-24,1500,8000,nombre='pajaros de la tarde',fa=.15,fb=.3);tela(.75,-14,3,'lo baja de sus brazos',.6);golpe(d('baja','nunca')*.86+.02,-15,-14,'sus pies en el suelo',130)
pasos(serie(E['nunca'],E['foto'],6.2),-16,92,2,'caminan de la mano');pasos(serie(E['nunca'],E['foto'],8.68,.2),-21,150,5)
# lo que no hubo
for i in range(6):
    if E['foto']+.35+i*.52<E['carro']-.1:tic(E['foto']+.35+i*.52,-18-(i%2)*2,.55)
tic(E['foto']+.34,-30,.5);luz_no(E['foto']+1.7,.9,-19,'el marco vacio')
a,b=E['carro'],E['cama'];fondo(a,b,-15,45,190,[(a,0),(a+.25,1),(b-.2,1),(b,0)],3,'el motor del carro')
for i in range(3):
    z=a+.38+i/.85
    if z<b-.2:aire(z-.18,.55,-19,260,1500,.5*(-1)**i,20+i,'pasa un farol' if i==0 else '',.5)
for i,z in enumerate(np.arange(E['cama']+.30,E['ultima']-.1,1/1.15)):golpe(z,-13,-14,'sube las gradas' if i==0 else '',80);madera(z+.03,-19,.55,i)
u=E['ultima'];l=d('ultima','crece');x=tt(.8);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(np.interp(x,[0,.4,.8],[62,92,70]))/SR))*(.4+.6*np.abs(R(6).standard_normal(len(x)))),380,2600)*env(.8,[(0,0),(.1,.5),(.5,1),(.8,0)])),u+.35,-23,.3,small=-10,name='rechina la puerta');madera(u+l*.90,-10,.8,2,'se cierra');tic(u+l*.90+.06,-14,.6)
# creciendo / trabajando
l=d('crece','corrias')/4
for i in range(4):z=E['crece']+i*l;lapiz(z+.04,z+.30,-17,'otra raya en el marco' if i==0 else '',i);A(modal([520*(1+.05*i),1240,2310],[.06,.04,.02],[1,.5,.3],.2,.4,i),z+l*.5,-20,.3*(-1)**i,small=-12,name='la caja de herramientas' if i==0 else '');pasos([z+.12+j*.349/1. for j in range(int((l-.1)/.349))],-20,88,i)
# antes y ahora
a,b=E['corrias'],E['espera'];amb('chirping_birds',a,b,-25,1500,8000,nombre='antes',fa=.2,fb=.3);pasos(serie(a,b,6.4),-18,90,3,'el va adelante')
for i,z in enumerate(serie(a,b,14)):golpe(z,-24+7*(z-a)/(b-a),-16,'corre para alcanzarlo' if i==0 else '',165)
a,b=E['espera'],E['comer'];fondo(a,b,-22,140,900,[(a,0),(a+.5,1),(b-.3,1),(b,0)],8,'ahora');pasos(serie(a,b,7.4),-17,100,7,'tu, adelante')
for i,z in enumerate(serie(a,b,4.2)):k=(z-a)/(b-a);golpe(z,-18-6*k,-17,'',84);madera(z+.10,-17-7*k,1.2,i,'su baston' if i==0 else '')
a,b=E['comer'],E['marco'];amb('chirping_birds',a,b,-24,1500,8000,nombre='te llama a comer',fa=.15,fb=.2);A(modal([1480,2950,4630],[.16,.09,.05],[1,.5,.3],.5,.3,1),a+.30,-19,.2,small=-10,name='el plato')
# te marca
a,b=E['marco'],E['ultllam'];T=a+(b-a)*.62;amb('crickets',a,E['ve'],-30,2200,7000,1,'noche',.3,.3)
for i,z in enumerate((.10,1.36)):
    if a+z<T-.3:vibra(a+z,-13,'te llama' if i==0 else '')
tic(T-.03,-9,.8);A(modal([240,470],[.06,.03],[1,.4],.2,.5,3),T+.02,-15,small=-14,name='lo cuelga')
a,b=E['ultllam'],E['ve'];T=a+(b-a)*.60
for i,z in enumerate((.12,1.37)):vibra(a+z,-14,'la ultima' if i==0 else '')
luz_no(T,1.1,-13,'se apaga');fondo(T+.3,b,-26,60,260,[(T+.3,0),(T+.9,1),(b-.3,1),(b,0)],9,'el cuarto callado')
# ve
a,b=E['ve'],E['abraza'];amb('chirping_birds',a,FIN_,-27,1500,8000,nombre='otra vez de dia',fa=.3,fb=.5);pasos(serie(a+.1,b,12),-13,105,11,'corre a buscarlo',.3);tela(b+.12,-11,13,'el abrazo',.7);golpe(b+.20,-17,-16,'',95)
a,b=E['alto'],E['envia'];aire(a+.1,1.5,-18,220,1600,0,15,'alla arriba',.5);fondo(a,FIN_,-27,160,1000,[(a,0),(a+.8,1),(FIN_-.8,.7),(FIN_,0)],16);pasos(serie(E['envia'],FIN_-.5,4.6),-19,88,17,'los dos')
# musica propia: piano desde la ultima llamada; las cuerdas entran con el abrazo
AC=[(33,(57,60,64,67)),(29,(57,60,65,69)),(36,(60,64,67,72)),(35,(59,62,67,71)),(33,(60,64,69,72)),(29,(60,65,69,72)),(36,(60,64,67,76))];ME=[(76,72),(72,69),(79,76),(79,74),(76,72),(77,76),(79,84)]
M0,L2=E['ultllam']+.1,E['abraza']-.05;mu=musica(M0,L2,AC,ME,2);cierra(mu,[(0,-90),(M0-.1,-12),(M0+2,-11),(L2-.6,-9),(L2+.2,-6),(E['cierra'],-7.5),(E['alto'],-6),(W_('cargo',-1)+.45,-6),(W_('cargo',-1)+1.0,-3),(FIN_,-3)],duck=3.5,gan=float(os.environ.get('GAN','1.5')))
