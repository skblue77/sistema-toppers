"""Monta la cancion para WHY NOT NOW? V2.  uso: python montar_musica.py cancion.wav salida.wav   (44.1 kHz)
Lee tiempos.json (node ../motor/tiempos.mjs > tiempos.json): la musica cae en los mismos numeros que la animacion."""
import sys,os,json,numpy as np,soundfile as sf,soxr
Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tiempos.json')));B=Z['BEAT'];E=Z['E'];X=Z['X'];Q0=Z['Q0'];Q=lambda n:Q0+B*n
PS=.585135;GS=21.321                 # pulso real de la cancion (medido) y golpe donde vuelve el ritmo
x,sr=sf.read(sys.argv[1]);k=B/PS;x=soxr.resample(x,sr,sr*k,'VHQ')   # 0.06 % mas lenta (un centesimo de semitono): cada golpe cae justo en su cuadro
G=lambda n:GS*k+B*n                  # pulso n dentro de la cancion
N=int(round(E['fin']*sr));out=np.zeros((N,2))
def put(a,b,at,fi=.01,fo=.01):
    s=x[int(round(a*sr)):int(round(b*sr))].copy();n,m=int(fi*sr),int(fo*sr)
    s[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None];s[-m:]*=np.cos(np.linspace(0,np.pi/2,m))[:,None]
    i=int(round(at*sr));s=s[:N-i];out[i:i+len(s)]+=s
C=.012                               # cruce de 12 ms que termina justo antes del golpe
put(2.589*k,21.0*k,0.0,.02,.6)                               # subida y caida; despues queda el tono suspendido, que se apaga solo
put(G(0)-(Q0-E['carrera']),G(24)-.004,E['carrera'],.01,C)    # VUELVE: Q0 = primer paso en la calle
put(G(28)-.004-C,G(56)-.004,Q(24)-.004-C,C,C)                # salta un compas: manotazo en Q24, micro-silencio en Q27-28 (la mano lo sostiene)
put(G(60)-.004-C,min(len(x)/sr,60.*k),Q(52)-.004-C,C,.25)    # salta otro compas: el golpe final de la cancion cae en Q56 con START NOW
def colchon(a,b,dur,seed=5,win=.34):
    """la armonia de la propia cancion estirada (paulstretch): una nube suave, sin golpes, en su mismo tono"""
    import librosa
    s=x[int(a*sr):int(b*sr)];h=np.stack([librosa.effects.harmonic(s[:,c],margin=4.) for c in(0,1)],1);n=int(win*sr)//2*2;w=(1-np.linspace(-1,1,n)**2)**1.25;r=np.random.default_rng(seed)
    y=np.zeros((int(dur*sr)+2*n,2));hop=n//2;m=(len(y)-n)//hop;stp=(len(h)-n)/max(1,m)
    for i in range(m):
        j=int(i*stp);f=np.fft.rfft(h[j:j+n]*w[:,None],axis=0);ph=r.uniform(0,2*np.pi,f.shape);q=np.fft.irfft(np.abs(f)*np.exp(1j*ph),axis=0)*w[:,None];y[i*hop:i*hop+n]+=q
    return y[n//2:n//2+int(dur*sr)]
def luz():
    """debajo de la mano de luz: VI -> III -> V de la cancion (La, Mi, Sol#), que se resuelven cuando vuelve el ritmo"""
    from scipy.signal import butter,sosfilt
    y=np.zeros((N,2));H=X['hijo'];P=X['porque'];L=E['luz']
    for a,b,t0,t1,fi,fo,g in((G(8),G(12)-.05,L-.15,H+.55,2.4,1.1,1.),(G(4),G(8)-.05,H-.55,P+.45,1.1,.9,1.15),(G(12),G(14)-.05,P-.45,E['cordones']+.35,.9,.55,1.1)):
        d=t1-t0;c=colchon(a,b,d);c/=np.sqrt((c**2).mean())+1e-9;t=np.arange(len(c))/sr;c*=(np.sin(np.pi/2*np.clip(t/fi,0,1))*np.sin(np.pi/2*np.clip((d-t)/fo,0,1)))[:,None]*g;i=int(t0*sr);y[i:i+len(c)]+=c
    y=sosfilt(butter(2,170,'hp',fs=sr,output='sos'),y,axis=0);t=np.arange(N)/sr
    lo=sosfilt(butter(2,520,'lp',fs=sr,output='sos'),y,axis=0);md=sosfilt(butter(2,2600,'lp',fs=sr,output='sos'),y,axis=0)
    ab=np.interp(t,[L,X['toque']-.5,X['toque']+.3,H,P,E['cordones']],[0,.35,.8,1,1.1,1.3])[:,None]   # se abre como la luz
    y=lo*(1-np.clip(ab,0,1))+md*np.clip(ab,0,1)+(y-md)*np.clip(ab-.7,0,1)*.6
    from scipy.ndimage import uniform_filter1d
    e=np.sqrt(uniform_filter1d(uniform_filter1d((y**2).mean(1),int(.8*sr)),int(.5*sr)));y=y/np.maximum(e,.02*e.max())[:,None]   # nivel parejo: el bajo que lo pega todo, sin huecos entre acorde y acorde
    lv=np.interp(t,[L-.1,L+1.0,X['toque']-.2,X['toque']+.5,H,P,P+.6,E['cordones']-.25,E['cordones']+.33],[0,.006,.014,.024,.036,.034,.044,.040,0]);return y*lv[:,None]
g=np.interp(np.arange(N)/sr,[0,6.4,8.2,15.,18.,21.],[0,0,3.6,3.6,2.,2.]);out*=np.where(np.arange(N)/sr<21.4,10**(g/20),1)[:,None]   # en el cuarto y el pasillo la cancion viene muy baja: +3.6 dB para que no desaparezca en el celular
out+=luz()
sf.write(sys.argv[2],out,sr,subtype='PCM_24');print('musica',round(N/sr,3),'s  golpe final',round(Q(56),3))
