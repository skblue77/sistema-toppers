"""Todos los motores de LAST PLACE. Lee pista.json (donde esta cada carro y la camara, 60 veces por segundo, sacado de la animacion)
y le pone a cada uno su motor, su distancia, su lado y su efecto Doppler. El carro de YOU sigue las mismas revoluciones y marchas que se ven en el volante.
Las curvas del motor estan escritas en el tiempo del guion y se pasan al del video (tiempo.py): asi los cambios de marcha caen con la cancion.
uso: python carros.py carpeta_salida     -> yo.wav, rivales.wav, toolate.wav y un .json de cada uno (cambios de marcha, o el instante en que cada carro pasa mas cerca)"""
import sys,os,json,numpy as np,soundfile as sf
from sonidos import *
from motores import *
from tiempo import Z,vid,gui,FIN,PULSO,P as PA,V as PB
AQ=os.path.dirname(os.path.abspath(__file__));PI=json.load(open(AQ+'/pista.json'));E,BEAT,BAR=Z['E'],Z['BEAT'],Z['BAR'];T=FIN;N=n_(T);tv=np.arange(N)/SR;tg=gui(tv)
EV={k:float(vid(v)) for k,v in E.items()};QV=lambda n:float(vid(Z['G1']+BAR*n));RV=lambda n:float(vid(Z['R0']+BAR*n))      # los mismos momentos en segundos del video
R_=lambda n:Z['R0']+BAR*n
cl=lambda x,a=0.,b=1.:np.clip(x,a,b)
def ss(a,b,x):k=cl((x-a)/(b-a));return k*k*(3-2*k)
# ---------- tomas: cada corte de camara cambia el punto de escucha ----------
def tomas():
    S=[];a=0
    for i in range(1,len(PI)+1):
        if i==len(PI) or PI[i]['s']!=PI[i-1]['s'] or PI[i]['cab']!=PI[i-1]['cab'] or np.linalg.norm(np.subtract(PI[i]['c'],PI[i-1]['c']))>6:
            S.append((a,i,PI[a]['t'],PI[i]['t'] if i<len(PI) else T));a=i
    return S
TOM=tomas()
def curva(k,a,b,t1):
    """distancia, lado (-1..1) y velocidad del carro k por muestra durante la toma"""
    q=[r for r in PI[a:b] if k in r['a']]
    if len(q)<6:return None
    tq=np.array([r['t'] for r in q]);D=np.array([r['a'][k][:3] for r in q])-np.array([r['c'] for r in q]);d=np.linalg.norm(D,axis=1);pn=(D*np.array([r['d'] for r in q])).sum(1)/np.maximum(d,1e-6);v=np.array([r['a'][k][3] for r in q])
    u=np.arange(int((min(tq[-1]+1/60,t1)-tq[0])*SR))/SR+tq[0];su=lambda x,s=.05:np.convolve(np.pad(x,(12,12),'edge'),np.ones(5)/5,'same')[12:-12];return tq[0],np.interp(u,tq,su(d)),np.interp(u,tq,su(pn)),np.interp(u,tq,su(v))
orilla=lambda y,a=.010,b=.012:fade(y,a,b)
# ---------- la caja de cambios que se ve en el volante (equipo.js: marcha) ----------
HI=168.
def caja(v,cae=.70):
    """v m/s -> vueltas/s, carga e instantes de cambio; mismas marchas que la pantalla"""
    k=np.maximum(v,0)*3.6/42;g=np.minimum(np.floor(k)+1,8);fr=np.where(g<8,k-np.floor(k),cl((k-7)*.55));r=HI*np.where(g<8,cae+(1-cae)*fr,.86+.12*fr);r=np.where((g==1),HI*(.42+.58*fr),r)
    i=np.flatnonzero(np.diff(g)!=0)+1;c=np.ones(len(v));C=[]
    for q in i:
        s=int(g[q]-g[q-1]);C.append((q,s))
        if s>0:c[q:q+n_(.032)]*=.05
    return r,c,C
def suave(x,s):
    from scipy.ndimage import uniform_filter1d
    return uniform_filter1d(x,max(1,n_(s)),mode='nearest')
