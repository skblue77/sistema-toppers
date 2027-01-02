"""graba.py carpeta [tomas] : graba carpeta/guion.json = [[voz,"texto"],...] en carpeta/p2/NN_toma.wav, frase por frase. Salta lo que ya existe.
voces: narra (voz_dos), y las de VOCES. Toma 1 y 2: con la muestra completa; 3: solo el timbre (habla con más aire)."""
import sys,json,os;sys.path.insert(0,'/home/user/obra/voz4')
from lib4 import *
P='/mnt/project-files/estilo-cine/prueba-voz/como/'
TXT=("¿Sabías que hay arañas... que regalan paquetes vacíos? El macho atrapa un insecto, lo envuelve en seda... y se lo lleva a ella. Pero algunos no cazan nada. Era un paquete bonito... sin nada adentro.")
TXT=("¿Sabías que hay arañas... que regalan paquetes vacíos? El macho atrapa un insecto, lo envuelve en seda... "
     "y se lo lleva a ella. Pero algunos no cazan nada. No era amor. Era un paquete bonito... sin nada adentro.")
VOCES={'narra':('/mnt/project-files/material-serie/voz-gratis/voz_dos.wav',TXT),
 'ella':(P+'ella_2.wav',"¿Hola? ¿Hay alguien en la cocina?"),'nino':(P+'nino_2.wav',"Mamá... ¿por qué ese señor está llorando?")}
for f in ('/home/user/obra/ene/voces/',):
    if os.path.isdir(f):
        for n in os.listdir(f):
            if n.endswith('.txt'):VOCES[n[:-4]]=(f+n[:-4]+'.wav',open(f+n).read().strip())
if __name__=='__main__':
    N=int(os.environ.get('TOMAS','3'));m=carga('Base');pr={}
    def prom(v,x):
        if (v,x) not in pr:a,t=VOCES[v];pr[v,x]=m.create_voice_clone_prompt(ref_audio=a,x_vector_only_mode=True) if x else m.create_voice_clone_prompt(ref_audio=a,ref_text=t)
        return pr[v,x]
    for s in range(1,N+1):
      for D in sys.argv[1:]:
        for k,(v,t) in enumerate(json.load(open(D+'/guion.json'))):
            o=f'{D}/p2/{k:02d}_{s}.wav'
            if os.path.exists(o):continue
            if v not in VOCES:print('falta la voz',v);continue
            torch.manual_seed(s*100+k);a=time.time();x=s%3==0
            w,sr=m.generate_voice_clone(text=t,language='Spanish',voice_clone_prompt=prom(v,x),temperature=1.0 if x else (.9 if s%3==1 else 1.05),max_new_tokens=int(len(t)*1.15)+40)
            sf.write(o,w[0],sr);print(o,round(len(w[0])/sr,1),'s; tarda',round(time.time()-a),flush=True)
