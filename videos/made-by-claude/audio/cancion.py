# Alarga la cancion 32 pulsos sin que se note: la frase fuerte se repite cada 16 pulsos, asi que se vuelve a pasar por ella.
# uso: python3 cancion.py entrada.wav salida.wav onda.json
import sys,json,numpy as np,soundfile as sf
ent,sal,onda=sys.argv[1:4];x,sr=sf.read(ent,always_2d=True);P=2/3;T0=.02
b=lambda n:int(round((T0+P*n)*sr))
def corte(a,c):  # busca el empalme exacto por parecido (+-12 ms) entre lo que sigue y lo que entra
    w=int(.06*sr);r=x[a-w:a+w].mean(1);m=int(.012*sr);best=(-9,0)
    for d in range(-m,m+1,2):
        q=x[c+d-w:c+d+w].mean(1);k=float(r@q/np.sqrt((r@r)*(q@q)+1e-12));best=max(best,(k,d))
    return best
# original 0..44 | original 28..44 | original 28..fin
f=int(.018*sr);out=x[:b(44)+f].copy();info=[]
for ini,fin in((28,44),(28,None)):
    k,d=corte(b(44),b(28));s=b(28)+d;seg=x[s-f:(b(fin)+d+f if fin else len(x))];g=np.linspace(0,np.pi/2,2*f)[:,None]
    out[-2*f:]=out[-2*f:]*np.cos(g)+seg[:2*f]*np.sin(g) if k<.6 else out[-2*f:]*(1-np.linspace(0,1,2*f)[:,None])+seg[:2*f]*np.linspace(0,1,2*f)[:,None]
    out=np.vstack([out,seg[2*f:]]);info.append((round(k,3),round(d/sr*1000,2)))
sf.write(sal,out,sr);print('largo',round(len(out)/sr,3),'empalmes (parecido, ms)',info)
n=int(len(out)/sr*150);h=len(out)/n;m=np.abs(out).max(1);json.dump([round(float(m[int(i*h):int((i+1)*h)].max()),3) for i in range(n)],open(onda,'w'))
