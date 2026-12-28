"""Efectos y mezcla de EL PUEBLO DE UNA SOLA PERSONA (Monowi).  python faroles_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
def bien(t,g=-14):camp(t,79,g,.1,.35,"¡bien!");camp(t+.11,84,g,.1,.7)
def cui(t,g=-15,p=0,k=1.,n="",s=0):
    """conejillo de Indias: silbidito que sube (cui cui)"""
    for i in range(3):
        d=.16;N=n_(d);x=np.arange(N)/SR;f=(620+900*(x/d)**1.6)*k*(1+.04*i);y=np.sin(2*np.pi*np.cumsum(f)/SR)+.35*np.sin(4*np.pi*np.cumsum(f)/SR);A(norm(y)*env(d,[(0,0),(.03,.8),(d*.75,1),(d,0)]),t+i*.2,g,p,small=-10,big=-20,name=n if i==0 else "")
S1b=pal('Es una señora')-.14;S1c=pal('Cobra')-.14;S2b=pal('Se fueron')-.14;S3b=pal('para que no')-.14;S4b=pal('Tú escribes')-.14;S4c=pal('y nadie más')-.14;S5b=pal('donde esa')-.14;S6b=pal('que vive sola')-.12
w=pal('un solo')-.12;golpe(0,-15,nombre='arranque');viento10(0,S1b,-19,2,'viento del pueblo');sube_num(.1,w,10,-18,'baja el número');golpe(w,-10,nombre='UN SOLO HABITANTE');madera(w+.02,-14,0,.8,'',2)
w=pal('la alcaldesa')-.1;corte(S1b,.2,3,-21);viento10(S1b,C('b'),-26,3);pasos(S1b+.05,w-.2,.32,-18,-.2,.1,'la señora',2);tronpa(w,.7,-14,0,'LA ALCALDESA');brilla(w+.1,-16,.2,'')
w=pal('y ella se')-.1;corte(C('b'),-.2,8,-21);hoja(C('b')+.2,-14,0,'el permiso');lapiz(w+.15,min(w+.9,S1c-.3),-15,'lo firma',3);golpe(w+.35,-12,nombre='SÍ')
w=pal('los paga')-.12;corte(S1c,.2,10,-21);[monedita(S1c+.15+.3*i,-15,.4*(-1)**i,88+3*(i%3),'cobra y paga' if i==0 else '') for i in range(max(3,int((C('c')-S1c-.3)/.3)))];pop(w,-13,.9,'ELLA MISMA')
w=pal('más de cien')-.1;corte(C('c'),.2,14,-21);gente22(C('c'),S2b,-17,'el pueblo lleno',4);golpe(w,-12,nombre='123');jiji(C('c')+.5,-19,-.3,'')
w=pal('solo quedó')-.12;corte(S2b,-.2,18,-22);corredores(S2b+.1,w,-17,'se van yendo',-.4,.5,.2);sube_num(S2b+.1,w,12,-20,'');viento10(S2b+.5,C('d'),-19,6,'queda el viento');golpe(w,-12,nombre='1');triste(w+.2,1.,-17)
corte(C('d'),.2,22,-21);[(hoja(C('d')+.2+.17*i,-15,.2,'los papeles' if i==0 else ''),toque(C('d')+.4+.17*i,-17,.2,1.,'',i)) for i in range(5)];lapiz(C('d')+.3,S3b-.2,-19,'llena los papeles',5);pop(C('d')+.12,-14,.9,'CADA AÑO')
w=pal('los faroles')-.12;corte(S3b,-.2,24,-22);grillos(S3b,C('e'),[(S3b,0),(S3b+.3,1),(C('e'),0)],-24,3,'la noche');[(toque(S3b+.2+.28*i,-13,-.4+.4*i,1.5,'se prenden' if i==0 else '',i),camp(S3b+.22+.28*i,(72,76,79)[i],-15,-.4+.4*i,.9)) for i in range(3)];acorde(w,max(.5,C('e')-w-.1),-15,(60,64,67,72,76),42,2400)
corte(C('e'),.2,30,-21);viento10(C('e'),S4b,-23,8);lat(C('e')+.1,-10,'tu corazón');lat(C('e')+.75,-12);pop(C('e')+.05,-13,.8,'TÚ')
b=pal('tú perdonas')-.08;d=pal('tú arreglas')-.08;corte(S4b,-.2,32,-22);teclas(S4b+.1,6,-15,.09,'escribes');lat(b,-11,'perdonas');brilla(b+.05,-18,0,'');metal19(d+.05,-13,.3,'arreglas');metal19(d+.3,-15,.3,'')
w=pal('nadie más')-.08;corte(S4c,.2,34,-22);viento10(S4c,C('f'),-20,9,'el otro lado vacío');triste(w,1.,-16)
w=pal('encendida')-.12;corte(C('f'),.2,40,-21);grillos(C('f'),C('g'),[(C('f'),0),(C('f')+.3,1),(C('g'),0)],-25,5,'');toque(C('f')+.2,-13,.2,1.5,'',3);camp(C('f')+.22,76,-14,.2,1.2,'la luz');acorde(C('f')+.3,S5b-C('f')-.3,-16,(57,60,64,69),42,2100);pop(w,-14,.8,'')
w=pal('ya no vive')-.12;corte(S5b,-.2,42,-22);viento10(S5b,C('g'),-26,10,'la casa vacía');madera(w,-16,0,.9,'VACÍA',4);triste(w+.5,.7,-21)
corte(C('g'),0,56,-22);envia(C('g')+.3,pal('a esa amiga…')+.5);notif(S6b+.1,-14);pop(pal('de dos')-.2,-14,.8,'POBLACIÓN: 1')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2,respiro=[(S3b,C('e')-.2,2),(C('f'),C('g')-.2,3.5)])
