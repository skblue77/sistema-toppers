"""Recorta la cancion para WHY NOT NOW?  uso: python montar_musica.py cancion.wav salida.wav (44.1 kHz)"""
import sys,numpy as np,soundfile as sf
x,sr=sf.read(sys.argv[1]);T=47.0;out=np.zeros((int(T*sr),2))
def put(a,b,at,fi=.01,fo=.01):
    s=x[int(a*sr):int(b*sr)].copy();n,k=int(fi*sr),int(fo*sr)
    s[:n]*=np.linspace(0,1,n)[:,None];s[-k:]*=np.cos(np.linspace(0,np.pi/2,k))[:,None]
    i=int(at*sr);s=s[:len(out)-i];out[i:i+len(s)]+=s
# (desde, hasta) en la cancion -> segundo del video
put(3.76,20.30,0.00,.02,1.2)     # lucha 0-5.85 y tono suspendido 5.85-16.5
put(20.95,44.06,23.89,.01,2.6)   # golpe en 24.0; micro-silencios en 33.06 y 42.42
sf.write(sys.argv[2],out,sr)
