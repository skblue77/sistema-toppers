"""Voz por frases + cancion alargada. Escribe voz.wav, musica.wav (48 kHz, 45.667 s) y palabras.json"""
import soundfile as sf,numpy as np,subprocess,json,sherpa_onnx as so
from scipy.signal import resample_poly
SR=48000;FIN=45.667;N=int(FIN*SR)
# --- musica: saltos (desde, hacia)
subprocess.run('ffmpeg -v error -y -i v1 -vn -ac 2 -ar 48000 -c:a pcm_f32le po/mus/orig.wav',shell=True,check=True)
x,_=sf.read('po/mus/orig.wav');c=int(.045*SR);seg=[(0,4.31),(.71,9.33),(2.145,9.33),(2.145,45.6)];o=None
for a,b in seg:
    s=x[max(0,int(a*SR)-c//2):int(b*SR)+c//2]
    if o is None:o=s
    else:w=np.sqrt(np.linspace(0,1,c))[:,None];o=np.vstack([o[:-c],o[-c:]*w[::-1]+s[:c]*w,s[c:]])
sal=sum(b2-a1 for (_,b2),(a1,_) in zip(seg,seg[1:]));AMOR=16.89+sal;print('AMOR en',round(AMOR,3));sf.write('po/mus/musica.wav',o[:N],SR,subtype='FLOAT')
# --- voz
IN=dict(a=.2,b=2.5,c=5.3,d=7.2,e=11.1,f=15.75,g=17.35,h=18.8,i=21.45,j=23.95,k=25.55,l=27.15,m=28.95,n=31.25)
d='sherpa-onnx-nemo-fast-conformer-ctc-es-1424/'
r=so.OfflineRecognizer.from_nemo_ctc(model=d+'model.onnx',tokens=d+'tokens.txt',num_threads=3)
V=np.zeros(N);W=[]
for k,t0 in IN.items():
    f=f'po/s_{k}.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af','rubberband=pitch=0.945:tempo=1:pitchq=quality,aresample=48000','po/q.wav'],check=True)
    y,_=sf.read('po/q.wav');y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.1;a=int(t0*SR);V[a:a+len(y)]+=y
    s=r.create_stream();s.accept_waveform(16000,np.r_[np.zeros(3200),resample_poly(y,1,3)*2,np.zeros(4800)].astype('float32'));r.decode_stream(s);j=json.loads(str(s.result)) if str(s.result).startswith('{') else None
    tk,ts=s.result.tokens,s.result.timestamps;w=[]
    for q,z in zip(tk,ts):
        if q.startswith(('▁',' ')) or not w:w.append([q.strip('▁ '),round(t0+z-.2,2)])
        else:w[-1][0]+=q
    W.append(dict(k=k,ini=t0,fin=round(t0+len(y)/SR,2),pal=w));print(k,t0,round(t0+len(y)/SR,2),w)
sf.write('po/mus/voz_seca.wav',V,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i','po/mus/voz_seca.wav','-af','highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=420:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1:g=3,highshelf=f=8000:g=3.5,deesser=i=0.35,acompressor=threshold=-24dB:ratio=3.2:attack=6:release=120:makeup=4','-c:a','pcm_f32le','po/mus/voz.wav'],check=True)
json.dump(dict(AMOR=AMOR,frases=W),open('po/palabras.json','w'),ensure_ascii=False,indent=0)
