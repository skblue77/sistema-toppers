"""Efectos y mezcla de EL BUMERAN (corto de 30 s).  python bumeran_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
A1,A2,A3,A4=PARTES(.2,.46,.64,.86)     # las mismas partes que motor/bumeran.js
def gira_b(t,d=.9,g=-15,p0=-.4,n='',hz0=13,hz1=8):   # zumbido del bumeran girando
    q=tt(d);v=.5+.5*np.sin(TAU*np.cumsum(np.linspace(hz0,hz1,len(q)))/SR);A(norm(filt(rng(int(t*29)).standard_normal(n_(d)),260,2600)*v**2)*env(d,[(0,0),(.06,1),(d*.6,.6),(d,0)]),t,g,p0,small=-13,name=n)
# 1 la mayoria de los bumeran no regresan
q=pal('los búmeran…');z=pal('no regresan?');golpe(0,-15,nombre='arranque');campo(0,cor('b'),-35,1);cuerda(.12,40,-15,0,1.6,'');cuerda(.7,47,-17,0,1.4);gira_b(q-.1,z-q+.2,-13,.1,'zumba y se va');mal(z+.15,-16,'no regresa');viento10(z,cor('b'),-29,2)
# 2 eran para cazar; los lanzaban y ya
l=pal('Los lanzaban…')-.1;y=pal('y ya.');corte(cor('b'),.2,8,-20);[madera(cor('b')+.2+.17*i,-15,.2*(-1)**i,1+.1*i,'' if i else 'de madera') for i in range(4)];corte(l,-.2,10,-20);A(barrido(.3,[(0,300),(.3,1800)],1.2,[(0,0),(.1,1),(.3,0)],12),l+.1,-14,0,small=-12,name='lo lanza');gira_b(l+.3,1.1,-15,.3);golpe(y+.1,-14,nombre='y ya')
# 3 en negro
arranque_negro()
# 4 sin voz: lanza su te extraño, espera en las cuatro estaciones, llegan amigos, y ya que se fue... vuelve
corte(S4,.2,20,-20);w=A1-S4;pop(S4+.1,-15,1.1,'te extraño');A(barrido(.3,[(0,300),(.3,1700)],1.2,[(0,0),(.1,1),(.3,0)],22),S4+w*.42,-14,0,small=-12,name='lo lanza');gira_b(S4+w*.45,w*.55,-15,.3)
w=(A2-A1)/4;corte(A1,-.2,22,-21);campo(A1,A1+w,-32,3);corte(A1+w,.2,23,-23);lluvia11(A1+w,A1+2*w,-24,2);corte(A1+2*w,-.2,24,-23);nieve12(A1+2*w,A1+3*w,-23,4,'nieve');corte(A1+3*w,.2,25,-23);noche(A1+3*w,A2,-29,5);triste(A1+3*w+.05,w-.1,-20,'no vuelve');[tic(A1+.25*i,-20,.9,.2*(-1)**i) for i in range(int(4*w/.25))]
corte(A2,-.2,26,-20);w=A3-A2;pasos(A2+.05,A2+w*.45,.16,-16,.6,.1,'llegan por él');A(tomar('q_risa',0,1.,1.05,150,7000,.02,.3),A2+w*.45,-18,.2,small=-12,name='risas');alegre(A2+w*.5,-19)
corte(A3,.2,28,-20);w=A4-A3;pasos(A3+.05,A3+w*.6,.17,-17,-.1,.6);gira_b(A3+w*.3,w*.62,-13,.2,'vuelve',8,14);golpe(A3+w*.95,-14,nombre='cae');
corte(A4,.2,34,-19);cuerda(A4+.05,40,-14,0,1.4);cuerda(A4+.3,43,-16,0,1.2);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