def pinta(dst,t0,t1,val):   # val: arreglo, numero o puntos [(segundo dentro del tramo, valor)]
    i,j=n_(t0),min(n_(t1),N);u=np.arange(j-i)/SR
    dst[i:j]=np.interp(u,*zip(*val)) if isinstance(val,list) else (val[:j-i] if np.ndim(val) else val)
def yo():
    """un solo motor continuo: las curvas de abajo dicen a cuantas vueltas gira y cuanto acelera en cada momento"""
    NG=n_(E['fin'])+2;t=np.arange(NG)/SR;rp=np.full(NG,20.);ca=np.zeros(NG);r=np.random.default_rng(5);C=[]
    vY=np.interp(t,[q['g'] for q in PI],[q['a'].get('YOU',[0,0,0,0])[3] for q in PI])
    def por_caja(a,b,v=None):
        i,j=n_(a),n_(b);x,c,k=caja(vY[i:j] if v is None else v);rp[i:j]=x;ca[i:j]=c;C.extend(((i+q)/SR,s) for q,s in k)
    # parrilla: las mismas revoluciones que marcan las luces del volante
    i,j=0,n_(E['salida']);u=t[i:j];rev=.34+.05*np.interp(u,np.arange(0,2.4,.09),r.uniform(-1,1,27))+.45*np.exp(-((u-1.05)/.13)**2)+.55*ss(1.70,2.12,u);rp[i:j]=22+146*cl(rev);d=np.gradient(suave(rev,.05))*SR;ca[i:j]=cl(.30+.28*d,.12,1)
    i,j=n_(E['salida']),n_(E['lider']);por_caja(E['salida'],E['lider'],42/3.6*(vid(np.arange(i,j)/SR)-PA(0))/PULSO)      # una marcha por pulso de la cancion
    a1,a2=(float(gui(PA(q)))-E['lider'] for q in(6,7));pinta(rp,E['lider'],E['espejo'],[(0,140),(a1,168),(a1+.03,128),(a2,168),(a2+.03,134),(1.55,150)]);pinta(ca,E['lider'],E['espejo'],[(0,1),(a1,1),(a1+.001,.05),(a1+.03,.05),(a1+.04,1),(a2,1),(a2+.001,.05),(a2+.03,.05),(a2+.04,1),(1.55,1)]);C+=[(E['lider']+a1,1),(E['lider']+a2,1)]
    pinta(rp,E['espejo'],E['caida'],[(0,166),(.10,168),(.13,131),(1.55,160),(3.1,164),(4.65,167)]);pinta(ca,E['espejo'],E['caida'],[(0,1),(.10,1),(.101,.05),(.13,.05),(.14,1),(4.65,1)]);C.append((E['espejo']+.10,1))
    # la caida: le falla el motor. tose, se corta, vuelve
    a,b=E['caida'],E['trompo'];i,j=n_(a),n_(b);u=t[i:j]-a;L=j-i;q=np.arange(0,b-a+.1,.045);w=np.interp(u,q,r.uniform(-1,1,len(q)));rp[i:j]=np.interp(u,[0,.5,1.5,1.9,2.6,3.05,3.1,3.6,4.65],[160,157,150,132,146,136,128,122,108])*(1+.035*w*cl(u/1.2));c=np.ones(L)
    for k in range(34):
        q0=.35+4.2*(k+r.uniform(0,1))/34
        if r.random()<.35+.5*q0/4.5:h=int(q0*SR);c[h:h+n_(r.uniform(.025,.075))]*=r.uniform(.02,.25)
    ca[i:j]=c*np.interp(u,[0,1,4.65],[1,.9,.72])
    # el trompo en camara lenta: baja de tono, se ahoga y se apaga
    pinta(rp,E['trompo'],E['ultimo']+.6,[(0,104),(.30,84),(.8,58),(1.6,40),(2.4,26),(2.95,16),(3.22,9),(3.4,4),(3.8,3)]);pinta(ca,E['trompo'],E['ultimo']+.6,[(0,.7),(.4,.55),(2.2,.42),(2.9,.35),(3.25,.12),(3.35,0),(3.8,0)])
    # arranca: acelerones cada semicorchea, los mismos que mueven la camara
    a=E['enciende']+.86;i,j=n_(a),n_(E['arranca']);u=t[i:j]-a;S16=.115;pz=np.floor(u/S16);fr=u/S16-pz;rv=cl(.22+.78*u/(BEAT*1.5)+.10*(np.exp(-fr*2.2)-.4)*(pz>0));rp[i:j]=suave(14+154*rv*ss(.05,.13,u),.012);ca[i:j]=cl(np.where(fr<.62,1.,.80)*ss(.06,.12,u))
    # vuelve el ritmo: patina en el limitador, agarra y sale
    g1,g2=(float(gui(PB(q)))-E['arranca'] for q in(2,2.5))      # agarra y cambia en el pulso
    a=E['arranca'];i,j=n_(a),n_(R_(1));u=t[i:j]-a;rp[i:j]=np.interp(u,[0,.06,.50,.56,g1-.005,g1,g1+.03,g2-.005,g2,g2+.03,1.55],[150,166,168,118,167,167,122,167,167,128,150])*(1+.012*np.sin(TAU*17*u)*(u<.56));ca[i:j]=np.where((u<.50)&((u*21)%1>.72),.12,1.)
    for q in(g1,g2):h=n_(a+q);ca[h:h+n_(.032)]=.05;C.append((a+q,1))
    por_caja(R_(1),R_(2));por_caja(R_(2),R_(3))
    i,j=n_(R_(3)),n_(R_(4));u=t[i:j]-R_(3);f=(u*1.3)%1;rp[i:j]=HI*(.75+.25*f);ca[i:j]=1;h=n_(R_(3)+1/1.3);ca[h:h+n_(.032)]=.05;C.append((R_(3)+1/1.3,1))
    por_caja(R_(4),R_(5));pinta(rp,R_(5),R_(6),[(0,158),(1.55,164)]);pinta(ca,R_(5),R_(6),1.)
    g3=float(gui(PB(17)))-R_(6);pinta(rp,R_(6),R_(8),[(0,132),(g3,167),(g3+.03,143),(1.55,157),(3.1,166)]);pinta(ca,R_(6),R_(8),[(0,1),(g3-.001,1),(g3+.001,.05),(g3+.03,.05),(g3+.04,1),(3.1,1)]);C.append((R_(6)+g3,1))
    # frena: cada reduccion es un golpe de gas
    a=R_(8);i,j=n_(a),n_(R_(9));u=t[i:j]-a;f=((u-.45)*3.2)%1;rp[i:j]=suave(HI*np.where(u<.45,.98,(1-.21*f)*(1-.05*(u-.45))),.010);ca[i:j]=np.where(u<.45,1.,np.where(f<.25,1.,.86))
    for k in range(4):C.append((a+.45+k/3.2,-1))
    # recta final: tres marchas a fondo hasta que todo calla
    a=R_(9);b1,b2=(float(gui(PB(q)))-a for q in(25,26));pinta(rp,a,a+3*BEAT,[(0,112),(b1,167),(b1+.03,126),(b2,168),(b2+.03,136),(1.1625,168)]);pinta(ca,a,a+3*BEAT,[(0,1),(b1,1),(b1+.001,.05),(b1+.03,.05),(b1+.04,1),(b2,1),(b2+.001,.05),(b2+.03,.05),(b2+.04,1),(1.1625,1)]);pinta(ca,a+3*BEAT,E['meta'],0.);C+=[(a+b1,1),(a+b2,1)]
    pinta(rp,E['meta'],R_(11),[(0,96),(.09,92),(.5,62),(1.55,50)]);pinta(ca,E['meta'],R_(11),[(0,1),(.4,.75),(1.55,.4)])
    pinta(rp,R_(11),R_(12)+.5,[(0,74),(.5,70),(1.0,66),(1.55,58),(2.05,40)]);pinta(ca,R_(11),R_(12)+.5,[(0,.34),(1.4,.26),(2.05,.1)])
    rp=np.interp(tg*SR,np.arange(NG),rp);ca=np.interp(tg*SR,np.arange(NG),ca);C=[(float(vid(a)),q) for a,q in C]      # del guion al video
    q=np.arange(0,T+.2,.05);rp*=1+np.interp(tg,[0,2.2,2.3,16,17,48,49.5,64.5,65,68],[.004,.004,.022,.022,.012,.006,.022,.022,.012,.012])*np.interp(tv,q,np.random.default_rng(9).uniform(-1,1,len(q)))      # el piso no es parejo: el motor tiembla
    # Doppler del propio carro cuando la camara esta afuera
    dp=np.ones(N);le=np.zeros(N)-60;pn=np.zeros(N)
    for a,b,t0,t1 in TOM:
        c=curva('YOU',a,b,t1);i=n_(t0);j=min(n_(t1),N)
        if c is None:continue
        _,d,p,_v=c;m=min(len(d),j-i)
        if PI[a]['cab']:le[i:j]=0
        else:
            dv=suave(np.gradient(d)*SR,.05);dp[i:i+m]=1/(1+cl(dv[:m],-70,70)/343*1.25);le[i:i+m]=-2.2-20*np.log10(np.maximum(d[:m],6)/6)*.85;le[i+m:j]=le[i+m-1] if m else 0;pn[i:i+m]=p[:m];pn[i+m:j]=p[m-1]
    y=np.zeros(N)
    for a,b in((0,E['ultimo']+.6),(E['enciende']+.86,E['meta']-BEAT+.004),(E['meta'],R_(12)+.5)):
        i,j=n_(float(vid(a))),n_(float(vid(b)));y[i:j]=orilla(mio(suave(rp*dp,.004)[i:j],suave(ca,.003)[i:j],seed=int(a)+2,viento=np.interp(tg[i:j],[0,2.2,4.5,16.2,17,20,49,51.5,62.25,62.45,63.3,63.6,64.6,64.95,68.5],[.10,.15,1.15,1,.35,.05,.2,1.1,1.1,.45,.45,1.1,1.15,.25,.1])),.012,.05)
    le=suave(le,.012);y*=db(le);mu=filt(y,None,520,2);k=np.interp(tg,[0,7.6,8.2,8.39,8.41,9.94,9.96,11.49,11.51,R_(7)-.01,R_(7)+.01,R_(8)-.01,R_(8)+.01,E['meta']-.01,E['meta']+.05,R_(11)-.01,R_(11),R_(12)+.5],[0,0,.80,.80,.30,.35,.93,.93,0,0,.90,.90,0,0,.45,.72,.60,.75]);y=y*(1-k)+mu*k*1.5
    a=(np.clip(pn,-1,1)*.7+1)*np.pi/4;return y[:,None]*np.stack([np.cos(a),np.sin(a)],1)*1.3,C
