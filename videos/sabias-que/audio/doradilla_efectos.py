"""Efectos y mezcla de LA DORADILLA.  python doradilla_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
def gotea(a,b,g=-27,s=0,n=''):   # lluvia corta
    d=b-a;r=filt(rng(720+s).standard_normal(n_(d)),900,8000);A(norm(r)*env(d,[(0,0),(.15,1),(d*.8,.9),(d,0)]),a,g,0,small=-15,name=n)
    for i in range(int(d/.11)):bolita(a+.05+.11*i,-24,.7+.5*rng(s+i).random(),rng(s+i+50).uniform(-.4,.4))
def brota(t,g=-17,n=''):   # se abre: hojas que crujen y campanitas
    for i in range(7):roce(t+.07*i,.12,g-1,700,4200,-.4+.13*i,60+i,n if i==0 else '')
    fila([t+.1+.09*i for i in range(5)],(60,64,67,72,76),g-1)
# 1 parece muerta y revive
q=pal('parece muerta');z=pal('y revive');golpe(0,-15,nombre='arranque');viento10(0,z,-32,1,'el desierto');triste(q,.9,-20,'parece muerta');A(B('q_moscas'),q+.05,-27,.3,small=-15);gotea(z-.05,z+.7,-24,2,'agua');brota(z+.2,-16,'revive')
# 2 se llama doradilla; se seca y aguanta anos
d=pal('doradilla');v=pal('Vive en')-.12;s_=pal('Se seca')-.12;y=pal('y aguanta')-.12;corte(cor('b'),.2,5);pop(d-.05,-15,1.1,'letrero');alegre(d+.1,-18);corte(v,-.2,7,-21);viento10(v,s_,-28,8,'viento');corte(s_,.2,9,-21)
for i in range(8):roce(s_+.15+.1*i,.09,-17,900,5200,.3-.08*i,70+i,'se hace bolita' if i==0 else '')
golpe(pal('se hace bolita')+.35,-16);corte(y,-.2,11,-21)
for i in range(5):hoja(y+.15+.3*i,-17,.1*i,'pasan los años' if i==0 else '')
# 3 cafe, tiesa, cualquiera la tira
t_=pal('Tiesa');b=pal('Cualquiera')-.12;l=pal('la tira');corte(cor('c'),.2,14,-20)
for i in range(3):madera(t_+.02+.2*i,-12,.1,1.2,'toc toc' if i==0 else '',i)
corte(b,-.2,16,-21);aire(l+.3,.5,-15,500,2200,.3,17,'la tira');clon(l+.45,-13,.8,.4,'al bote')
# 4 le cae agua y se abre
a=pal('le cae agua');h=pal('unas horas');o=pal('se abre');g_=pal('se pone verde');corte(cor('d'),.2,20,-20);gotea(a,o-.1,-23,3,'le cae agua')
for i in range(6):tic(h-.05+.13*i,-17,1+.1*(i%2),.3)
corte(o-.12,.2,22,-21);brota(o,-14,'se abre');golpe(o+.2,-15);corte(pal('Poco a poco')-.12,-.2,24,-23);acorde(g_-.3,cor('e')-g_+.3,-18,(60,64,67,72,76),25,3300,'se pone verde');brilla(g_+.2,-20,.2)
# 5 a ti tambien te vieron asi
e1=pal('no salías')-.3;e2=pal('no te reías')-.3;e3=pal('no querías')-.3;corte(cor('e'),.2,30,-21);triste(cor('e')+.8,1.,-20,'te vieron así');corte(e1,-.2,32,-22);A(tomar('q_risa',0,1.,1.,200,1800,.05,.3),e1+.1,-25,.4,small=-13,name='los demás afuera');corte(e2,.2,34,-22);A(tomar('q_risa',.1,1.0,1.,150,7000,.02,.2),e2+.1,-19,-.2,small=-12,name='se ríen todos');corte(e3,-.2,36,-22);clon(e3+.45,-15,1.6,0,'candado');mal(e3+.6,-20)
# 6 no era el final: era falta de agua
f=pal('el final');x=pal('Era…');corte(cor('f'),.2,40,-20);golpe(f-.1,-12,nombre='fin');A(tomar('q_lapiz',0,.35,1.),f+.2,-16,.1,small=-11,name='tacha');corte(x-.12,-.2,42,-20);A(B('q_agua'),x+.35,-18,.1,small=-12,name='toma agua');brota(x+.6,-15);acorde(x+.5,cor('g')-x-.5,-19,(60,64,67,72,76),44,3400)
# 7 a tu amigo que ya no siente nada
u=pal('a tu amigo');k=pal('el que')-.12;j=pal('ya no siente');corte(cor('g'),0,50,-22);envia(cor('g')+.35,u+.4);corte(k,.2,52,-22);notif(k+.15,-15);lat(j+.55,-12,'sí siente');lat(j+1.0,-14)
redoble()
if __name__=='__main__':mezclar()
