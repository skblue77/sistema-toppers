"""python voz_serie.py video [frases]  -> voces/<video>/<letra>.wav : graba varias tomas y se queda con la que mejor entienden dos reconocedores"""
import wave,soundfile as sf,numpy as np,sys,re,unicodedata,os,difflib
from piper_tts import PiperVoice,SynthesisConfig
from guiones import G
from ru import T
v=PiperVoice.load('vits-piper-es_ES-davefx-medium/es_ES-davefx-medium.onnx')
N=lambda s:re.sub(r'[^a-z0-9 ]','',''.join(ch for ch in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(ch)!='Mn')).split()
vid=sys.argv[1];sel=sys.argv[2] if len(sys.argv)>2 else '';os.makedirs('voces/'+vid,exist_ok=True);tot=0
for k,tx,_ in G[vid]:
    if sel and k not in sel:continue
    best=None
    for ls,ns in ((1.05,.5),(1.05,.35),(1.08,.5),(1.08,.65),(1.1,.4),(1.12,.55),(1.05,.6))[:7 if sel else 3]:
        f=f'voces/{vid}/t_{k}.wav'
        with wave.open(f,'wb') as w_:v.synthesize_wav(tx,w_,syn_config=SynthesisConfig(length_scale=ls,noise_scale=ns,noise_w_scale=.6))
        x,sr=sf.read(f);os.remove(f);e=np.convolve(abs(x),np.ones(400)/400,'same');j=np.where(e>.012)[0];x=x[max(0,j[0]-300):j[-1]+900]
        o=T(x,sr);sc=sum(difflib.SequenceMatcher(None,N(tx),N(q)).ratio() for q in o)
        if best is None or sc>best[0]+.02:best=(sc,x,o)
        if sc>1.995:break
    sf.write(f'voces/{vid}/{k}.wav',best[1],sr);tot+=len(best[1])/sr;print(vid,k,round(len(best[1])/sr,2),round(best[0],2),best[2] if best[0]<1.99 else 'ok',flush=True)
print(vid,'total',round(tot,2))
