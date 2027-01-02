"""elige.py carpeta... : compara las dos tomas de cada frase: lo que oye el transcriptor contra el guion, duracion y tono. Escribe carpeta/eleccion.json y propone la mejor"""
import sys,json,re,difflib,unicodedata,numpy as np,soundfile as sf,os
from faster_whisper import WhisperModel
E='/home/user/obra/ene/'
def lim(s):
    s=unicodedata.normalize('NFD',s.lower());s=''.join(x for x in s if not unicodedata.combining(x));return re.findall(r'[a-z0-9]+',s)
NU={'1':'uno','2':'dos','3':'tres','4':'cuatro','5':'cinco','6':'seis','7':'siete','8':'ocho','10':'diez','12':'doce','47':'cuarenta y siete','20':'veinte'}
def nm(w):
    o=[]
    for x in w:o+=NU.get(x,x).split()
    return o
import subprocess
def pcm(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=WhisperModel(os.environ.get('MODELO','small'),device='cpu',compute_type='int8',cpu_threads=1)
for D in sys.argv[1:]:
    G=json.load(open(E+D+'/guion.json'));R={}
    for i,(v,tx) in enumerate(G):
        g=nm(lim(tx));o=[]
        for k in (1,2):
            f=f'{E}{D}/p2/{i:02d}_{k}.wav'
            if not os.path.exists(f):continue
            x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1);S,_=m.transcribe(pcm(f),language='es',beam_size=5,condition_on_previous_text=False);h=' '.join(s.text.strip() for s in S);w=nm(lim(h));r=difflib.SequenceMatcher(None,g,w).ratio();e=np.sqrt(np.convolve(x**2,np.ones(int(.02*sr))/int(.02*sr),'same'));on=e>e.max()*.03;ix=np.where(on)[0];du=(ix[-1]-ix[0])/sr if len(ix) else 0
            o.append((k,round(r,3),round(du,2),round(len(re.sub(r'\W','',tx))/max(.1,du),1),h))
        b=max(o,key=lambda q:(round(q[1],2),-abs(q[3]-13.0)));R[i]=b[0];ma='' if b[1]>.93 else '  <<<'
        print(f'{D} {i:02d} {v:6s} elige {b[0]}{ma} | '+tx)
        for q in o:print('      ',q)
    json.dump(R,open(E+D+'/eleccion.json','w'))