PAR=dict(FEAR=(.22,1.16),DOUBT=(.55,1.36),PRESSURE=(.38,.86),OTRO1=(.10,.72),OTRO2=(.66,1.27),OTRO3=(.45,1.02))   # cuando pisa cada uno en la parrilla
TONO=dict(FEAR=.90,DOUBT=.95,PRESSURE=.86,OTRO1=.93,OTRO2=.98,OTRO3=.88)
def rivales():
    """cada rival: el V10 grabado, a la distancia y del lado en que se ve. devuelve la pista y la lista de pases cercanos"""
    y=np.zeros((N,2));L=[]
    for a,b,t0,t1 in TOM:
        for k in TONO:
            c=curva(k,a,b,t1)
            if c is None or c[1].min()>58:continue
            q0,d,p,v=c;u=np.arange(len(d))/SR+q0;le=.42 if EV['trompo']-.01<=q0<EV['ultimo'] else 1.;dm=float(max(2.6,min(d.min(),7)))
            if le<1:fe=395*TONO[k]*le*(1+.05*np.sin(1.7*u+len(k)));lo=np.ones(len(d))
            else:r_,lo,_=caja(np.clip(v,6,95));fe=np.clip(r_*3*TONO[k],150,470);fe=suave(fe,.006)
            pa=t0<EV['salida']-.01
            if pa:   # parrilla: los de atras tambien aceleran en vacio, cada uno a su ritmo, y aguantan arriba hasta que se apagan las luces
                r=np.random.default_rng(sum(map(ord,k)));o=r.uniform(-.10,.14);c1,c2=PAR[k];rev=.24+.03*np.interp(u,np.arange(0,2.5,.09),r.uniform(-1,1,28))+.52*np.exp(-(np.where(u<c1,u-c1,(u-c1)*.55)/.075)**2)+.58*np.exp(-(np.where(u<c2,u-c2,(u-c2)*.55)/.08)**2)+.62*ss(1.50+o,1.95+o,u);fe=3*TONO[k]*(22+146*cl(rev));lo=cl(.10+.30*np.maximum(0,np.gradient(suave(rev,.03))*SR)+.75*ss(1.5+o,1.9+o,u),.08,1)
            i=n_(q0);s=otro(fe,d,p,sum(map(ord,k))+int(q0*3),dm=dm,eco=.16 if le==1 else .5,lento=le,carga=lo,va=0 if pa else 1)*db(-20*np.log10(max(1,dm/3.2))*.8);s=orilla(s)[:N-i];y[i:i+len(s)]+=s
            m=int(np.argmin(d))
            if d[m]<16 and .04<(q0+m/SR-t0) and (q0+m/SR)<t1-.02:L.append(dict(t=round(q0+m/SR,3),k=k,d=round(float(d[m]),1),pan=round(float(p[min(len(p)-1,m+400)]),2),v=round(float(v[m]),0),lento=le))
    return y,L
