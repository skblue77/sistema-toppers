"""Sonido del final propio (visor y rayo) para la version sin cancion: 33.3 a 45.667 s, todo sintetizado.
python final_efectos.py salida.wav            hace la pista del final (dura lo que el video; antes de 33.3 va en silencio)"""
import sys,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;DUR=45.667;N=int(SR*DUR);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(7)
db=lambda x:10**(x/20)
def pon(x,t,g=0,p=0):
    i=int(t*SR);x=x[:max(0,N-i)]*db(g);L[i:i+len(x)]+=x*np.sqrt((1-p)/2);R[i:i+len(x)]+=x*np.sqrt((1+p)/2)
eje=lambda d:np.arange(int(d*SR))/SR
filt=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'bandpass',fs=SR,output='sos'),x)
env=lambda t,a,d:np.minimum(t/a,1)*np.exp(-np.maximum(t-a,0)/d)
def rampa(t,p):return np.interp(t,[q[0] for q in p],[q[1] for q in p])
def clic(k=1.):   # broche del visor
    t=eje(.16);return (np.sin(2*np.pi*2100*k*t)*np.exp(-t/.012)+.7*np.sin(2*np.pi*3400*k*t)*np.exp(-t/.008)+.8*filt(rng.normal(size=len(t)),900,6000)*np.exp(-t/.010))*.5
def soplo(d,f0,f1,pico=.5):
    t=eje(d);x=rng.normal(size=len(t));o=np.zeros(len(t));B=1024
    for i in range(0,len(t),B):
        f=f0*(f1/f0)**(i/len(t));o[i:i+B]=0
    n=8;w=np.linspace(0,1,len(t))
    for j in range(n):
        f=f0*(f1/f0)**(j/(n-1));o+=filt(x,f*.75,min(f*1.35,20000))*np.exp(-((w-j/(n-1))*n*.7)**2)
    return o*np.interp(w,[0,pico,1],[0,1,0])
def rayo(t0,t1,f,g,p=0):   # zumbido grueso del rayo, con temblor
    t=eje(t1-t0);v=1+.006*np.sin(2*np.pi*7.3*t)+.004*np.sin(2*np.pi*23*t);ph=2*np.pi*np.cumsum(f*v)/SR;x=sum(np.sin(k*ph+k)/k**.9 for k in range(1,9));x=np.tanh(x*.8)
    r=filt(rng.normal(size=len(t)),1200,5200)*(.45+.35*np.sin(2*np.pi*31*t)**2);y=(.55*x+.5*r+.5*np.sin(2*np.pi*np.cumsum(f*.5*v)/SR))*np.minimum(t/.05,1)*np.minimum((t1-t0-t)/.10,1);pon(y,t0,g,p)
def golpe(t0,g):
    t=eje(1.3);f=38+110*np.exp(-t/.07);pon(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.34)+.35*filt(rng.normal(size=len(t)),80,900)*np.exp(-t/.16),t0,g)
def latido(t0,g):
    for d,k in((0,1),(.17,.7)):
        t=eje(.3);pon(k*np.sin(2*np.pi*np.cumsum(48+50*np.exp(-t/.03))/SR)*np.exp(-t/.08),t0+d,g)
# el visor vibra a oscuras, se lo quita, se cargan los ojos
t=eje(.95);pon(np.sin(2*np.pi*92*t+.6*np.sin(2*np.pi*5*t))*np.minimum(t/.25,1)*np.minimum((.95-t)/.2,1),33.35,-30)
pon(clic(1.0),34.13,-13);pon(soplo(.34,700,3200),34.15,-16,-.3)
t=eje(.52);f=160*(900/160)**(t/.52)**1;pon((np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR))*(t/.52)**2,34.40,-19);pon(soplo(.5,400,6000,.95),34.40,-17)
# rayo: un tono por plano, con golpe en cada corte
for a,b,f,g in((34.9,37.07,62,-19),(37.07,39.07,70,-21.5),(39.07,41.07,55,-24),(41.07,42.67,66,-21),(42.67,44.45,74,-20)):rayo(a,b,f,g)
for a,g in((35.73,-15),(37.07,-15),(39.87,-11),(41.07,-14),(42.67,-13)):golpe(a,g);pon(soplo(.45,3800,500,.12),a,-19)
pon(soplo(1.2,350,2600,.7),37.2,-21,.3)
for k in(41.62,42.16,42.95,43.40,43.86):latido(k,-10)
for i,h in enumerate((523.25,659.25,783.99,1046.5)):   # el corazon se enciende
    t=eje(1.4);pon(np.sin(2*np.pi*h*t)*env(t,.012,.36)+.25*np.sin(4*np.pi*h*t)*env(t,.01,.2),42.05+i*.07,-25,(-.4,-.1,.2,.4)[i])
# se apaga, cae el visor y brilla
t=eje(.6);f=74*np.exp(-t/.35);pon(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.2),44.45,-16);pon(soplo(.3,2600,700),44.55,-20);pon(clic(.85),44.66,-12);pon(clic(1.1),44.86,-19)
for h,g in((2093,-23),(3136,-27),(4186,-31)):
    t=eje(.9);pon(np.sin(2*np.pi*h*t)*env(t,.004,.22),45.0,g,.25)
x=np.stack([L,R],1);x[int(45.35*SR):]*=np.linspace(1,0,N-int(45.35*SR))[:,None];x=np.tanh(x*1.05)
wavfile.write(sys.argv[1],SR,(x*32767).astype(np.int16));print('pico',round(20*np.log10(abs(x).max()),1))
