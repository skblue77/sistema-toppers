"""python campana_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «En este mundo, cuando algo pasa por última vez, suena una campana»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def bronce(t,g,n='',f=157.5,dur=4.2,pan=0,k=1.):   # campana de pueblo: zumbido grave, parciales inarmonicos y golpe del badajo
    P=[.5,1,1.2,1.5,2,2.74,3.76,4.07,5.4];D=[1.0,.85,.6,.5,.45,.28,.2,.16,.1];G_=[.5,1,.7,.35,.9,.45,.3*k,.22*k,.14*k]
    A(modal([f*p for p in P],[d*dur*.55 for d in D],G_,dur,.25,int(t*7)%50),t,g,pan,small=-4,name=n)
    A(norm(filt(R(int(t*9)%90).standard_normal(n_(.05)),700,5200)*env(.05,[(0,0),(.001,1),(.05,0)])),t,g-7,pan,small=-10)
def latido(t,g,n=''):golpe(t,g,g+3,n,50);golpe(t+.14,g-3,g,'',46)
# 1 la campana
a,b=e_['ultima'],e_['calle'];T1=S('suena','ultima')-.12;amb('wind',a,b,-28,150,1800,0,'tarde en el pueblo',.1,.3);amb('chirping_birds',a,T1,-32,1500,8000,0,'',.2,.1);madera(a+.35,-22,.7,2,'cruje la viga');madera(a+1.1,-23,.8,3);bronce(T1,-5,'suena la campana');bronce(T1+1.25,-10,'',dur=3.4)
for i in range(4):tela(T1+.12+.13*i,-20-i,30+i,'vuelan los pajaros' if i==0 else '')
# 2 la calle
a,b=e_['calle'],e_['nadie'];amb('laughing',a,b,-27,300,4200,1,'niños jugando',.15,.2);amb('chirping_birds',a,b,-31,1500,8000,0,'',.2,.2);i=0;t=a+.2
while t<b-.15:golpe(t,-15,-13,'la pelota' if i==0 else '',92);madera(t+.005,-21,.55,i);t+=.604;i+=1
# 3 nadie supo
a,b=e_['nadie'],e_['seguimos'];bronce(a+.05,-9,'la campana lejos',dur=3.0,pan=.35,k=.5);pop(a+.4,-15,1.0,'eh');pop(a+.52,-17,1.12)
# 4 mañana seguimos
a,b=e_['seguimos'],e_['cargo'];M_=S('manana','seguimos')-.15;pop(M_,-13,.95,'mañana seguimos');amb('crickets',a+.5,b,-28,2200,7000,0,'cae la noche',.9,.3)
for i in range(4):golpe(M_+.45+.33*i,-20-2*i,-16-2*i,'se va' if i==0 else '',88)
golpe(a+.12,-17,-15,'la pelota se queda',90)
# 5 te cargo
a,b=e_['cargo'],e_['oyo']
for i in range(int((b-a)/.75)):madera(a+.25+.75*i,-20,.5,i,'pasos en casa' if i==0 else '');golpe(a+.25+.75*i,-19,-17,'',62)
t=a+.3;i=0
while t<e_['hoy']-.3:aire(t,1.0,-29,300,1300,0,40+i,'duerme' if i==0 else '',.5);t+=1.7;i+=1
# 6 ella si la oyo
a,b=e_['oyo'],e_['ratito'];O_=S('oyo','oyo')-.5;bronce(max(a+.05,O_),-9,'ella la oye',dur=3.6,pan=.3,k=.6);tela(b-.55,-18,44,'lo abraza mas')
# 7 un ratito mas
a,b=e_['ratito'],e_['hoy'];amb('crickets',a,b,-30,2200,7000,0,'',.3,.3)
for i in range(int((b-a)/.92)):golpe(a+.3+.92*i,-20,-18,'',60)
for i,f in enumerate((315,397,472,397,354,315)):A(modal([f*2,f*4],[.6,.2],[1,.22],.9,.05,i),a+.15+.33*i,-20,.2*(-1)**i,small=-5,name='la arrulla' if i==0 else '')
# 8 y sono hoy
a,b=e_['hoy'],e_['gente'];H=S('hoy','hoy')-.1;N_=S('nos','hoy')-.15;amb('chirping_birds',a,b,-31,1500,8000,0,'',.2,.2);bronce(H,-6,'suena hoy');pop(N_,-13,1.05,'nos vemos mañana');bronce(N_+.3,-9,'',dur=3.2)
# 9 la gente
a,b=e_['gente'],e_['corriste'];T_=S('tu','gente')-.15
for i in range(int((b-a-.1)/.19)):golpe(a+.05+.19*i,-21-2*(i%3),-17,'la gente camina' if i==0 else '',74+8*(i%4))
aire(a+.1,.6,-22,300,1800,-.4,51,'',.5);latido(T_,-10,'tu no');latido(T_+.55,-9)
# 10 corriste
a,b=e_['corriste'],e_['todo']
for i in range(int((b-a)/.21)):golpe(a+.03+.21*i,-11,-8,'corres' if i==0 else '',84);tela(a+.1+.21*i,-22,60+i)
aire(a,min(1.1,b-a),-15,500,3600,.3,61,'',.5)
# 11 le dijiste todo
a,b=e_['todo'],e_['fue'];d=b-a
for i in range(5):t=a+.15+i*(d-1.0)/5;pop(t,-14,.9+.08*i,'las palabras' if i==0 else '');A(modal([315*(1,1.19,1.335,1.5,2)[i]*2],[.7],[1],.9,.02,i),t+.03,-20,small=-5)
# 12 se fue, y no sono triste
a,b=e_['fue'],e_['aqui'];P_=S('primera','fue')-.1;ruido_=filt(R(70).standard_normal(n_(1.7)),60,420);A(norm(ruido_*env(1.7,[(0,0),(.25,1),(1.1,.6),(1.7,0)])),a+.1,-15,.3,small=-12,name='arranca el bus')
aire(a+.15,.5,-20,1800,7000,.2,71,'',.3);bronce(P_,-6,'la campana, sin tristeza',f=210,dur=4.4,k=1.1);bronce(P_+1.1,-9,'',f=262,dur=3.8,k=1.1)
for i in range(6):A(modal([630*(1,1.26,1.5,1.89,2,2.52)[i]],[1.0],[1],1.3,0,i),P_+.5+.28*i,-20,.35*np.sin(i*2),small=-4)
# 13 aqui no hay campana
a,b=e_['aqui'],e_['final'];amb('wind',a,b,-20,120,1500,0,'viento en la torre vacia',.3,.3);amb('crickets',a,b,-31,2200,7000,0,'',.3,.3);madera(a+.5,-22,.6,5,'cuerda sola');madera(a+1.5,-24,.65,6)
# 14 llamale hoy
a=e_['final'];L_=S('llamale','final')+.35;tic(L_,-9,.7);gota(L_,-13,1.2,'toca llamar')
for i in range(3):
    t=L_+.25+i*.91
    if t<FIN_-.4:q=tt(.55);A(norm((np.sin(TAU*420*q)+np.sin(TAU*472*q))*env(.55,[(0,0),(.03,1),(.48,1),(.55,0)])),t,-19,small=-12,name='esta llamando' if i==0 else '');bronce(t,-17,'',f=315,dur=1.6,k=.4)
cierra(None,gan=float(os.environ.get('GAN','1.25')))
