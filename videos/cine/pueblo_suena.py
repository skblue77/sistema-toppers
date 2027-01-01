"""python pueblo_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos y musica propia de «En este pueblo se te enciende la casa»"""
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'corto_suena.py')).read())
L=J['luz'];L2=J['luz2']   # cuando se enciende la casa (escena 1) y la de ella (escena del rio)
# el pueblo de noche
amb('crickets',0,E['apaga']+.1,-31,2200,7000,nombre='grillos',fa=.25,fb=.2);fondo(0,E['apaga'],-34,90,500,[(0,1),(E['apaga']-.1,1),(E['apaga'],0)],3,'noche')
for i,z in enumerate((0,.13,.24)):tic(L+z,-17+i,1.1)
luz_si(L+.30,-10,1.,'se enciende la casa')
# el interruptor no hace caso
for i,q in enumerate((.45,.95,1.35,1.7)):
    if E['apaga']+q<E['reloj']-.1:clon(E['apaga']+q-.03,-17,1.5+.1*(i%2),.1,'interruptor' if i==0 else '');tic(E['apaga']+q+.07,-18,.7)
# las dos de la manana
t0=E['reloj'];clon(t0+.56,-17,.42,0,'aguja del reloj');c=pico(rms(esc('5-219044-A-46',lo=90,hi=5500)));A(norm(fade(c[:n_(2.4)],.003,1.2)),t0+.64,-13,.15,small=-10,name='campana de la torre')   # reloj de iglesia, CC0
# los vecinos
pasos([E['vecinos']+.15,E['vecinos']+.55,E['vecinos']+.95],-19,90,3,'vecinos en la calle',.3);aire(E['vecinos']+1.15,.5,-26,500,1500,.2,9,'murmullo',.5)
# siete meses
hojas(E['meses'],E['cobija'],7,-20,s=4,nombre='hojas que pasan');fondo(E['meses'],E['cobija'],-29,150,900,[(E['meses'],0),(E['meses']+.5,1),(E['cobija']-.3,1),(E['cobija'],0)],6,'viento')
# cobija y focos
tela(E['cobija']+.15,-12,31,'tapa la ventana',.5);A(sub(.3,120,70,.03,.08,1.5,.3),E['cobija']+.58,-17)
t0=E['focos']
for i,z in enumerate((.10,.34,.62)):A(modal(np.array([2100,3600,5900])*(1+.07*i),[.05,.03,.02],[1,.6,.35],.25,.5,i),t0+z,-17,-.2+.2*i,small=-13,name='focos en la caja' if i==0 else '')
A(norm(sum(np.sin(TAU*f*tt(1.5))*a for f,a in((120,1),(240,.5),(360,.25)))*env(1.5,[(0,0),(.25,1),(1.1,.8),(1.5,0)])),W_('brilla')-.1,-25,small=-12,name='siguen zumbando')
# la casa de ella, del otro lado del rio
cubre(E['ventana'],E['gira'],[(E['ventana'],0),(E['ventana']+.7,1),(E['gira']-.5,1),(E['gira'],0)],norm(filt(R(8).standard_normal(n_(E['gira']-E['ventana'])+1),180,1100)*(.7+.3*np.sin(np.arange(n_(E['gira']-E['ventana'])+1)/SR*2.1))),-31,'el rio lejos')
# vuelve a vivir
aire(E['gira']+.45,.6,-19,400,2300,.2,12,'cierra la cortina',.6);pasos([E['gira']+1.2+.42*i for i in range(3) if E['gira']+1.2+.42*i<E['fogata']-.1],-19,100,5,'se va caminando',.2)
y=bucle(rms(esc('4-181563-A-12',lo=120,hi=8000)),E['duerme']-E['fogata']+.1)   # fuego de verdad, CC0 (ESC-50)
cubre(E['fogata'],E['duerme'],[(E['fogata'],0),(E['fogata']+.12,1),(E['duerme']-.25,1),(E['duerme'],0)],norm(y),-17,'fogata')
# se durmio a oscuras
luz_no(E['duerme']+.55,1.8,-23,'la luz se apaga sola');tic(E['duerme']+2.3,-17,.6);amb('crickets',E['duerme']+1.6,E['rio']+1.,-33,2200,7000,1,'grillos otra vez')
# el rio y la casa de ella
d=E['final']-E['rio'];cubre(E['rio'],E['final'],[(E['rio'],0),(E['rio']+.6,1),(E['final']-.6,.8),(E['final'],0)],norm(filt(R(9).standard_normal(n_(d)+1),160,1500)*(.65+.35*np.sin(np.arange(n_(d)+1)/SR*1.7)*np.sin(np.arange(n_(d)+1)/SR*.6))),-28,'el rio')
luz_si(L2,-9,1.19,'se enciende la de ella');madera(E['orilla']+1.1,-20,.7,7,'el bote');gota(E['orilla']+1.9,-22,.8);madera(E['orilla']+2.9,-22,.75,9)
# se encienden las demas
for i,(z,k) in enumerate(((.55,1.),(1.0,1.12),(1.5,1.26),(1.95,1.34),(2.45,1.5),(3.0,1.68))):
    if E['final']+z<FIN_-.6:luz_si(E['final']+z,-19-.4*i,k,'mas casas' if i==0 else '')
# musica propia: piano solo cuando se duerme, cuerdas cuando se enciende la luz de ella
M0=E['duerme']+.15;b=(L2-M0)/max(2,round((L2-M0)/3.3));nb=round((L2-M0)/b);AC=[(38,(57,60,64,65)),(34,(58,62,65,69)),(31,(58,62,65,67)),(36,(58,60,64,67))][-nb:]+[(41,(60,64,67,69)),(40,(60,64,67,72)),(38,(60,65,69,72)),(34,(62,65,69,72)),(36,(60,65,67,72)),(41,(60,65,69,72))]
ME=[(76,72),(74,69),(70,72),(74,72)][-nb:]+[(81,79),(79,76),(77,76),(74,77),(79,76),(77,77)];P,S_,F_=[],[],[]
for i,(ba,ac) in enumerate(AC):
    t=M0+i*b
    if t>FIN_-.3:break
    f=i>=nb;v=46+8*f;P+=[(t,ba,b*.98,v),(t,ba+12,b*.98,v-10)]+[(t+b/8*(j+1)+.008*((j*3)%4),ac[(0,1,2,3,2,1,2)[j]],b*.42,v-12-3*(j%2)) for j in range(7)];P+=[(t+.01,ME[i][0],b*.55,v+14),(t+b*.625,ME[i][1],b*.4,v+6)]
    S_+=[(t,n,b*1.04,44+14*f) for n in(ba+12,)+ac[1:]] if f else [];F_+=[(t,n,b*1.05,40) for n in ac[:3]]
T=FIN_+.5;mu=voz_nota(P,0,T,0,hi=7500)+voz_nota(F_,89,T,-17,hi=2600,lo=150)+(voz_nota(S_,48,T,-10,hi=5200,lo=120) if S_ else 0)
cierra(mu,[(0,-90),(M0-.1,-12),(L2-.6,-10),(L2+.2,-6.5),(E['final'],-7),(W_('encendida',-1)+.5,-6.5),(W_('encendida',-1)+1.2,-3),(FIN_,-3)],duck=3.5,gan=float(os.environ.get('GAN','1')))
