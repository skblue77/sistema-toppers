"""Efectos y mezcla de EL TILCAYO.  python tilca_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
def cloc(t,g=-14,p=0,k=1.,n='gallina',s=0):
    """clo clo clo de gallina, hecho con codigo; el ultimo es mas largo"""
    for i,d in enumerate((.07,.07,.08,.24)):q=tt(d)/d;voz14((430+(170 if i<3 else 330)*np.sin(np.pi*q)+40*i)*k,np.minimum(1,q*14)*(1-q)**(.9 if i<3 else .5),g-(2 if i<3 else 0),t+(0,.13,.26,.40)[i],p,n if i==0 else '',ruido=.12,lo=350,hi=5200,s=1500+s*9+i)
def ronron(a,b,g=-22,n='ronronea'):
    d=b-a;w=tt(d);x=filt(rng(1590).standard_normal(len(w)),60,420)*(.5+.5*np.sin(TAU*24*w))**2;A(norm(x)*env(d,[(0,0),(.2,1),(d-.2,1),(d,0)]),a,g,0,small=-15,name=n)
# 1 un gatito en la carretera; la ciencia no lo conocia
a=pal('Y resultó')-.14;r=pal('recogió')-.12;w=pal('que la ciencia')-.05;golpe(0,-15,nombre='arranque');viento10(0,a,-22,1,'niebla en la carretera');frena(.02,.38,-20,.3,'la camioneta para');maulla(.12,-11,0,1.45,'miau chiquito',.42,1);pasos(.05,r,.2,-19,-.4,0,'se acerca la familia',1);aire(r+.2,.4,-16,500,2200,0,2,'lo levanta');alegre(r+.5,-19);maulla(r+.95,-15,.1,1.5,'',.35)
corte(a,.2,3,-21);[mal(a+.12+.12*i,-20,'no es este' if i==0 else '') for i in range(3)];roce(a+.2,.5,-19,900,4200,.3,2,'la lupa');golpe(w+.3,-10,nombre='no está en la lista');pop(w+.35,-14,.8)
# 2 los Yungas; un gato mas; las gallinas
b=pal('como un gato')-.14;d=pal('pero él')-.14;e=pal('a las gallinas')-.1;corte(C('b'),-.2,8,-20);amb('q_selva',C('b'),b,-22,300,8000,0.,'los Yungas');auto20(C('b')+.05,max(.8,b-C('b')-.05),-16,-.2,'la camioneta',58);corte(b,.2,10,-22);ronron(b,d,-20,'gatos que ronronean');maulla(b+.2,-17,-.5,.9,'gato de casa',.4);maulla(b+.55,-14,.2,1.4,'el tilcayo')
corte(d,.2,12,-19);galope(d,C('c')-.1,-15,-.4,.3,'corre detrás',2);cloc(d+.1,-13,.4,1.,'¡clo clo!',1);cloc(e+.05,-12,.2,1.15,'',2);cloc(e+.75,-15,-.4,.9,'',3);[aletazo(d+.2+.3*i,-16,.5*(-1)**i,'aletea' if i==0 else '',i) for i in range(int((C('c')-d-.4)/.3))]
# 3 no se portaba como los demas; el refugio
f=pal('Y terminó')-.14;g=pal('como los demás')-.1;h=pal('en un refugio')-.1;corte(C('c'),-.2,20,-22);noche(C('c'),f,-24,2,'de noche');arruga(C('c')+.15,-16,.3,'rasga la cortina',2);golpe(g,-12,nombre='no era como ellos');maulla(g+.25,-14,.3,1.3,'desde arriba',.4);corte(f,.2,22,-22);auto20(f,C('d')-f-.05,-17,0,'se lo llevan',46);clon(f+.08,-15,1.,0,'la reja');triste(f+.3,.9,-18);golpe(h+.05,-12,nombre='REFUGIO')
# 4 casi diez anos; el nombre equivocado
i_=pal('con el nombre')-.14;x=pal('el nombre equivocado')+.25;z=max(pal('casi diez')-.05+1.1,i_-.3);corte(C('d'),.2,30,-22);amb('q_pajaros',C('d'),C('e'),-26,500,8000,0.,'el refugio');[pico_(C('d')+.1+(j+.6)/9*(z-C('d')-.1),-13,.7,-.4+.1*j,'un año más' if j==0 else '') for j in range(9)];tictac(C('d')+.1,i_,.25,-20,.3,'pasa el tiempo');corte(i_,-.2,32,-22);madera(i_+.5,-13,-.2,.8,'patas en el letrero',2);mal(x,-13,'nombre equivocado');golpe(x,-12);maulla(x+.35,-15,.1,1.2,'¡ese no soy yo!',.45,1)
# 5 ADN; especie nueva; un siglo
j_=pal('una especie nueva')-.14;k=pal('la primera de')-.14;l=pal('más de un siglo')-.05;corte(C('e'),.2,40,-21);zumbe(C('e'),j_,-24,140,'laboratorio');[bip(C('e')+.25+.3*q,-20,.4*(-1)**q,'máquina' if q==0 else '') for q in range(int((j_-C('e')-.3)/.3))];cristal13(pal('su ADN')-.1,6,-17,80,'la hélice');corte(j_,-.2,42,-20);[aire(j_+.2+.18*q,.16,-17,600,2600,.3*(-1)**q,q,'gira el letrero' if q==0 else '') for q in range(3)];golpe(j_+.7,-8,nombre='TILCAYO');acorde(j_+.7,max(.6,k-j_-.8),-13,(60,64,67,72,76),42,3000);aplausos(j_+.75,k+.2,-19,'celebran')
corte(k,.2,44,-22);viaja14(k,max(.5,l+.6-k),-18,-.5,.5,3,'el pasillo del museo');[toque(k+.15+.22*q,-19,.4*(-1)**q,.8,'cuadros viejos' if q==0 else '',q) for q in range(4)];m=min(l+.45,C('f')-.75);golpe(m,-10,nombre='+100 años');brilla(m+.1,-14,.2,'marco dorado');maulla(m+.25,-14,.1,1.3,'',.4)
# 6 no eres raro; donde nadie sabe; su lugar
n=pal('no eres raro')+.12;o=pal('Solo estás')-.14;q_=FR['f'][1]-.5;corte(C('f'),.2,50,-22);pasos(C('f'),o,.3,-20,-.4,.4,'gente gris',5);aire(n-.05,.25,-13,700,3200,.3,4,'zarpazo');madera(n+.03,-9,.2,.7,'tumba el RARO',4);madera(n+.7,-13,.6,.6,'',6);brilla(n+.3,-16,.2);corte(o,-.2,52,-22);publico(o,q_,-25,3,'murmullos');pop(pal('donde nadie')-.05,-14,.8,'¿qué es?');pop(pal('donde nadie')+.4,-14,.7,'ni idea');vacio(o,q_,-26)
corte(q_,.2,54,-20);amb('q_selva',q_,C('g')+.1,-20,300,8000,1.,'su bosque');acorde(q_+.05,C('g')-q_,-12,(57,60,64,69,72,76),44,3000);maulla(q_+.35,-15,.3,1.35,'los suyos',.4);maulla(q_+.65,-17,-.4,1.6,'',.35)
# 7 a tu amigo
u=pal('a tu amigo…');y=pal('en ningún lado.');corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(pal('nunca encajó')+.05,-15);lat(y-.1,-12);maulla(y+.25,-15,.2,1.4,'llega el tilcayo',.35);lat(y+.65,-13)
redoble()
if __name__=='__main__':mezclar(sube=C('f')-.2)
