"""python telefono_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos y musica propia de «El telefono que no deja de buscar»"""
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'corto_suena.py')).read())
def ping(t,g,k=1.,ecos=2,nombre=''):   # la señal que sale: suave, redonda y con eco
    for i in range(ecos+1):q=tt(.6);A(norm((np.sin(TAU*740*k*q)+.35*np.sin(TAU*1110*k*q))*env(.6,[(0,0),(.012,1),(.12,.35),(.6,0)])),t+i*.17,g-7*i,.25*(-1)**i,small=-6,name=nombre if i==0 else '')
def apaga(t,g,nombre=''):q=tt(.22);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,.22],[620,240]))/SR)*env(.22,[(0,0),(.01,1),(.15,.6),(.22,0)])),t,g,small=-12,name=nombre)
def bip(t,g,nombre=''):   # bateria baja
    for i in range(2):q=tt(.10);A(norm(np.sin(TAU*(880-160*i)*q)*env(.10,[(0,0),(.006,1),(.07,.8),(.10,0)])),t+.14*i,g,small=-14,name=nombre if i==0 else '')
# en la cabaña
amb('wind',0,E['manana'],-27,120,1400,nombre='viento afuera',fa=.3);fue=bucle(rms(esc('4-181563-A-12',lo=300,hi=7000)),E['cabana']);cubre(0,E['cabana'],[(0,1),(E['cabana']-.1,1),(E['cabana'],0)],norm(fue),-25,'el quinque')
for i in range(3):golpe(.30+i*.604,-15-i,-14,'brinca de contento' if i==0 else '',150)
brillo(.12,-17,660,1,'cien por ciento');luz_no(E['morir']+.35,.9,-13,'baja la luz');glup(E['morir']+.95,-15,0,.9,'se asusta')
mal(E['cabana']+.95,-15,'sin señal')
for i,t in enumerate((.45,(E['busca']-E['cierra'])*.46+.45)):apaga(E['cierra']+t,-12,'se apagan los juegos' if i==0 else 'se apagan los videos')
t=E['busca']+.1;i=0
while t<E['antena']-.3:ping(t,-17,1.,1,'busca señal' if i==0 else '');t+=1.1;i+=1
for i,t in enumerate((.35,1.75,3.1)):ping(E['antena']+t,-14-1.5*i,.84,3,'la señal se va lejos' if i==0 else '')
for i,k in enumerate(('b0','b1','b2')):golpe(J[k],-9-i*.5,-9,('ochenta','cincuenta','veinte')[i],105-18*i);apaga(J[k]+.02,-15)
madera(E['solo']+.25,-14,.6,3,'se sienta');bip(E['solo']+2.35,-17,'bateria baja')
T=E['avion']+J['avion'];t=E['avion']+.5;i=0
while t<T-1.2:ping(t,-20,1.,1,'todavia busca' if i==0 else '');t+=1.5;i+=1
tic(T-.02,-8,.8);brillo(T+.02,-13,523,4,'modo avion');aire(T+.55,.7,-17,500,2600,.3,7,'pasa el avioncito',.5)
# tu tambien
amb('chirping_birds',E['manana'],E['tarde']+.1,-23,1500,8000,nombre='amanece',fa=.2,fb=.3);tela(E['manana']+.30,-14,5,'se estira',.5)
for i,t in enumerate((.9,3.3)):vibra(E['tarde']+t,-20,'el telefono' if i==0 else '')
bip(E['tarde']+2.0,-16,'bateria baja');bip(E['tarde']+4.6,-18)
fondo(E['donde'],E['vuela'],-21,120,900,[(E['donde'],0),(E['donde']+.3,1),(E['vuela']-.2,1),(E['vuela'],0)],6,'viento en la montaña');ping(E['donde']+.7,-15,.84,3,'nadie contesta')
d=E['envia']-E['vuela'];aire(E['vuela']+.35,.9,-12,250,2200,0,11,'despega',.5);cubre(E['vuela'],E['envia'],[(E['vuela'],0),(E['vuela']+.7,1),(E['envia']-.6,.8),(E['envia'],0)],norm(filt(R(14).standard_normal(n_(d)+1),150,1300)*(.6+.4*np.sin(np.arange(n_(d)+1)/SR*1.9))),-22,'vuela')
brillo(E['vuela']+d*.80,-17,784,6,'se llena la bateria');pop(E['envia']+.55,-13,1.1,'saluda');bip(E['envia']+2.0,-16,'uno por ciento')
AC=[(35,(59,62,66,69)),(31,(59,62,66,71)),(33,(57,62,64,69)),(38,(62,66,69,74)),(37,(61,64,69,73)),(35,(62,66,71,74)),(31,(59,62,67,71))];ME=[(78,74),(74,73),(76,69),(81,78),(76,73),(78,74),(74,74)]
M0,L2=E['manana']+.1,E['vuela'];mu=musica(M0,L2,AC,ME,3);f=J['subs'][-1][1]
cierra(mu,[(0,-90),(M0-.1,-12),(M0+2,-10),(L2-.6,-9),(L2+.2,-6),(E['envia'],-6.5),(f-.2,-6),(f+.5,-3),(FIN_,-3)],duck=3.5,gan=float(os.environ.get('GAN','1.5')))
