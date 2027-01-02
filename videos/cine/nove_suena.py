"""python nove_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «cuando alguien deja de quererte, deja de verte»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def desvanece(t,d,g,nombre='',arriba=0):   # alguien se borra (o vuelve)
    q=tt(d);f=np.interp(q,[0,d],[944,315] if not arriba else [315,944]);A(norm(sum(np.sin(TAU*np.cumsum(f*k)/SR+i)*h for i,(k,h) in enumerate(((1,1),(1.5,.5),(2,.3))))*env(d,[(0,0),(d*.25,1),(d,0)])),t,g,small=-5,name=nombre);aire(t,d,g+2,3800 if not arriba else 500,400 if not arriba else 4000,0,30,'',.5)
def ladra(t,g,s=0,nombre=''):
    q=tt(.16);f=np.interp(q,[0,.03,.16],[420,620,300])*(1+.05*s);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(f)/SR))*.5+np.sin(TAU*np.cumsum(f)/SR)+.4*filt(R(50+s).standard_normal(n_(.16)),500,3000),250,3600)*env(.16,[(0,0),(.012,1),(.07,.6),(.16,0)])),t,g,.4,small=-10,name=nombre)
def plato_s(t,g,nombre='',k=1.):A(modal(np.array([1480,2960,4200])*k,[.22,.14,.07],[1,.5,.3],.4,.3,1),t,g,.1,small=-10,name=nombre)
# 1 deja de verte
a,b=e_['deja'],e_['literal'];VV=S('verte','deja')-.25;amb('chirping_birds',a,VV+.5,-24,1200,8000,0,'el parque',.1,.7);desvanece(VV-.05,.9,-12,'se borra');amb('wind',VV,b,-25,150,2000,0,'',.5,.1);A(modal(np.array([472,353,944]),[.4,.35,.1],[1,.7,.2],.7,.2,3),VV-.45,-17,small=-8,name='el corazon se apaga')
# 2 perchero
a,b=e_['literal'],e_['desayuno'];pasos(tuple(np.arange(a+.05,b,.3)),-19,s=4);tela(a+.35,-14,5,'le cuelga el bolso',.3);A(modal(np.array([2400,3900]),[.12,.06],[1,.5],.2,.2,2),a+.5,-20,small=-10);pop(a+.62,-15,.8,'sombrero')
# 3 desayuno
a,b=e_['desayuno'],e_['taza'];amb('crackling_fire',a,b,-31,800,7000,0,'la cocina',.1,.1) if 'crackling_fire' in CC0 else None;amb('chirping_birds',a,b,-31,1200,8000,1,'',.1,.1);plato_s(a+.82,-13,'le sirve la taza');madera(a+.83,-20,.8,2)
# 4 quien la puso
a,b=e_['taza'],e_['gritaste'];Q=S('pregunto','taza')-.2;plato_s(a+.1,-19,'',1.1);pop(Q+.2,-13,1.,'¿y esto?')
# 5 le gritaste
a,b=e_['gritaste'],e_['cancion'];G1=S('gritaste','gritaste')-.12;NN=S('nada','gritaste')-.1;aire(G1-.15,.15,-20,500,2500,-.3,8,'',.9);n=n_(NN-G1);q=np.arange(n)/SR;cubre(G1,NN,[(G1,0),(G1+.05,1),(NN-.08,.9),(NN,0)],norm(filt(np.sin(TAU*210*q+2.5*np.sin(TAU*7*q))*np.sign(np.sin(TAU*105*q))+.5*R(9).standard_normal(n),420,2300)),-19,'megafono');fondo(NN,b,-31,60,240,[(NN,0),(NN+.1,1),(b-.05,1),(b,0)],9,'nada')
for i in range(3):tic(NN+.12*i+.05,-20,.6)
# 6 su cancion
a,b=e_['cancion'],e_['meses'];DD=S('dijo','cancion')-.25;cubre(a,b,[(a,0),(a+.1,1),(b-.1,1),(b,0)],norm(filt(R(12).standard_normal(n_(b-a))*(R(13).random(n_(b-a))>.9985),900,7000)),-29,'tocadiscos')
for i in range(int((b-a)/.34)):
    f=630*(1,1.26,1.5,1.26,1.68,1.5,1.335,1.122)[i%8];A(filt(modal([f,f*2,f*3],[.35,.18,.1],[1,.4,.2],.6,.05,i),300,3000),a+.1+.34*i,-21-5*(a+.1+.34*i>DD),-.2,small=-8,name='su cancion' if i==0 else '')
q=tt(.8);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(np.interp(q,[0,.4,.8],[150,240,170]))/SR))*(.5+.5*np.sin(TAU*13*q)),200,1800)*env(.8,[(0,0),(.1,.7),(.6,1),(.8,0)])),DD+.45,-27,.3,small=-7,name='ruidos raros')
# 7 tres meses
a,b=e_['meses'],e_['carga'];TA=S('tapandola','meses')-.25;amb('crickets',a,e_['pan'],-31,2200,7000,0,'noche',.1,.3)
for i in range(3):A(norm(filt(R(60+i).standard_normal(n_(.2)),900,7000)*env(.2,[(0,0),(.04,1),(.2,0)])),a+.02+i*max(.2,(TA-a)/3),-16,-.3,small=-13,name='los meses' if i==0 else '')
tela(TA+.1,-12,20,'la tapa',.9)
a,b=e_['carga'],e_['fantasma'];tic(a+.48,-10,.9);A(modal(np.array([944,1260]),[.18,.14],[1,.8],.4,0,4),a+.52,-15,small=-9,name='cargando')
# 8 fantasma
a,b=e_['fantasma'],e_['pan'];FF=S('fantasma','fantasma')-.25;tela(FF,-12,22,'la sabana',.5);q=tt(1.6);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,.6,1.6],[353,472,315])*(1+.012*np.sin(TAU*5*q)))/SR)*env(1.6,[(0,0),(.3,1),(1.1,.6),(1.6,0)])),FF+.25,-20,small=-3,name='uuu');pasos(tuple(np.arange(a+.2,min(a+1.4,b),.34)),-21,s=40)
# 9 la tienda
a,b=e_['pan'],e_['siempre'];A(modal(np.array([1888,2832,3776]),[.7,.5,.3],[1,.6,.3],1.1,0,5),a+.05,-15,.2,small=-7,name='campanita de la tienda');pasos(tuple(np.arange(a+.1,a+1.3,.33)),-18,s=50)
a,b=e_['siempre'],e_['parado'];desvanece(a+.1,.8,-20,'',1)
# 11 si te ven
a,b=e_['parado'],e_['mama'];AA=S('ella','parado')-.1;BB=S('perro','parado')-.15;desvanece(AA,.6,-15,'vuelve un poco',1);desvanece(BB,.6,-14,'vuelve mas',1);ladra(BB+.05,-12,0,'guau');ladra(BB+.30,-13,1);amb('chirping_birds',a,b,-28,1200,8000,0,'la calle',.2,.2)
# 12 tu mama
a,b=e_['mama'],e_['nunca'];k=0;t=a+.05
while t<b-.3:
    n=n_(.32);q=np.arange(n)/SR;cubre(t,t+.32,[(t,0),(t+.02,1),(t+.28,1),(t+.32,0)],norm(np.sin(TAU*155*q)*(1+.4*np.sign(np.sin(TAU*31*q)))),-19,'vibra' if k==0 else '');t+=.62;k+=1
for i in range(14):tic(a+.15+(b-a-.7)*i/14,-21,.5+.03*i)
# 13 nunca fuiste invisible
a,b=e_['nunca'],e_['solo'];II=S('invisible','nunca')-.3;desvanece(II-.45,.9,-11,'vuelves',1);brillo(II+.2,-12,944,7,'color');amb('laughing',a,b+.3,-29,300,4000,1,'gente',.2,.4)
# 14 la unica
a,b=e_['solo'],e_['final'];U=S('unica','solo')-.2;aire(a,1.6,-19,1800,220,0,40,'se aleja',.3);golpe(U,-13,-11,'la unica',60);fondo(U,b,-29,60,240,[(U,0),(U+.3,1),(b-.1,1),(b,0)],14,'')
# 15 yo si te veo
a=e_['final'];Y=S('veo','final')-.35;amb('wind',a,Y+.4,-26,150,2000,0,'',.2,.5);desvanece(Y,.9,-11,'aparece',1);brillo(Y+.35,-12,944,15,'yo si te veo');amb('chirping_birds',Y,FIN_,-24,1200,8000,0,'',.5,.6);ladra(Y+.8,-18,2)
cierra(None,gan=float(os.environ.get('GAN','1.25')))
