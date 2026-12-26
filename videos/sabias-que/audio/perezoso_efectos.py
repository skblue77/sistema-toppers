"""Efectos y mezcla de EL PEREZOSO.  python perezoso_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
def tirita(a,b,g=-18,p=0,n=''):[tic(a+.055*i,g-.8*(i%2),1.5+.1*(i%3),p) for i in range(int((b-a)/.055))]
# 1 puede morirse de hambre con la panza llena
q=pal('puede morirse')-.12;z=pal('la panza llena?');golpe(0,-15,nombre='arranque');campo(0,cor('b'),-31,1);pop(.6,-17,.8,'saluda');corte(q,.2,3,-20);triste(q+.3,1.,-20);A(B('q_burbujas',a=.1,b=1.),z,-15,0,small=-9,name='le suena la panza')
# 2 con mucho frio se le mueren los bichitos
f=pal('mucho frío');m=pal('se le mueren');corte(cor('b'),.2,8,-20);nieve12(cor('b'),m-.1,-22,2,'viento helado');tirita(f+.1,m-.2);tono(f-.2,.8,880,300,-22,.3,'baja la temperatura');corte(m-.12,-.2,10,-21);vacio(m,cor('c'),-31);[(pop(m+.4+.3*i,-15,1.3-.12*i,'se apagan' if i==0 else '')) for i in range(6)];triste(m+2.,.9,-21)
# 3 tiene hojas de sobra, pero nada lo alimenta
p_=pal('Pero')-.12;n=pal('lo alimenta.');corte(cor('c'),.2,14,-20);[mord(cor('c')+.15+.33*i,-15,.1*(-1)**i,1.,'come y come' if i==0 else '') for i in range(int((p_-cor('c')-.2)/.33))];corte(p_,-.2,16,-21);nieve12(p_,cor('d'),-25,3,'');tono(n-.2,.8,420,130,-19,.3,'nada lo alimenta')
# 4 no le falta comida, le falta calor
x=pal('No le falta');k=pal('calor.');corte(cor('d'),.2,20,-20);mal(x+.5,-15,'no es comida');corte(pal('Le falta')-.12,-.2,22,-20);acorde(k-.25,cor('e')-k+.15,-16,(60,64,67,72,76),21,3000,'sale el sol');brilla(k+.2,-19,.2);A(tomar('q_pajaros',0,1.2,1.,500,8000,.1,.4),k+.3,-23,.3,small=-14)
# 5 tu tambien tienes de todo
t_=pal('Trabajo.')-.12;g_=pal('Gente')-.12;s=pal('Y te sientes')-.12;v=pal('vacío.');corte(cor('e'),.2,28,-21);pasos(cor('e')+.1,t_-.1,.45,-19);corte(t_,-.2,30,-21);clon(t_+.12,-15,1.,-.3,'trabajo');pop(t_+(g_-t_)*.45,-15,1.1,'cosas');pop(t_+(g_-t_)*.65,-16,1.3);corte(g_,.2,32,-20);A(tomar('q_risa',0,1.,1.,150,7000,.02,.3),g_+.1,-18,.2,small=-12,name='gente');corte(s,-.2,34,-22);vacio(s,cor('f')-.05,-28,(38,45,50),'vacío');golpe(v,-14);nieve12(v,cor('f'),-28,5,'')
# 6 te falta un abrazo
o=pal('te falta un')-.12;b=pal('un abrazo.');corte(cor('f'),.2,40,-20);[pop(cor('f')+.1+.2*i,-16,1.+.1*i,'todo palomita' if i==0 else '') for i in range(3)];corte(o,-.2,42,-21);pasos(b-.45,b+.05,.15,-16,.5,.1,'llega');roce(b,.4,-16,300,2200,0,43,'abrazo');acorde(b+.05,cor('g')-b-.1,-16,(60,64,67,72),44,2900);lat(b+.5,-12);lat(b+1.2,-14)
# 7 a esa persona
u=pal('esa persona…');j=pal('un abrazo.',1);corte(cor('g'),0,50,-22);envia(cor('g')+.35,u+.4);notif(pal('a la que')+.1,-15);amores(j,3,-21,76,'');lat(j+.5,-13)
redoble()
if __name__=='__main__':mezclar()
