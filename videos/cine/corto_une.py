"""python corto_une.py carpeta ref_color.(mp3|wav) : une los pedazos p2/NN_semilla.wav de un corto. carpeta/une.json = {"toma":{"3":2},"g":[silencio antes de cada pedazo],"fin":silencio final,"tempo":1}.
Deja voz.wav (48 kHz), voz16.wav, cortes.json y palabras.json (reconocimiento, para corto_ritmo.py). Iguala volumen y acerca el color al de ref_color."""
import sys,os,json,glob,subprocess as sp,numpy as np,soundfile as sf,ast
from scipy.signal import welch,firwin2,fftconvolve
D=sys.argv[1];SR=48000;U=json.load(open(D+'/une.json'));te=U.get('tempo',1)
def lee(f,af='anull'):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def rec(x,u=-45,m=.06):
    n=480;e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'));k=np.where(e>10**(u/20)*max(1e-9,e.max())*4)[0];a=max(0,k[0]-int(m*SR));b=min(len(x),k[-1]+int((m+.08)*SR));y=x[a:b].copy();r=int(.012*SR);y[:r]*=np.linspace(0,1,r);y[-r*3:]*=np.linspace(1,0,r*3);return y
def activo(x):
    n=2400;e=np.array([(x[i:i+n]**2).mean() for i in range(0,len(x)-n,n)]);e=e[e>e.max()*.003];return 10*np.log10(e.mean())
def tercio(x,f):p,q=welch(x,SR,nperseg=8192);q=10*np.log10(q+1e-16);return np.array([np.mean(q[(p>=v/2**.25)&(p<=v*2**.25)]) for v in f])
P=[rec(lee(f'{D}/p2/{i:02d}_{U.get("toma",{}).get(str(i),1)}.wav',f'rubberband=tempo={te}:formant=preserved' if te!=1 else 'anull'),m=U.get('m0',.06) if i==0 else .06) for i in range(len(U['g']))]
f=np.array([80,110,160,220,320,450,640,900,1250,1800,2500,3500,5000,7000,9500,11000]);d=tercio(rec(lee(sys.argv[2])),f)-tercio(np.concatenate(P),f);d-=np.mean(d[2:10]);d=np.clip(d,-6,7)
h=firwin2(4097,np.r_[0,f/(SR/2),.55,1],10**(np.r_[d[0],d,d[-1]*0,0]/20));P=[fftconvolve(x,h,'same') for x in P];M=np.mean([activo(x) for x in P]);P=[x*10**((-20-(.6*activo(x)+.4*M))/20) for x in P]
A=[];T=[];t=0
for g,x in zip(U['g'],P):A+=[np.zeros(int(g*SR)),x];t+=g;T.append(round(t,2));t+=len(x)/SR
A.append(np.zeros(int(U['fin']*SR)));t+=U['fin'];sf.write(D+'/sin_comp.wav',np.concatenate(A),SR,subtype='PCM_24')
sp.run(['ffmpeg','-v','error','-y','-i',D+'/sin_comp.wav','-af','acompressor=threshold=-22dB:ratio=2.2:attack=8:release=140:makeup=2dB,alimiter=limit=0.84:level=false','-ar',str(SR),'-c:a','pcm_s24le',D+'/voz.wav']);sp.run(f'ffmpeg -v error -y -i {D}/voz.wav -ac 1 -ar 16000 {D}/voz16.wav',shell=True)
json.dump(T,open(D+'/cortes.json','w'));print('dura',round(t,2),'pedazos en',T,'largos',[round(len(x)/SR,2) for x in P])
o=sp.run(['python3','/home/user/obra/doom3d/tiempos.py',D+'/voz16.wav'],capture_output=True,text=True).stdout.split('\n');w=ast.literal_eval(o[0][o[0].index('[['):]);json.dump(w,open(D+'/palabras.json','w'),ensure_ascii=False);print(' '.join(x for _,x in w));print(o[1])
for i,x in enumerate(P):   # tono de cada pedazo (autocorrelacion)
    y=sp.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','16000','-f','f32le','-'],input=x.astype('float32').tobytes(),capture_output=True).stdout;y=np.frombuffer(y,np.float32);F=[]
    for a in range(0,len(y)-1024,320):
        z=y[a:a+1024]*np.hanning(1024)
        if (z**2).mean()<1e-5:continue
        c=np.fft.irfft(np.abs(np.fft.rfft(z,4096))**2);c=c/c[0];k=40+int(np.argmax(c[40:230]))
        if c[k]>.45:F.append(16000/k)
    print(i,'tono',np.percentile(F,[10,50,90]).round())
