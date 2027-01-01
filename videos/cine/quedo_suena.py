"""python quedo_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos y musica propia de «El que se quedo». La primera parte (hasta 'ya') lleva el clip original: si existe CLIP (variable de entorno, wav) se pone ahi, bajito, en CLIP_EN segundos."""
import os,math;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'corto_suena.py')).read())
e_=E
def serie(a,b,w):
    t=a+math.pi/w;o=[]
    while t<b-.06:o.append(t);t+=math.pi/w
    return o
# la sala a medio vaciar
a,b=e_['ya'],e_['bien'];fondo(a,e_['suerte'],-29,90,500,[(a,0),(a+.4,1),(e_['suerte']-.2,1),(e_['suerte'],0)],3,'la sala vacia');tela(a+.45,-18,4,'se da la vuelta')
a,b=e_['bien'],e_['empacar'];tela(a+.5,-21,5);aire(a+1.6,1.6,-21,300,2200,.3,6,'la camara va atras',.6)
for i,z in enumerate((3.35,3.75,4.10)):crunch(a+z,-20,10+i,'aprieta la foto' if i==0 else '')
a,b=e_['empacar'],e_['suerte'];A(modal(np.array([1240,2310,3720]),[.06,.04,.02],[1,.5,.3],.3,.4,7),a+.52,-17,.1,small=-13,name='la taza');golpe(a+.98,-15,-15,'cierra la caja',110);A(norm(filt(R(8).standard_normal(n_(.28)),900,6500)*env(.28,[(0,0),(.02,1),(.24,.8),(.28,0)])),a+1.10,-19,.2,small=-13,name='la cinta')
a,b=e_['suerte'],e_['mundo'];pasos(serie(a,b,6.4),-16,98,9,'ella se va',.3)
# se cierra la puerta y cae el mundo
a,b=e_['mundo'],e_['sostiene'];c=J['cae'];madera(a+.60,-8,.75,2,'se cierra la puerta');golpe(a+.60,-11,-9,'',85);tic(a+.68,-14,.6);aire(c-.75,.78,-13,160,2000,0,11,'cae el mundo',.9);golpe(c+.02,-6,-3,'encima de el',42);A(norm(filt(R(12).standard_normal(n_(1.1)),40,700)*env(1.1,[(0,0),(.01,1),(.2,.4),(1.1,0)])),c+.02,-11,0,small=-12)
for i in range(3):madera(c+.35+i*.28,-20-i*2,.5+.05*i,20+i,'crujen las tablas' if i==0 else '')
# nadie aplaude
a,b=e_['sostiene'],e_['lejos'];fondo(a,b,-27,70,420,[(a,0),(a+.2,1),(b-.2,1),(b,0)],13,'el teatro vacio')
for i in range(2):A(norm(filt(R(14+i).standard_normal(n_(.05)),700,5200)*env(.05,[(0,0),(.004,1),(.05,0)])),a+.9+1.1*i,-26,.3*(-1)**i,small=-9,big=-6,name='ni un aplauso' if i==0 else '')
for i in range(3):gota(a+.35+.9*i,-24,1.2,'una gota de sudor' if i==0 else '')
# ella llego lejos
a,b=e_['lejos'],e_['toca'];aire(a+.15,1.6,-15,180,2300,0,16,'sube la camara',.7);amb('crickets',a+1.2,b,-28,2200,7000,nombre='alla arriba',fa=.5,fb=.2);brillo(a+1.75,-16,784,17,'las luces de su casa');pasos(serie(a+1.0,b-.2,8.),-25,150,18)
# y tu
a,b=e_['toca'],e_['suelta'];A(sub(.26,78,46,.02,.10,1.4,.3),a+.18,-13,small=-18,name='su corazon');A(sub(.26,62,42,.02,.10,1.4,.3),a+.42,-16,small=-18);A(sub(.26,78,46,.02,.10,1.4,.3),a+1.05,-14,small=-18)
a,b=e_['suelta'],e_['quien'];tela(a+.35,-17,19,'baja los brazos');aire(a+.50,1.1,-17,300,3600,0,21,'y el mundo flota',.5);brillo(a+.62,-13,659,22)
a=e_['quien'];tic(a+.10,-13,.6);A(norm(filt(R(23).standard_normal(n_(.7)),150,1500)*env(.7,[(0,0),(.1,.6),(.5,1),(.7,0)])),a+.12,-19,0,small=-13,name='abre la puerta');amb('chirping_birds',a+.3,FIN_,-22,1500,8000,nombre='afuera',fa=.5,fb=.5);pasos(serie(a+.7,FIN_-.5,6.2),-17,92,24,'sale')
if os.environ.get('CLIP'):
    import soundfile as sf
    z,sr=sf.read(os.environ['CLIP']);z=z.mean(1) if z.ndim>1 else z;A(norm(z),float(os.environ.get('CLIP_EN','0')),float(os.environ.get('CLIP_DB','-20')),0,name='el clip')
AC=[(33,(57,60,64,69)),(29,(57,60,65,69)),(36,(60,64,67,72)),(31,(59,62,67,74)),(33,(60,64,69,72)),(29,(60,65,69,76)),(36,(60,64,67,76))];ME=[(76,72),(69,72),(79,76),(74,79),(81,76),(77,81),(84,88)]
M0,L2=e_['sostiene']+.1,e_['toca']+.9;mu=musica(M0,L2,AC,ME,2);f=J['subs'][-1][1];cierra(mu,[(0,-90),(M0-.1,-12),(M0+1.8,-11),(L2-.6,-9),(L2+.2,-6),(e_['quien'],-7),(f-.2,-5.5),(f+.3,-3),(FIN_,-3)],duck=3.5,gan=float(os.environ.get('GAN','1.3')))
