"""Efectos y mezcla de PROHIBIDO ESTAR SOLO (el conejillo de Indias en Suiza).  python cuyito_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
def bien(t,g=-14):camp(t,79,g,.1,.35,"¡bien!");camp(t+.11,84,g,.1,.7)
def cui(t,g=-15,p=0,k=1.,n="",s=0):
    """conejillo de Indias: silbidito que sube (cui cui)"""
    for i in range(3):
        d=.16;N=n_(d);x=np.arange(N)/SR;f=(620+900*(x/d)**1.6)*k*(1+.04*i);y=np.sin(2*np.pi*np.cumsum(f)/SR)+.35*np.sin(4*np.pi*np.cumsum(f)/SR);A(norm(y)*env(d,[(0,0),(.03,.8),(d*.75,1),(d,0)]),t+i*.2,g,p,small=-10,big=-20,name=n if i==0 else "")
cui=poco(cui,2)
S1b=pal('Tienen que')-.14;S1c=pal('Y si vive')-.14;S2b=pal('Una señora')-.14;S2c=pal('para que el que')-.14;S3b=pal('para cuidar')-.14;S4b=pal('Que no te')-.14;S4c=pal('y cenas')-.14;S5b=pal('Hasta un')-.14;S6b=pal('que siempre')-.12
w=pal('es ilegal')-.1;golpe(0,-15,nombre='arranque');campo(0,S1b,-30,2);golpe(w,-9,nombre='¡ES ILEGAL!');[tono(w+.1+.3*i,.28,(760,560)[i%2],(760,560)[i%2],-20,.3,'sirena' if i==0 else '',.3*(-1)**i) for i in range(4)];cui(w+1.35,-14,0,1.,'cui cui')
w=pal('ser dos')-.1;corte(S1b,.2,3,-21);pasos(S1b+.1,w,.13,-18,.5,.2,'corre el otro',3);golpe(w,-11,nombre='2');cui(w+.2,-15,.3,1.25,'');brilla(w+.1,-16,.2,'')
w=pal('compañía')-.12;corte(C('b'),-.2,8,-21);acorde(C('b')+.1,S1c-C('b')-.2,-14,(60,64,67,72),42,2600);abrazo(C('b')+.15,-15,'se acurrucan');ronron(C('b')+.3,S1c,-21,0,2,'contentos');pop(w,-14,.8,'COMPAÑÍA')
w=pal('como maltrato')-.12;corte(S1c,.2,10,-22);metal19(S1c+.1,-15,0,'la jaula');viento10(S1c,C('c'),-27,5,'la noche');tictac(S1c+.2,C('c'),.5,-21,.4,'');cui(S1c+.6,-19,0,.75,'solito');golpe(w,-12,nombre='MALTRATO')
w=pal('se muere')-.1;corte(C('c'),.2,14,-22);triste(w,1.2,-15);acorde(w+.1,max(.6,S2b-w-.15),-17,(57,60,64),45,1500)
w=pal('prestar')-.12;corte(S2b,-.2,18,-21);campo(S2b,S2c,-29,4);pasos(S2b+.1,w-.2,.3,-19,-.3,0,'la señora',5);pop(w,-13,.9,'SE PRESTA');cui(w+.25,-15,-.1,1.3,'')
w=pal('esté solo')-.2;corte(S2c,.2,20,-21);corredores(S2c+.1,w,-19,'llega corriendo',.5,.1,.14);bien(w,-13);cui(w+.25,-15,0,1.1,'son dos')
w=pal('se puso')-.1;corte(C('d'),.2,24,-21);gente22(C('d'),S3b,-18,'el país entero',3);golpe(C('d')+.3,-12,nombre='UN PAÍS ENTERO');aplausos(w,S3b,-20,'aplauden',4)
w=pal('tan chiquito')-.1;corte(S3b,-.2,26,-21);tono(S3b+.1,max(.4,w-S3b),880,1500,-21,.1,'se hace chiquito');cui(w+.1,-16,0,1.6,'');brilla(w,-16,.2,'')
w=pal('estás bien')-.12;corte(C('e'),.2,30,-21);lat(C('e')+.1,-12,'tu corazón');let(w,-14,'«estoy bien»');mal(w+.55,-17,'mentira')
w=pal('nadie')-.1;corte(S4b,-.2,32,-22);gente22(S4b,S4c,-25,'los demás, juntos',6);pop(w,-14,.7,'')
w=pal('con el teléfono')-.12;corte(S4c,.2,34,-22);loza(S4c+.2,-14,-.2,'un solo plato',3);notif(S4c+.7,-16,.2);triste(w,.9,-18)
w=pal('no es debilidad')-.1;corte(C('f'),.2,40,-21);acorde(C('f')+.2,S5b-C('f')-.3,-14,(60,64,67,72),42,2600);golpe(w,-16,nombre='NO ES DEBILIDAD')
w=pal('por ley')-.12;corte(S5b,-.2,42,-21);roce(S5b+.1,max(.3,w-S5b-.1),-14,600,3600,0,7,'baja la ley');golpe(w,-15,nombre='POR LEY');cui(w+.62,-19,.2,1.2,'');acorde(w,C('g')-w-.1,-15,(60,64,67,72,76),29,2900);w_ley=w
corte(C('g'),0,56,-22);envia(C('g')+.3,pal('a ese amigo')+.5);notif(S6b+.1,-14);pop(pal('bien solo'),-14,.8,'¿SEGURO?')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2,respiro=[(C('f')-.1,C('f')+2.2,3),(S5b,w_ley+.9,4)])