def toolate():
    y=np.zeros((N,2));L=[]
    for a,b,t0,t1 in TOM:
        c=curva('Z',a,b,t1)
        if c is None:continue
        q0,d,p,v=c;uv=np.arange(len(d))/SR+q0;u=gui(uv);g0=float(gui(t0+1e-6));v=np.clip(v,20,125);g=0.
        if t0>=EV['meta']-.01:v=np.interp(u-E['meta'],[0,.5,1.5],[34,20,4]);g=-3      # le gano: se queda sin fuerza
        elif EV['espejo']-.01<=t0<EV['rival']:v=np.interp(u-g0,[0,1.1,1.55],[72,96,104]);d=np.maximum(d,5.5+18*(1-ss(.5,1.45,u-g0)));g=2     # el espejo lo acerca antes de que llegue
        elif QV(5)-.01<=t0<EV['caida']:v=np.interp(u-Z['G1']-5*BAR,[0,1.55],[84,92]);d=np.maximum(d,4.5);g=-1.5
        elif EV['caida']-.01<=t0<QV(7):v=np.interp(u-E['caida'],[0,.25,1.5],[96,150,170]);d=np.maximum(d-4,3);g=2
        elif RV(7)-.01<=t0<RV(8):v=np.interp(u-R_(7),[0,1.55],[90,96]);d=np.maximum(d,4.5);g=-3
        if t0<EV['meta'] and t1>float(vid(E['meta']-BEAT)):d=np.where(u<E['meta']-BEAT,d,900)      # el silencio antes de la meta
        i=n_(q0);s=orilla(electrico(v,d,p,int(q0),dm=5.))[:N-i]*db(g);y[i:i+len(s)]+=s;m=int(np.argmin(d));L.append(dict(t=round(q0+m/SR,3),k='TOO LATE',d=round(float(d[m]),1),pan=round(float(p[m]),2),v=round(float(v[m]),0),lento=1.))
    return y,L
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    out=sys.argv[1];os.makedirs(out,exist_ok=True);q=sys.argv[2:] or['yo','rivales','toolate'];F=dict(yo=yo,rivales=rivales,toolate=toolate)
    with ProcessPoolExecutor(3) as ex:R1={k:ex.submit(F[k]) for k in q};R1={k:v.result() for k,v in R1.items()}
    for k,(y,L) in R1.items():
        sf.write(f'{out}/{k}.wav',y,SR,subtype='FLOAT');json.dump(L,open(f'{out}/{k}.json','w'));print(k,'pico',round(float(np.abs(y).max()),2),'| dB cada 2 s:',' '.join(f'{int(a)}:{20*np.log10(np.sqrt((y[n_(a):n_(a+2)]**2).mean())+1e-6):.0f}' for a in range(0,int(T)-1,2)))
        if k!='yo':print('\n'.join('   '+str(x) for x in sorted(L,key=lambda x:x['t'])))
        else:print('   cambios de marcha:',' '.join(f'{a:.2f}{"+" if s>0 else "-"}' for a,s in sorted(L)))
