"""python trampa_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «Si te salio este video, corre»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def vidrio(t,g,s=0,nombre=''):golpe(t,g,g-2,nombre,110+8*s);A(modal(np.array([620,1180,2050])*(1+.04*s),[.10,.06,.04],[1,.5,.3],.25,.3,s),t,g-4,.5*(-1)**s,small=-11)
def resorte(t,g,nombre=''):   # la ratonera se cierra
    golpe(t,g,g+2,nombre,64);madera(t,g-1,.7,1);A(norm(filt(R(7).standard_normal(n_(.14)),1200,8000)*env(.14,[(0,0),(.002,1),(.03,.3),(.14,0)])),t,g-2,small=-10)
    q=tt(.9);A(norm(np.sin(TAU*(190*q+6*np.sin(TAU*21*q)*np.exp(-q*5)))*np.exp(-q*5.5)),t+.02,g-10,.2,small=-9)
# 1 golpea el vidrio desde adentro
a,b=e_['corre'],e_['trampa'];C=S('corre','corre')-.14
for i in range(int((b-a)*5.2)):
    t=a+.04+i/5.2
    if abs(t-C)>.12 and t<b-.1:vidrio(t,-15,i%2,'golpea el vidrio' if i==0 else '')
golpe(C,-7,-5,'corre',58)
for i in range(3):A(modal(np.array([622,933,1244]),[.20,.12,.06],[1,.5,.3],.3,.1,i),C+.02+.17*i,-15,.3*(-1)**i,small=-8,name='alarma' if i==0 else '')
# 2 es el cebo
a,b=e_['trampa'],e_['alguien'];aire(a,.8,-14,2600,260,0,5,'se aleja',.3);madera(a+.75,-15,.7,3);q=tt(b-a-.3);A(norm(np.sin(TAU*(120+40*q)*q)*env(b-a-.3,[(0,0),(.5,.3),(b-a-.35,1),(b-a-.3,0)])),a+.3,-30,small=-14,name='resorte tenso')
# 3 y 4 cuenta
a,b=e_['alguien'],e_['dos'];i=0;t=a+.05
while t<b-.05:tic(t,-17,.8 if i%2 else 1.);t+=.275;i+=1
fondo(a,e_['dije'],-29,80,1400,[(a,0),(a+.1,1),(e_['dije']-.05,1),(e_['dije'],0)],8,'proyector')
a,b=e_['dos'],e_['dije'];DD=S('dos','dos')-.1
for j,t in enumerate((a+.02,DD)):A(modal(np.array([933,1866]),[.18,.07],[1,.3],.35,.1,j),t,-13,0,small=-8,name='tres' if j==0 else 'dos');golpe(t,-16,-14,'',80)
for j in range(3):
    t=DD+.45+j*.42
    if t<b-.2:golpe(t,-13,-10,'latido' if j==0 else '',50);golpe(t+.13,-16,-13,'',46)
aire(b-.28,.28,-15,200,2200,0,9,'',.95)
# 5 zas
a,b=e_['dije'],e_['visto'];resorte(a,-5,'¡zas!')
for j in range(4):A(modal([1244*(1,1.19,1.5,1.33)[j]],[.16],[1],.3,0,j),a+.5+.14*j,-23,.4*(-1)**j,small=-8,name='estrellitas' if j==0 else '')
# 6 visto
a,b=e_['visto'],e_['ultima'];VV=S('visto','visto')-.12
for j,z_ in enumerate((.10,.62,1.42,2.42)):pop(a+z_,-16,1.1+.06*j,'mensajes' if j==0 else '')
golpe(VV,-12,-10,'visto',62);A(modal(np.array([740,555,1480]),[.5,.5,.15],[1,.7,.2],.9,.1,4),VV+.02,-16,small=-7)
# 7 la lupa
a,b=e_['ultima'],e_['chat'];UU=S('ultima','ultima')-.15;tela(a+.05,-17,11,'debajo de la cobija',.5);amb('crickets',a,b,-32,2200,7000,0,'',.1,.1);pop(UU,-13,.9,'2:47');aire(a+.4,.5,-22,500,2400,.3,12,'',.5)
# 8 la jaula
a,b=e_['chat'],e_['puerta'];CC=S('chat','chat')-.35;fondo(a,b,-29,50,220,[(a,0),(a+.2,1),(b-.1,1),(b,0)],13,'');aire(CC-.33,.33,-16,1800,200,0,14,'cae el techo',.9);golpe(CC,-8,-6,'su chat',66);A(modal(np.array([180,410,770,1230]),[.9,.6,.35,.2],[1,.7,.4,.2],1.3,.3,5),CC,-14,small=-7,name='reja')
# 9 abierta
a,b=e_['puerta'],e_['final'];MM=S('meses','puerta')-.3;q=tt(1.1);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(np.interp(q,[0,.5,1.1],[190,310,240]))/SR))*(.5+.5*np.sin(TAU*17*q)),300,2600)*env(1.1,[(0,0),(.1,.7),(.8,1),(1.1,0)])),a+.1,-25,.4,small=-9,name='chirrido de la puerta');pop(MM,-13,.85,'abierto');brillo(MM+.1,-18,944,16)
# 10 a otro
a=e_['final'];VA=S('va','final')-.1;amb('chirping_birds',a,FIN_,-29,1200,8000,0,'',.3,.6);pasos((a+.1,a+.4,a+.7),-18,s=20);aire(a+.72,.5,-17,700,3200,.3,17,'se lo manda',.5);aviso(a+1.3,-14,'le llega');A(norm(filt(np.sign(np.sin(TAU*np.cumsum(np.linspace(160,330,n_(.5)))/SR)),250,2200)*env(.5,[(0,0),(.05,.6),(.45,1),(.5,0)])),VA-.15,-25,.4,small=-10,name='se levanta la trampa')
madera(VA+.27,-12,.8,7)
cierra(None,gan=float(os.environ.get('GAN','1.25')))
