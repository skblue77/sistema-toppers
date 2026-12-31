# voz completa de pipo (doom.mp3), sin quitar palabras: solo se acomodan las pausas para que calce con los 13.7 segundos ya hechos y se abre la pausa del rayo
# python mascara_voz.py doom.wav voz67.wav
import sys,numpy as np,soundfile as sf
a,sr=sf.read(sys.argv[1]);SR=48000;FIN=67.0;y=np.zeros(int(FIN*SR))
P=[(0,2.10,.02),(2.15,4.08,2.27),(4.40,5.12,4.17),(5.60,8.40,5.12),(8.98,11.20,8.19),(11.30,13.70,10.88),(13.76,57.08,13.76),(57.10,60.76,63.10)]
for i,f,t in P:
    x=a[int(i*sr):int(f*sr)].copy();k=int(.012*sr);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);j=int(t*SR);y[j:j+len(x)]+=x
sf.write(sys.argv[2],y,SR);tot=sum(f-i for i,f,_ in P);print('duracion original',len(a)/sr,'usada',round(tot,2))
for (i,f,t),(i2,_,_) in zip(P,P[1:]):
    q=a[int(f*sr):int(i2*sr)];print('se quita',f,i2,'pico',round(float(np.abs(q).max()) if len(q) else 0,5))
