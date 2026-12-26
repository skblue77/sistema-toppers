"""python musica_serie.py orig.wav salida.wav : alarga la cancion SIN volver a la introduccion.
Repite la frase de 8 tiempos desde donde ya paso el arranque y, en la subida, dos veces 2 tiempos. El final (AMOR) queda donde estaba, a menos de medio cuadro.
Con un tercer argumento «corto» repite la frase una sola vez: AMOR cae en 24.15 s, para los videos de 30 s."""
import soundfile as sf,numpy as np,sys
CORTO=sys.argv[3:]==['corto'];x,SR=sf.read(sys.argv[1]);N=int((30 if CORTO else 45.667)*SR);m=x.mean(1);TOTAL=int(round((3.6+7.185*2)*SR));c=int(.045*SR);w=int(.12*SR)
def parecido(d,h):   # d: de donde salta, h: a donde (muestras)
    a,b=m[d-w:d+w],m[h-w:h+w];return float(a@b/np.sqrt((a@a)*(b@b)))
def busca(t0,t1,lag,r=.03):
    best=(-9,)
    for h in range(int(t0*SR),int(t1*SR),int(.02*SR)):
        a=m[h-w:h+w][::4]
        for L in range(int((lag-r)*SR),int((lag+r)*SR),24):
            b=m[h+L-w:h+L+w][::4];q=float(a@b/np.sqrt((a@a)*(b@b)))
            if q>best[0]:best=(q,h,L)
    return best
J=[busca(2.6,3.9,7.186)] if CORTO else [busca(2.6,3.9,7.186),busca(2.6,3.9,7.186),busca(13.6,14.6,1.797),busca(13.6,14.6,1.797)]
if not CORTO:J[1]=max((busca(2.0,2.6,7.186),busca(3.2,3.9,7.186)),key=lambda z:z[0])
falta=(int(7.186*SR) if CORTO else TOTAL)-sum(j[2] for j in J)
print([(round(q,2),'salta a',round(h/SR,2),'atras',round(L/SR,4)) for q,h,L in J],'falta ms',round(falta/SR*1000,1))
seg=[];a=0   # si falta medio cuadro no se fuerza: el empalme limpio importa mas
for _,h,L in J:seg.append((a,h+L));a=h
seg.append((a,len(x)));o=None
for a,b in seg:
    s=x[max(0,a-c//2):b+c//2]
    if o is None:o=s
    else:k=np.linspace(0,1,c)[:,None];o=np.vstack([o[:-c],o[-c:]*np.sqrt(1-k)+s[:c]*np.sqrt(k),s[c:]])
o=o[:N].copy();o=np.pad(o,((0,N-len(o)),(0,0)));sf.write(sys.argv[2],o,SR,subtype='FLOAT')
t=0
for a,b in seg:print(f'{t:6.2f}  <- cancion {a/SR:.2f} a {b/SR:.2f}');t+=(b-a)/SR
