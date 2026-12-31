"""python cofres_suena.py voz.wav musica.wav salida.wav [sin] : voz + pocos sonidos + la cancion (entra suave en 21.3 y sube al final)"""
import sys,os
A0='/home/user/sistema-toppers/videos/sabias-que/audio';sys.path.insert(0,A0);AR=sys.argv[:];sys.argv=['cofres_suena.py','x','x']
exec(open(A0+'/efectos.py').read().replace("__file__","'"+A0+"/efectos.py'").replace("FIN=30. if CORTO else 45.667","FIN=47.6"))
V=.25;v=lambda s:s+V
def cofre_abre(t,g=-15,k=1.,nombre=''):   # broche, madera y un soplo de aire
    A(modal(np.array([820,1490,2630])*k,[.03,.018,.01],[1,.6,.3],.16,.6,int(t*7)),t,g,0,small=-15,name=nombre);A(sub(.24,170*k,80,.02,.06,1.6,.3),t+.02,g-3);aire(t+.22,.4,g-9,300,1500,0,int(t),'',.4)
def luzitas(t,n,paso,g,base=76,sube=1):
    for i in range(n):camp(t+i*paso,base+sube*[0,2,4,7,9][i%5],g-i*.8,(-1)**i*.35,.35)
# 1 la pared
A(sub(1.6,70,44,.1,.6,1.8,.3),0.02,-15,name='grave de entrada');A(brillo(1.6,[(0,4),(.8,10),(1.6,3)],3),.7,-24,name='brilla el cofre dorado')
# 2 la tienda
camp(v(4.96),83,-15,0,.9,'moneda');luzitas(v(5.35),4,.32,-23)
# 3 los cofres
for i,(t,k) in enumerate(((8.66,1.),(9.98,.94),(11.08,.88))):cofre_abre(v(t),-13-i,k,f'cofre {i+1}')
# 4 latidos
for t in(13.3,14.1,14.9):golpe(v(t),-15,-14,'latido',72)
# 5 calendario y moneda que se deshace
A(pagina(4),v(17.5),-12,small=-14,name='se arranca la hoja');A(brillo(1.3,[(0,16),(1.3,2)],8),v(17.6),-23,name='la moneda se vuelve polvo')
# 6 no te toco
golpe(v(19.12),-12,-11,'golpe suave',88)
# 7 telefono
aire(v(21.6),.5,-20,400,2200,0,3,'el cofre se vuelve telefono')
# 8 mensajes
for t,k in((23.46,1.),(24.98,1.12),(26.28,1.26)):pop(v(t)+.08,-13,k,'mensaje')
# 9 la mano
A(filt(np.random.default_rng(6).standard_normal(n_(1.5)),120,620)*env(1.5,[(0,0),(.2,1),(1.2,.8),(1.5,0)]),v(27.75),-27,.4,name='arrastra el cofre');cofre_abre(v(30.2),-15,1.06,'otro cofre');pop(v(30.75),-15,1.4,'hola')
# 11 adentro
aire(v(34.05),.9,-17,180,900,0,9,'entra al cofre',.5);A(sub(2.6,58,40,.4,1.2,1.6,.3),v(34.2),-17,name='vacio')
# 12 etiqueta
pop(v(38.85),-13,1.1,'arroba')
# 13 cierra
cofre_abre(v(41.86),-9,.72,'cierra el ultimo cofre');A(sub(.7,120,46,.05,.2,2.,.4),v(41.88),-10)
for i in range(4):tic(v(42.05)+i*.22,-21,1-.1*i)
aire(v(43.5),1.1,-19,300,2600,0,5,'amanece',.85)
N=M.N;t=np.arange(N)/SR
def lee(f,des=0.):
    x,sr=sf.read(f,always_2d=True);from math import gcd;g=gcd(sr,SR);x=resample_poly(x,SR//g,sr//g,axis=0) if sr!=SR else x;x=np.repeat(x,2,1) if x.shape[1]==1 else x;k=n_(abs(des));x=np.vstack([np.zeros((k,2)),x]) if des>0 else x[k:] if des<0 else x;return np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N]
voz=filt(lee(AR[1],V),70);voz=voz/np.abs(voz).max()*.86;mus=lee(AR[2],41.1-33.3);mus/=np.sqrt((mus[n_(41.5):n_(46)]**2).mean())/.13;fx=filt(M.out(),35)
from scipy.ndimage import maximum_filter1d,uniform_filter1d
e=np.sqrt(media((voz**2).mean(1),.05));h=np.clip(e/.03,0,1);q=uniform_filter1d(maximum_filter1d(h[::441],31),21);h=np.interp(np.arange(N),np.arange(len(q))*441,q)
mus*=db(np.interp(t,[0,21.0,22.2,33,40.4,41.3,46.3,47.55],[-90,-60,-10,-8.5,-7,0,0,-60]))[:,None]*db(-3.5*h)[:,None];fx*=db(-4.5*h)[:,None]
hu=(.5*h)[:,None];mus-=filt(mus,900,5500)*hu;fx-=filt(fx,900,5500)*hu*.6
y=voz+fx+(0 if len(AR)>4 else mus);y*=float(os.environ.get('GAN','1'));k=n_(.35);y[-k:]*=np.linspace(1,0,k)[:,None];sf.write(AR[3],limitar(y),SR,subtype='PCM_24');print(len(M.log),'sonidos con nombre');[print(f'{a:6.2f} {n}') for a,n,_ in sorted(M.log)]
