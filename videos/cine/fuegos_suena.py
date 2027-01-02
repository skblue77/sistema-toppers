"""python fuegos_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «primero lo ves y despues te llega el golpe». El primer fuego va MUDO a proposito: su golpe llega despues."""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E;S=lambda w,k=0:W_(w,k)
def chispas(a,b,g,s=0,nombre='',k=1.):   # la luz de bengala: chisporroteo fino
    n=n_(b-a);z=R(120+s).standard_normal(n)*(R(121+s).random(n)>.96);cubre(v(a),v(b),[(a,0),(a+.08,1),(b-.1,k),(b,0)],norm(filt(z,2600,9000)+.12*filt(R(122+s).standard_normal(n),3000,9000)),g,nombre)
def onda_s(t,g,nombre=''):   # el golpe que por fin llega
    golpe(t,g,g+2,nombre,44);A(norm(filt(R(51).standard_normal(n_(1.6)),40,420)*env(1.6,[(0,0),(.015,1),(.25,.5),(1.6,0)])),t,g-3,small=-8,big=-8)
# 1 mudo: solo la bengala y el viento
a,b=e_['primero'],e_['golpe1'];chispas(a,b,-17,0,'bengala');amb('crickets',a,e_['luz'],-34,2200,7000,0,fa=.1,fb=.2);aire(a+.0,1.1,-20,200,1500,.2,1,'el cielo se abre, mudo',.5)
# 2 tres segundos
a,b=e_['golpe1'],e_['luz'];H=next(t for t,w in J['pal'] if w=='golpe' and t>=a)-.04;chispas(a,b,-25,1)
for i in range(3):tic(a+(H-a)*(i+1)/3.2,-10,.55,);A(modal(np.array([520,1040]),[.10,.04],[1,.3],.4,.2,i),a+(H-a)*(i+1)/3.2,-17,small=-9,name='uno, dos, tres' if i==0 else '')
aire(H-.45,.45,-17,900,140,0,2,'viene',.9);onda_s(H,-6,'el golpe');copas(H+.05,-18,'')
# 3 carrera
a,b=e_['luz'],e_['ruego'];aire(a+.10,.42,-11,900,6000,.6,3,'la luz',.8);brillo(a+.50,-12,1260,4,'llega primero')
for i in range(9):
    t=a+.55+i*(b-a-.8)/9;A(sub(.16,150+14*(i%2),90,.02,.06,1.2,.2),t,-13,.1*i-.5,small=-12,name='el sonido, despacito' if i==0 else '')
# 4 la sala
a,b=e_['ruego'],e_['sefue'];fondo(a,b,-27,60,320,[(a,0),(a+.2,1),(b-.1,1),(b,0)],5,'la sala');amb('clock_tick',a,b,-27,500,7000,0,'reloj',.1,.1);R1=S('rogaste')-.2;tela(R1+.1,-16,6,'le agarra la mano',.34);tela(R1+.9,-22,7)
# 5 la puerta y la historia
a,b=e_['sefue'],e_['bien'];AA=S('alguien')-.42;pasos(tuple(np.arange(a+.05,AA+.05,.34)),-15,s=10,nombre='se va');amb('door',a+.02,min(a+1.2,b),-20,150,4000,0,'la puerta',.02,.3);aire(AA-.02,.36,-15,400,3600,0,8,'',.5);pop(AA+.10,-13,.8,'su historia');aviso(AA+.45,-15);amb('laughing',AA+.1,b,-27,300,3600,0,'se rien',.1,.15)
# 6 estoy bien
a,b=e_['bien'],e_['doce'];B=S('estoy')-.12;chispas(a,b,-20,3,'',.12);pop(B,-11,1.15,'estoy bien');tic(B-.10,-16,1.);A(norm(filt(R(33).standard_normal(n_(.7)),1800,7000)*env(.7,[(0,0),(.04,1),(.25,.4),(.7,0)])),b-.7,-24,small=-14,name='se apaga la bengala')
# 7 las doce
a,b=e_['doce'],e_['tambien'];DD=S('doce')-.06;V=S('voltearon')-.15;AB=S('abrazar')-.1;amb('fireworks',DD,e_['golpe2'],-21,120,6000,0,'las doce',.05,.5);A(norm(fade(esc(CC0['church_bells'][0],lo=150,hi=5000)[:n_(2.2)],.01,1.1)),DD,-15,0,small=-8);amb('clapping',DD,b+.6,-23,300,5000,0,'celebran',.1,.6);amb('laughing',AB,b+.4,-26,300,4000,1,fa=.1,fb=.5)
for i in range(3):cohete(DD+.02+.42*i,-13-i,i)
aire(V,.35,-17,300,2800,0,9,'se voltean',.5);tela(AB+.05,-16,11,'los abrazos');tela(AB+.28,-18,12)
# 8 y tu tambien
a,b=e_['tambien'],e_['golpe2'];V2=S('volteaste')-.1;aire(a+.02,.4,-17,300,2600,.5,13,'tu tambien',.5);brillo(a+.15,-20,944,15);aire(V2+.12,1.0,-17,3200,500,.5,14,'no hay nadie',.6)
# 9 el golpe
a,b=e_['golpe2'],e_['ojos'];H2=next(t for t,w in J['pal'] if w=='golpe' and t>=a)-.05;fondo(a,H2,-27,50,200,[(a,0),(a+.3,1),(H2,1)],16,'silencio');aire(H2-.5,.5,-16,1000,130,0,17,'viene',.9);onda_s(H2,-5,'ahora si, el golpe')
# 10 el rayo
a,r,f=e_['ojos'],e_['rayo'],e_['cielo'];fondo(a,r,-27,50,220,[(a,0),(a+.2,1),(r-.05,1),(r,0)],18,'');carga_s(a+.45,r,-19);rayo_s(r,f-.1,-12)
for i,z in enumerate((.25,.95,1.7)):cohete(e_['lejos']+z,-19-i,i+3,'fuegos lejos' if i==0 else '')
# 12 el cielo
a,b=e_['cielo'],e_['siempre'];HU=S('humo')-.25;amb('wind',a,b+.5,-22,150,2600,0,'el viento se lleva el humo',.3,.5);aire(HU,1.1,-17,300,3000,.4,19,'',.6)
for i in range(5):A(modal([1260*(1,1.122,1.335,1.5,2)[i],2520],[.4,.15],[1,.2],1.1,0,i),HU+.35+.13*i,-20,.3*np.sin(i*2),small=-7,name='estrellas' if i==0 else '')
aire(HU+.5,.6,-20,2500,7000,.3,20,'estrella fugaz',.4)
# 13 y final
a=e_['siempre'];amb('chirping_birds',a,FIN_,-27,1200,8000,0,'amanece',.5,.6);brillo(a+.25,-17,630,21)
a=e_['final'];chispas(a,FIN_,-17,5,'le pasas la luz');aire(a+.9,1.5,-19,300,2600,.5,22,'se va el humo',.6);brillo(a+1.9,-14,944,23,'ya se ve')
cierra(None,gan=float(os.environ.get('GAN','1.25')))
