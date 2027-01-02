"""python feliz_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «43 feliz año y tu esperando uno»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E;S=lambda w,k=0:W_(w,k)
# llegan 43
a,b=e_['conteo'],e_['ese'];U=S('sigues')+.12;amb('fireworks',a,b,-30,120,5000,0,'fuegos lejos',.1,.3)
for i in range(43):
    t=-.85+i*(U+.62)/43
    if t>.02:A(modal(np.array([880,1760])*(1+.03*(i%7)),[.05,.025],[1,.3],.15,.2,i),t,-17-(i%3),.5*(-1)**i,small=-11,name='llegan mensajes' if i==12 else '')
aire(U-.05,.9,-15,160,2400,0,3,'se caen todos',.25);golpe(U+.02,-13,-11,'',60)
for i in range(9):truena(U+.25+.07*i,-24,.5+.05*i,i)
brillo(U+.30,-15,630,4,'falta uno')
a=e_['ese'];tela(a+.10,-22,1);tic(a+.20,-16,.8)
# la fiesta
a,b=e_['abrazo'],e_['senal'];amb('clapping',a,b,-27,300,5000,0,'la fiesta',.1,.25);amb('laughing',a,b,-30,200,4000,0,fa=.2,fb=.3);amb('fireworks',a,b,-30,120,5000,1,fa=.1,fb=.3);O1=S('otra')-.25;D_=(O1+.3-a)/4
for i in range(4):pop(a+.04+i*D_,-15,1.0+.07*i,'otro abrazo' if i==0 else '');tela(a+.08+i*D_,-20,10+i)
aire(O1+.1,.8,-18,250,2400,.5,5,'la otra mano',.6);aviso(O1+.85,-26,'sin mensajes',.5)
# las excusas
a,b=e_['senal'],e_['durmio'];amb('crickets',a,b,-29,2200,7000,1,'en el techo',.1,.15);amb('fireworks',a,b,-29,120,5000,2,fa=.1,fb=.15);madera(a+.15,-20,.7,2)
for i in range(4):A(modal(np.array([660*1.122**(2*i),1320*1.122**(2*i)]),[.07,.03],[1,.3],.2,.2,i),a+.36+.10*i,-16,.3,small=-10,name='señal llena' if i==0 else '')
a,b=e_['durmio'],e_['foto'];amb('snoring',a,b,-17,90,2200,0,'dormido',.05,.2);amb('fireworks',a,b,-22,100,5000,3,'con esos fuegos',.05,.15);pop(a+.06,-15,.7);pop(b-.16,-11,.8,'se rompe la nube')
# la foto
a,b=e_['foto'],e_['vibra'];tic(a+.05,-13,.9);aire(a-.05,.35,-20,400,3200,0,6,'',.5);copas(S('brindando')+.02,-10);fondo(a,b,-28,200,900,[(a,0),(a+.2,1),(b-.1,1),(b,0)],7,'otra fiesta')
# vibro
a,b=e_['vibra'],e_['tia'];V=S('vibro')-.02;fondo(a,b,-28,150,800,[(a,0),(a+.1,1),(b-.1,1),(b,0)],8,'');vibra(V,-10,'vibra');aviso(V+.03,-12,'un mensaje');tela(V+.30,-15,9,'se lanza',.3);aire(V+.34,.4,-15,400,3600,-.4,9,'',.4)
for i in range(4):A(modal(np.array([1400,2300,3600])*(1+.07*i),[.10,.06,.04],[1,.6,.3],.35,.4,40+i),V+.46+.09*i,-16-i,.4,small=-9,name='el plato' if i==0 else '')
# la tia
a,b=e_['tia'],e_['triste'];T1=S('gatito')-.08;T2=S('bendiciones');fondo(a,b,-29,150,800,[(a,0),(a+.1,1),(b-.1,1),(b,0)],12,'');pop(T1,-12,1.1,'el gatito');A(norm(fade(esc(CC0['cat'][0],lo=250,hi=6000)[:n_(.9)],.02,.3)),T1+.10,-16,.1,small=-12,name='miau')
for i in range(7):A(modal(np.array([1046,2093])*(1,1.122,1.26,1.5,1.68,1.89,2.0)[i],[.16,.07],[1,.3],.4,.2,i),T2-.06+.055*i,-17,.3*np.sin(i),small=-8,name='bendiciones' if i==0 else '')
# solo
a,b=e_['triste'],e_['hola'];fondo(a,e_['hola']+2,-26,60,300,[(a,0),(a+.3,1),(b+1.2,.8),(b+2,0)],13,'solo')
for i in range(5):tic(a+.12+.24*i,-15,.5+.03*i);A(modal(np.array([330,660]),[.2,.08],[1,.3],.5,.2,i),a+.12+.24*i,-22,.4*(-1)**i,small=-8,name='pasan las horas' if i==0 else '')
TH=S('hola');aviso(TH-.04,-10,'hola');pop(TH-.02,-12,1.1);TO=S('olvida')
for i in range(5):pop(TO+.05+.17*i,-12,.8+.09*i,'se olvida todo' if i==0 else '');truena(TO+.06+.17*i,-16,.9,i)
brillo(TO+.55,-14,944,14)
# el rayo
a,r,f=e_['cara'],e_['rayo'],e_['humo'];fondo(a,r,-27,50,220,[(a,0),(a+.3,1),(r-.1,1),(r,0)],15,'silencio')
for i,z in enumerate((.1,.75)):cohete(a+z,-24,i,'fuegos lejos' if i==0 else '')
carga_s(a+1.0,r,-19);rayo_s(r,f,-12)
for i,z in enumerate((e_['azotea']+.3,e_['azotea']+.9)):cohete(z,-21,i+2)
c_=e_['ciudad']
for i in range(12):aire(c_+.05+.095*i,.16,-24+.3*i,700,4200,.7*np.sin(i*2),20+i,'no era el unico' if i==0 else '',.2)
golpe(e_['mundo']+.02,-15,-11,'el mundo entero',46)
a,b=e_['humo'],e_['contesta'];A(norm(filt(R(33).standard_normal(n_(1.1)),1800,7000)*env(1.1,[(0,0),(.05,1),(.4,.4),(1.1,0)])),a+.02,-22,small=-14,name='humo');vibra(b-.46,-12,'vibra otra vez')
# la tia otra vez
a,b=e_['contesta'],e_['doce'];pop(a+.02,-12,1.,'¿ya cenaste?')
for i in range(12):
    t=a+.38+i*(b-a-.95)/12;tic(t,-19-(i%2),.9+.06*(i%3))
aire(b-.52,.35,-16,500,4200,.3,35,'enviado',.5);pop(b-.40,-13,1.2)
a,b=e_['doce'],e_['final'];P=S('punto');amb('laughing',a,b,-31,200,4000,1,'su casa',.1,.2)
t=a+.1;i=0
while t<P-.1:tic(t,-15-(i%2)*2,.6);t+=.5;i+=1
A(norm(fade(esc(CC0['church_bells'][0],lo=150,hi=5000)[:n_(2.6)],.01,1.2)),P,-15,0,small=-8,name='las doce');aire(P+.05,.7,-17,500,4200,.4,36,'lo manda',.5);amb('clapping',P,e_['final']+.5,-25,300,5000,0,fa=.1,fb=.4)
a=e_['final'];aviso(a+.06,-11,'feliz año, tia');brillo(a+.80,-12,944,37,'ella feliz');amb('clapping',a+.7,FIN_,-26,300,5000,0,fa=.3,fb=.5)
for i in range(3):cohete(a+1.0+.5*i,-17-i,i+5,'fuegos' if i==0 else '')
cierra(None,gan=float(os.environ.get('GAN','1.25')))
