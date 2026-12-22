"""Monta la cancion para la V2 de WHY NOT NOW?  uso: python montar_musica.py cancion.wav salida.wav (44.1 kHz)
Lee tiempos.json (node ../motor/tiempos.mjs > tiempos.json), asi la musica cae en los mismos numeros que la animacion."""
import sys,os,json,numpy as np,soundfile as sf
Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tiempos.json')));B=Z['BEAT'];E=Z['E'];Q0=Z['Q0'];Q=lambda n:Q0+B*n
G=lambda n:21.33+B*n            # pulso n dentro de la cancion
x,sr=sf.read(sys.argv[1]);N=int(round(E['fin']*sr));out=np.zeros((N,2))
def put(a,b,at,fi=.01,fo=.01):
    s=x[int(round(a*sr)):int(round(b*sr))].copy();n,k=int(fi*sr),int(fo*sr)
    s[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None];s[-k:]*=np.cos(np.linspace(0,np.pi/2,k))[:,None]
    i=int(round(at*sr));s=s[:N-i];out[i:i+len(s)]+=s
C=.012  # cruce de 12 ms que termina justo antes del golpe
put(2.589,21.0,0.0,.02,.6)                                   # la subida y la caida; despues queda el tono suspendido, que se apaga solo
put(21.06,G(24)-.004,E['carrera'],.01,C)                     # VUELVE: Q0 = primer paso en la calle
put(G(28)-.004-C,G(56)-.004,Q(24)-.004-C,C,C)                # salta un compas: el manotazo cae en Q24 y el micro-silencio en Q27-28 (la mano lo sostiene)
put(G(60)-.004-C,min(len(x)/sr,60.),Q(52)-.004-C,C,.25)      # salta otro compas: el golpe final de la cancion cae en Q56 con START NOW
sf.write(sys.argv[2],out,sr,subtype='PCM_24');print('musica',round(N/sr,3),'s  golpe final',round(Q(56),3))
