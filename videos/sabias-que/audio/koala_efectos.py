"""Efectos y mezcla de EL KOALA.  python koala_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
# 1 no es flojo
q=pal('no es flojo?');golpe(0,-15,nombre='arranque');campo(0,cor('b'),-33,1);ronca(.15,-16,0,'ronca');ronca(1.25,-17,.1,'',1.1);pop(q-.1,-14,1.1,'abre los ojos');mal(q+.3,-17,'no es flojo')
# 2 come puro eucalipto, que para los demas es veneno
c_=pal('Para casi todos')-.12;z=pal('es veneno.');corte(cor('b'),.2,8,-20);[mord(cor('b')+.15+.33*i,-15,.1*(-1)**i,1.1,'come hojas' if i==0 else '') for i in range(int((c_-cor('b')-.2)/.33))];corte(c_,-.2,10,-21);[bur(c_+.3+.45*i,-19,.2*(-1)**i) for i in range(3)];golpe(z-.05,-12,nombre='veneno');A(barrido(.9,[(0,520),(.9,140)],1.2,[(0,0),(.05,1),(.9,0)],9),z,-18,name='da miedo')
# 3 gasta muchisima energia
e=pal('muchísima energía…');d=pal('digerir eso.');corte(cor('c'),.2,14,-20);[tic(cor('c')+.15+.11*i,-19,.9,.12*(-1)**i) for i in range(int((cor('d')-cor('c')-.3)/.11))];tono(e-.2,d-e+.8,620,140,-20,.3,'se acaba la energía');bur(cor('c')+.4,-19,-.2);pop(d+.6,-15,.7,'batería baja')
# 4 duerme hasta veinte horas
h=pal('hasta')-.12;v=pal('veinte horas');corte(cor('d'),.2,18,-20);noche(cor('d'),cor('e'),-33,3);ronca(cor('d')+.5,-16,0,'ronca',1.1);corte(h,-.2,20,-21);sube_num(v-.3,v+.9,12,-19,'20 horas');[tic(v-.3+.06*i,-20,1.2,.1*(-1)**i) for i in range(20)]
# 5 tu tambien andas cansado
a=pal('Duermes,')-.12;s=pal('sigues cansado.');f=pal('No es flojera.');t_=pal('Es que todos')-.12;g_=pal('te tragas algo');n=pal('te hace daño.')
corte(cor('e'),.2,26,-21);pasos(cor('e')+.1,a-.1,.5,-18,-.2,.1,'camina cansado');corte(a,-.2,28,-21);ronca(a+.1,-19,-.2,'',1.2);[notif(s-.15+.26*i,-14) for i in range(2)];corte(f-.12,.2,30,-20);mal(f+.35,-16,'no es flojera');corte(t_,-.2,32,-21);[pop(t_+.12+(g_-t_-.3)/5*i,-17,.9+.06*i,'lunes a viernes' if i==0 else '') for i in range(5)];corte(g_-.12,.2,34,-21);A(sub(.35,210,70,.03,.1,1.6,.5),g_+.55,-12,0,small=-9,name='te lo tragas');golpe(n,-13);bur(n+.2,-18)
# 6 un trabajo, una relacion, o algo que no has contado
u=pal('Una relación.')-.12;w=pal('O algo que')-.12;m=pal('a nadie.');corte(cor('f'),.2,40,-20);clon(cor('f')+.15,-14,1.,-.2,'pila de papeles');corte(u,-.2,42,-20);tono(u+.2,.6,392,180,-19,.3,'se quiebra');corte(w,.2,44,-21);vacio(w,cor('g')-.05,-31);lat(m-.1,-11);lat(m+.7,-13);gotas(m,2,-19,.1)
# 7 a tu amigo
y=pal('tu amigo…');k=pal('anda cansado.');corte(cor('g'),0,50,-22);envia(cor('g')+.35,y+.4);notif(pal('el que siempre')+.1,-15);respi(k+.1,-17,0,1.);lat(k+.6,-13)
redoble()
if __name__=='__main__':mezclar()
