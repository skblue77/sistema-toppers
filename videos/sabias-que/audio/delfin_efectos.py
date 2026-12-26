"""Efectos y mezcla de EL DELFIN.  python delfin_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
mar_=lambda a,b,g=-31,s0=0.,n='':amb('q_agua',a,b,g,60,5000,s0,n)
SIL=dict(b=lambda q:np.sin(q*TAU*1.5)*(.4+.6*q),a=lambda q:-(np.sin(q*TAU*2)*.55+np.where(q<.5,.5,-.5)*np.sin(q*TAU)),c=lambda q:-(np.abs(np.sin(q*TAU*1.25))*1.5-.7))
def silbo(t,k,d=.6,g=-17,p=0,n='',lejos=0):   # el silbido que se ve dibujado: misma curva, hecha sonido
    q=tt(d);f={'b':2100,'a':2700,'c':1700}[k]*2**(.55*SIL[k](q/d));y=np.sin(TAU*np.cumsum(f)/SR)+.12*np.sin(2*TAU*np.cumsum(f)/SR)
    if lejos:y=filt(y,700,3000)
    A(norm(y)*env(d,[(0,0),(.04,1),(d-.08,.85),(d,0)]),t,g,p,small=-10,big=-12,name=n)
def clics(t,n=10,g=-22,p=0,nombre=''):
    for i in range(n):A(modal([3300,5200],[.004,.003],[1,.6],.03,.5,i),t+.035*i*(1-.02*i),g,p,small=-16,name=nombre if i==0 else '')
# 1 tienen nombre
n=pal('tienen nombre');mar_(0,cor('b'),n='bajo el agua');golpe(0,-15,nombre='arranque');bur(.1,-20,.3);clics(.35,12,-20,-.2,'delfin');pop(n-.08,-18,.8,'gafete');silbo(n+.1,'b',.65,-15,0,'su nombre')
# 2 un silbido; cada uno el suyo
q=pal('un silbido')-.05;c=pal('Cada uno')-.12;corte(cor('b'),.2,6);mar_(cor('b'),cor('c'),-32,1.);silbo(q,'b',.6,-14,-.1,'silbido');corte(c,-.2,8,-21)
for i,k in enumerate('bac'):silbo(c+.25+.28*i,k,.5,-16,-.3+.3*i,'cada uno el suyo' if i==0 else '')
# 3 vivieron juntas; las separaron
b=pal('Bailey y');l=pal('Luego')-.12;s=pal('las separaron');corte(cor('c'),.2,16);mar_(cor('c'),cor('d'),-31,2.);silbo(b+.05,'b',.4,-18,-.4,'Bailey');silbo(b+.5,'a',.4,-18,.4,'Allie')
for i in range(4):glup(b+.95+.33*i,-22,.4*(-1)**i,.8)
amores(b+1.,4,-24,76);corte(l,0,18,-23);clon(s+.45,-12,.45,0,'las separan');golpe(s+.48,-15);triste(s+.1,1.1,-22);silbo(s+.85,'a',.4,-25,.6,'',1)
# 4 veinte anos; una grabacion
v=pal('a Bailey le')-.12;g=pal('una grabación');corte(cor('d'),.2,26);mar_(cor('d'),cor('e'),-31,.5);sube_num(cor('d')+.05,v-.25,20,-21,'20 anos');camp(v-.2,79,-20,0,.9);corte(v,-.2,28,-22);viaja(v,.5,-20,1500,400,.2,.4,'baja la bocina');A(B('q_prende'),g-.03,-16,.4,small=-13,name='la prenden')
# 5 era Allie; la reconocio
a=pal('de Allie');r=pal('lo reconoció');corte(cor('e'),0,36,-25);mar_(cor('e'),cor('f'),-32,1.5);silbo(cor('e')+.15,'a',max(.6,a+.2-cor('e')-.15),-13,.4,'el silbido de Allie',1);lat(a+.1,-14);viaja(r-.1,.6,-19,500,1500,-.5,.2,'nada hacia ella');silbo(r+.05,'b',.55,-15,-.1,'le contesta');clics(r+.65,10,-22);acorde(r,cor('f')-r,-20,(60,64,67,72,76),37,3000,'la reconocio');amores(r+.2,5,-22,79)
# 6 cuando oyes su nombre
o=pal('cuando oyes')-.12;m=pal('su nombre');corte(cor('f'),.2,46);amb('q_ciudad',cor('f'),m,-34,150,5000,0,'con amigos');A(B('q_risa',a=0,b=.9),cor('f')+.2,-23,-.4,small=-13);corte(o,0,48,-24);pop(o+.05,-19,.8,'y Ella dijo');golpe(m,-15,nombre='su nombre');[lat(m+.05+.62*i,-12-i,'el corazon' if i==0 else '') for i in range(3) if m+.05+.62*i<cor('g')-.2]
# 7 no significa que tengas que volver
z=pal('no significa')-.12;x=pal('que volver');corte(cor('g'),-.2,54,-22);acorde(cor('g')+.1,z-cor('g'),-24,(53,57,60,65),55,1900,'te acuerdas');pop(cor('g')+.1,-21,1.1);corte(z,.2,56);pop(z+.1,-19,.7,'volver');pasos(z+.2,33.0,.42,-19,-.3,.4,'sigues caminando',60);mal(x-.05,-19,'no hay que volver');acorde(x-.05,33.2-x,-17,(60,64,67,72,76),57,3600,'');lat(x+.1,-14)
redoble()
if __name__=='__main__':mezclar()
