"""python arma_serie.py video : coloca las frases, saca el tiempo de cada palabra y escribe mus/<video>/voz.wav y motor/voz_<video>.js
La cancion (musica.wav) es la misma de LA POLILLA: AMOR cae en 34.93 en todos."""
import soundfile as sf,numpy as np,subprocess,json,sys,re,unicodedata,difflib,os,sherpa_onnx as so
from scipy.signal import resample_poly
from guiones import G
SR=48000;FIN=45.667;N=int(FIN*SR);FINVOZ=33.06
# silencio despues de cada frase, en partes: el tiempo que sobra se reparte segun este peso
PESO={'paloma':dict(a=1.3,b=.8,c=1,d=1,l=1.2,e=1.2,f=1.1,g=1.1,m=1.5,h=1.1,i=1,n=1.2,j=1),
'hormigas':dict(a=1.3,b=1,c=1,d=.9,e=1,o=1.1,f=1.5,g=1.2,h=1,p=1.3,i=1.1),
'pez':dict(a=1.2,b=.9,q=1.1,r=.8,x=1.1,c=1.1,d=1,e=1.1,f=1,z=1.5,g=1.1,h=1.1,s=1.1,i=1.7),
'nido':dict(a=1.2,b=.8,t=1.3,c=1.1,d=1,e=1.1,f=.8,u=1.1,g=1.7,h=1,v=1.2,w=1.5),
'recuerdo':dict(a=1.2,b=.9,c=1,d=.9,e=1.2,f=1.5,g=1,h=1,i=1.5,j=1.3),
'luna':dict(a=1.2,b=.8,c=1,d=1.2,e=.9,f=1,g=1.1,l=1.7,h=1.2,i=1.2,j=1.2),
'planta':dict(a=1.2,b=1,c=1.1,d=1.2,e=1,f=1.1,g=1.1,h=1.1,l=1.6,i=1,j=1.1),
'rana':dict(a=1.2,b=1.1,c=.9,d=1.1,e=.9,f=1.7,g=1,h=1.1,i=1,l=1.5,j=1),
'corazon':dict(a=1.2,b=1,c=.9,d=1.1,e=1.1,f=1.2,g=1.3,h=1.1,i=1.7,j=1.2)}
n1=lambda s:re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
vid=sys.argv[1];d='sherpa-onnx-nemo-fast-conformer-ctc-es-1424/';r=so.OfflineRecognizer.from_nemo_ctc(model=d+'model.onnx',tokens=d+'tokens.txt',num_threads=2)
os.makedirs('mus/'+vid,exist_ok=True);dur={k:sf.info(f'voces/{vid}/{k}.wav').duration for k,*_ in G[vid]};P=PESO[vid];lib=FINVOZ-.2-sum(dur.values());u=lib/sum(P.values());t=.2;V=np.zeros(N);SUB=[];FR={};print(vid,'silencio medio',round(lib/len(P),2))
for k,tx,su in G[vid]:
    q=f'mus/{vid}/q.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',f'voces/{vid}/{k}.wav','-af','rubberband=pitch=0.945:tempo=1:pitchq=quality,aresample=48000',q],check=True)
    y,_=sf.read(q);y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.1;t=round(t,2);a=int(t*SR);V[a:a+len(y)]+=y[:N-a]
    s=r.create_stream();s.accept_waveform(16000,np.r_[np.zeros(3200),resample_poly(y,1,3)*2,np.zeros(4800)].astype('float32'));r.decode_stream(s);w=[]
    for z,x in zip(s.result.tokens,s.result.timestamps):
        if z.startswith(('▁',' ')) or not w:w.append([z.strip('▁ '),x-.2])
        else:w[-1][0]+=z
    ch=[c.replace('*','').split() for c in su.split('|')];W=[n1(z) for c in ch for z in c];R=[n1(z[0]) for z in w];T=[None]*len(W)      # palabra del subtitulo -> palabra oida
    for i,j,m in difflib.SequenceMatcher(None,W,R).get_matching_blocks():
        for h in range(m):T[i+h]=w[j+h][1]
    fin=dur[k];x=[0]
    for z in W:x.append(x[-1]+len(z)+1.2)
    kn=[(x[i],T[i]) for i in range(len(W)) if T[i] is not None];kn=[(0,0)]+[z for z in kn if z[0]>0]+[(x[-1],fin)];T=[float(np.interp(x[i],*zip(*kn))) for i in range(len(W))]
    i=0
    for c,tt in zip(ch,su.split('|')):SUB.append([round(t+max(0,T[i]-.05),2),tt]);i+=len(c)
    FR[k]=[t,round(t+fin,2)];print(k,FR[k],' '.join(f'{a}@{t+b:.2f}' for a,b in zip([z for c in ch for z in c],T)),'' if [n1(z) for z in R]==W else '  oido: '+s.result.text);t+=fin+P.get(k,0)*u
fr=sorted(v for v in FR.values())
for i,s_ in enumerate(SUB):
    nx=SUB[i+1][0] if i+1<len(SUB) else 33.3;f=next(b for a,b in fr if a-.01<=s_[0]<=b+.3);s_.insert(1,round(min(nx,max(f+.32,s_[0]+.5)),2))
sf.write(f'mus/{vid}/voz_seca.wav',V,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i',f'mus/{vid}/voz_seca.wav','-af','highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=420:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1:g=3,highshelf=f=8000:g=3.5,deesser=i=0.35,acompressor=threshold=-24dB:ratio=3.2:attack=6:release=120:makeup=4','-c:a','pcm_f32le',f'mus/{vid}/voz.wav'],check=True)
open(os.path.dirname(os.path.abspath(__file__))+f'/../motor/voz_{vid}.js','w').write('// lo escribe audio/arma_serie.py\nconst SUB='+json.dumps(SUB,ensure_ascii=False)+'.map(([a,b,txt])=>({a,b,txt}));\nconst FR='+json.dumps(FR)+';\n')
