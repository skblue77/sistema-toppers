"""Menos efectos: un sonido por escena y casi sin repetir (pipo se quejo de demasiados efectos, 28 dic 2026).
Se importa despues de tanda22. Los adornos sin nombre no suenan y los que tienen nombre van contados."""
import tanda22 as _t
def poco(f,tope,baja=0):
    """deja sonar solo las llamadas con nombre, hasta `tope` veces y `baja` dB mas suaves"""
    n=[0]
    def g(*a,**k):
        if not any(isinstance(x,str) and x for x in [*a,*k.values()]) or n[0]>=tope:return
        n[0]+=1;return f(*a,**k)
    return g
def _alterno(f,baja):
    n=[0]
    def g(t,p=0,s=0,g_=-21,*a,**k):
        n[0]+=1
        if n[0]%2:return f(t,p,s,g_-baja,*a,**k)
    return g
corte=_alterno(_t.corte,2)          # el paso de escena, uno si y uno no
for _n,_k in dict(pio=1,brilla=1,pop=3,toque=1,loza=2,madera=2,monedita=2,lat=1,tictac=1,golpe=4,mal=2,triste=1,tono=1,jiji=1,hoja=1,pip=1,cuerda=1,lapiz=1,metal19=1,roce=2,crece=1,notif=1,crac13=1,sube=1,aplasta21=1).items():
    if hasattr(_t,_n):globals()[_n]=poco(getattr(_t,_n),_k)
del _n,_k
