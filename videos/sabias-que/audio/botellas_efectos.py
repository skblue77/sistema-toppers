"""Efectos y mezcla de LA GUERRA DE LAS BOTELLAS (isla Hans).  python botellas_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
def bien(t,g=-14):camp(t,79,g,.1,.35,"¡bien!");camp(t+.11,84,g,.1,.7)
def cui(t,g=-15,p=0,k=1.,n="",s=0):
    """conejillo de Indias: silbidito que sube (cui cui)"""
    for i in range(3):
        d=.16;N=n_(d);x=np.arange(N)/SR;f=(620+900*(x/d)**1.6)*k*(1+.04*i);y=np.sin(2*np.pi*np.cumsum(f)/SR)+.35*np.sin(4*np.pi*np.cumsum(f)/SR);A(norm(y)*env(d,[(0,0),(.03,.8),(d*.75,1),(d,0)]),t+i*.2,g,p,small=-10,big=-20,name=n if i==0 else "")
S1b=pal('Y sus armas')-.14;S1b2=pal('y dejó una')-.14;S1c=pal('Luego llegó')-.14;S2b=pal('y una nota')-.14;S3b=pal('Hasta que')-.14;S4b=pal('Pero ahí')-.14;S5b=pal('A veces')-.14;S6b=pal('con la que')-.12
def brindis(t,g=-13,p=0,n='',s=0):camp(t,96,g,p,.8,n);camp(t+.02,103,g-5,p,.5);loza(t,g-3,p,'',s)
brindis=poco(brindis,3)
w=pal('cincuenta')-.1;golpe(0,-14,nombre='arranque');olas(0,S1b,-22,2,'el mar');viento10(0,S1b,-24,3);[A(sub(.2,105,58,.03,.07,2.,.5),.15+.3*i,-15,.1*(-1)**i,small=-13,name='tambores' if i==0 else '') for i in range(int((S1b-.3)/.3))];golpe(w,-11,nombre='49 AÑOS')
w=pal('eran botellas')-.1;corte(S1b,.2,3,-21);[pip(S1b+.15+.2*i,-17,.1,880,'¡peligro!' if i==0 else '') for i in range(max(1,int((w-S1b-.2)/.2)))];brindis(w+.2,-9,0,'¿BOTELLAS?',2);brilla(w+.3,-16,.2,'')
w=pal('su bandera')-.12;corte(C('b'),-.2,8,-21);viento10(C('b'),S1b2,-20,4,'la nieve');tronpa(pal('Canadá')-.05,.5,-15,-.1,'CANADÁ');madera(w+.2,-10,.2,.7,'clava la bandera',2)
w=pal('de whisky')-.12;corte(S1b2,.2,10,-21);viento10(S1b2,S1c,-24,5);loza(S1b2+.4,-12,0,'la botella',4);pop(w,-13,.9,'')
w=pal('Dinamarca')-.1;corte(S1c,-.2,12,-21);olas(S1c,C('c'),-18,6,'el barco');tronpa(w,.6,-14,.1,'DINAMARCA');madera(S1c+.5,-17,-.3,.6,'cruje el barco',6)
w=pal('dejó otra')-.12;corte(C('c'),.2,14,-21);viento10(C('c'),S2b,-24,7);madera(C('c')+.3,-10,-.2,.75,'su bandera',3);loza(w+.25,-12,.1,'otra botella',7);pop(w,-13,.9,'¡OTRA!')
w=pal('bienvenidos')-.12;corte(S2b,-.2,18,-21);hoja(S2b+.1,-13,0,'la nota');lapiz(w,min(w+1.2,C('d')-.2),-15,'escribe',4);jiji(w+1.,-17,.2,'')
corte(C('d'),.2,22,-21);P=1/4.2;N_=max(2,int((S3b-C('d')-.1)/P));[(madera(C('d')+i*P+.08,-14,.3*(-1)**i,.7+.05*i,'bandera tras bandera' if i in(0,4) else '',i),brindis(C('d')+i*P+.14,-18,-.3*(-1)**i,'',i)) for i in range(N_)]
w=pal('partieron')-.05;z=pal('a la mitad')-.1;corte(S3b,.2,24,-21);olas(S3b,C('e'),-23,9);crac13(w,-9,0,'parten la isla',3);golpe(w+.05,-9);brindis(z+.05,-12,0,'¡salud!',9);bien(z+.2,-14);aplausos(z,C('e')-.05,-21,'',5)
w=pal('también')-.1;corte(C('e'),.2,30,-21);trueno13(C('e')+.05,-14,'truena');lat(C('e')+.3,-12);golpe(w,-13,nombre='USTEDES TAMBIÉN')
w=pal('ya no se')-.1;corte(S4b,-.2,32,-22);[let(S4b+.15+.42*i,-14,'mensajes que duelen' if i==0 else '',.2*(-1)**i) for i in range(3)];patin(w,C('f')-.1,-20,-.1,.1,'el borrador');mal(w+.7,-15,'no se borra')
w=pal('de ganar')-.12;corte(C('f'),.2,40,-21);brilla(C('f')+.1,-15,0,'el trofeo');mal(w,-13,'no');golpe(w,-12,nombre='NO ES GANAR')
w=pal('es partir')-.1;corte(S5b,-.2,42,-21);acorde(S5b+.2,C('g')-S5b-.3,-13,(60,64,67,72,76),29,2700);crac13(w,-14,0,'a la mitad',5);amores(w+.45,4,-17)
corte(C('g'),0,56,-22);envia(C('g')+.3,pal('a esa persona')+.5);notif(S6b+.1,-14);pop(pal('perder')-.4,-14,.8,'¿MITAD Y MITAD?')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2,respiro=[(S3b,C('e')-.2,2),(C('f'),C('g')-.2,3.5)])
