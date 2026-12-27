"""Efectos y mezcla de YAMAL (el bebe que Messi baño en 2007).  python yamal_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
def chorro(a,b,g=-18,p=.2,n='agua',s=0):
    """agua que cae en la tina: ruido suave con gotitas"""
    r=rng(2400+s);d=b-a;A(norm(filt(r.standard_normal(n_(d)),700,5200))*env(d,[(0,0),(.08,1),(d-.12,.9),(d,0)]),a,g-3,p,small=-13,name=n)
    for i in range(int(d*9)):glup(a+(d-.2)*r.random(),g-3*r.random(),p+.5*(r.random()-.5),1.2+.8*r.random())
# 1 la tina; la foto
a=pal('19 años')-.14;b=pal('ese bebé')-.14;w=pal('le ganó')-.08
chorro(0.,a-.25,-16,.2,'Messi lo baña');bebe21(.45,-14,.3,1.05,'risa del bebé');burbuja21(.1,a,-21,6,'pompas',1);bebe21(1.35,-17,.3,1.15,'');cuac(.95,-18,.5,1.3,'patito');pop(pal('en 2007')-.08,-15,.9,'2007');foto(a-.18,-10,0,'la foto')
# 2 los años; la final
corte(a,0,3,-19);sube_num(a+.05,b-.1,14,-17,'pasan los años');sube(a+.05,b-a,-18,300,2600,5,0,'viaje en el tiempo');golpe(b,-11,nombre='la final');publico(b,C('b'),-19,2,'el estadio');silbato(w-.35,.4,-19,.3,'final del partido');gente22(w,C('b')-.1,-18,'¡campeón!',3);acorde(w,C('b')-w-.1,-13,(60,64,67,72,76),40,3000);brilla(w+.2,-14,-.2,'el trofeo');pop(w+.38,-15,.8,'1 a 0')
# 3 el estudio; el sorteo
d=pal('Y a la familia')-.14;x=pal('le tocó')-.12;corte(C('b'),-.2,8,-21);foto(C('b')+.72,-11,-.2,'cámara');chorro(C('b')+1.0,d-.1,-24,.2,'agua al fondo',2);hoja(pal('para un calendario')-.1,-13,.3,'calendario');camp(pal('para un calendario')+.75,79,-18,.2,.9,'de caridad');corte(d,.2,10,-22);[bolita(d+.08+.085*i,-17,.8+.05*(i%5),.4*(-1)**i) for i in range(int((x-d)/.085))];madera(d+.1,-16,.3,.8,'gira la tómbola');roce(x-.2,.3,-15,900,5000,0,4,'sale el papel');alegre(x+.1,-14,'¡les tocó!');gente22(x+.1,C('c')-.15,-20,'la familia',5)
# 4 veinte años / cinco meses
e=pal('Y el bebé')-.12;corte(C('c'),.2,14,-21);acorde(C('c')+.05,e-C('c'),-23,(57,60,64),42,1800);pop(pal('20 años')-.05,-14,.8,'20 años');corte(e+.05,.3,16,-16,'entra el bebé');bebe21(e+.35,-15,.4,1.05);chorro(e+.2,C('d')-.15,-24,.4,'',4);pop(pal('apenas cinco')-.05,-14,1.2,'5 meses')
# 5 crecio; el mismo equipo
f=pal('En el mismo')-.14;p=pal('futbolista')+.32;z=pal('de esa foto')-.1;corte(C('d'),-.2,20,-21);[toque(C('d')+.1+q*(pal('y se hizo')+.2-C('d')),-12,-.5+.3*i,.8+.12*i,'crece' if i==0 else '',i) for i,q in enumerate((0,.22,.48,.8))];[pelota(pal('y se hizo')+.1+.34*i,-12,.2,'bota el balón' if i==0 else '') for i in range(int((p-pal('y se hizo')-.1)/.34)+1)];pelota(p,-8,0,'¡patea!');sube(p,max(.2,f-p),-15,300,1800,7,0,'viene a la cámara');corte(f,.2,24,-20);hoja(f+.3,-15,-.3,'la foto');acorde(z,C('e')-z-.1,-14,(60,64,67,72),44,2600);brilla(z+.1,-16,-.2,'la misma camiseta')
# 6 nadie en el cuarto; la sombra
g=pal('se imaginó')-.14;h=pal('a quién')-.1;corte(C('e'),.2,30,-22);chorro(C('e')+.1,g-.1,-22,0,'el baño, desde arriba',6);cuac(C('e')+.55,-18,.4,1.3,'patito');foto(C('e')+.95,-15,0);corte(g,-.2,32,-23);bebe21(g+.25,-17,0,1.05);tono(g+.1,h-g+.3,110,165,-22,.4,'crece la sombra');golpe(h+.05,-10,nombre='la sombra');acorde(h+.1,C('f')-h-.2,-14,(48,55,60,64,67),46,2400);publico(h+.1,C('f'),-29,7,'estadio que aún no existe')
# 7 tu tampoco sabes
k=pal('en quién')-.1;o=pal('la persona')-.14;m=pal('que hoy')-.1;corte(C('f'),.2,40,-22);toque(C('f')+.35,-15,.2,1.1,'la cuchara');toque(C('f')+.75,-17,.2,1.2);D=(o-k)/3;[(pop(k+D*i,-14,.9+.12*i,'¿astronauta, doctora, cantante?' if i==0 else ''),camp(k+D*i+.05,[72,76,79][i],-17,.2,.9)) for i in range(3)];corte(o,-.2,42,-22);pasos(o+.1,C('g')-.15,.29,-16,-.2,.2,'a cuestas',9);risas(o+.3,-19,'se ríe',.1);acorde(o+.1,C('g')-o-.1,-15,(57,60,64,69,72,76),48,2800);brilla(m+.2,-14,.3,'la estrella')
# 8 enviaselo
u=pal('a esa persona…');q=pal('cuando todavía');corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(pal('que te cuidó')+.05,-15);tecla_p(q-.1,72,-17,-.2,1.6,'la foto en la pared');tecla_p(q+.35,76,-18,.1,1.6);lat(q+.2,-12);gotas(q+.75,2,-21,.1)
redoble()
if __name__=='__main__':mezclar(sube=C('f')-.2)
