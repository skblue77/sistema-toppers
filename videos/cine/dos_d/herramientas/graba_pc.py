"""python graba_pc.py CARPETA_BASE CARPETA_DISENO : voces de los 12 videos de enero, todo en un solo proceso y en orden de prisa.
1) inventa 4 voces (senora, joven, mama, papa), dos tomas de cada una, en voces/; 2) graba guiones/*.json en sale/VIDEO/NN_toma.wav. Salta lo que ya existe."""
import sys,os,json,time,gc,torch,soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)));from qwen_tts import Qwen3TTSModel
BASE,DIS=sys.argv[1:3];carga=lambda p:Qwen3TTSModel.from_pretrained(p,device_map='cuda:0',dtype=torch.bfloat16,attn_implementation='sdpa')
TXT=("¿Sabías que hay arañas... que regalan paquetes vacíos? El macho atrapa un insecto, lo envuelve en seda... "
     "y se lo lleva a ella. Pero algunos no cazan nada. No era amor. Era un paquete bonito... sin nada adentro.")
G={'senora':("Señora mayor de unos sesenta y cinco años, español latino neutro, voz cálida, un poco ronca y cansada, dulce y maternal. Atiende una ventanilla y habla bajito, con paciencia, de cerca. Muy natural, nada de actuación exagerada.","Pase, mijo. Siéntese un ratito... ¿y usted a quién anda buscando?"),
'joven':("Muchacho de unos veintidós años, español latino neutro, voz suave y clara, tímida, un poco triste pero amable. Habla bajito, de cerca, con pausas naturales. Nada de locutor.","No, no se preocupe... pase usted primero. Yo puedo esperar otro rato."),
'mama':("Mujer de unos cuarenta y ocho años, español latino neutro, voz tierna y tranquila, habla bajito a través de una puerta a su hijo, con cariño y un poco de preocupación. Muy natural.","Te dejé la comida aquí afuera... se te va a enfriar, mi amor."),
'papa':("Hombre de unos sesenta años, español latino neutro, voz grave, seca y cariñosa, pocas palabras, un poco ronco. Habla desde el sillón, natural, nada de locutor.","Ahí te guardé un plato... cómetelo antes de que se enfríe.")}

ORDEN=['olvido','fuegos','mama','tatuaje','trampa','nove','tele','papelito','muneca','campana','mono','nube']
F=[(k,s) for k in G for s in (1,2) if not os.path.exists(f'voces/{k}_{s}.wav')]
if F:
    m=carga(DIS)
    for k,s in F:
        d,t=G[k];torch.manual_seed(s);a=time.time();w,sr=m.generate_voice_design(text=t,language='Spanish',instruct=d,max_new_tokens=int(len(t)*1.2)+40);sf.write(f'voces/{k}_{s}.wav',w[0],sr);print('voz',k,s,round(len(w[0])/sr,1),'s; tarda',round(time.time()-a,1),flush=True)
    del m;gc.collect();torch.cuda.empty_cache()
V={'narra':('voces/narra.wav',TXT),'ella':('voces/ella.wav',"¿Hola? ¿Hay alguien en la cocina?"),'nino':('voces/nino.wav',"Mamá... ¿por qué ese señor está llorando?")};V.update({k:(f'voces/{k}_1.wav',G[k][1]) for k in G})
m=carga(BASE);pr={};T0=time.time();n=0
for s in (1,2):
    for D in ORDEN:
        os.makedirs('sale/'+D,exist_ok=True)
        for k,(v,t) in enumerate(json.load(open(f'guiones/{D}.json',encoding='utf-8'))):
            o=f'sale/{D}/{k:02d}_{s}.wav'
            if os.path.exists(o):continue
            if v not in pr:pr[v]=m.create_voice_clone_prompt(ref_audio=V[v][0],ref_text=V[v][1])
            torch.manual_seed(s*100+k);a=time.time();w,sr=m.generate_voice_clone(text=t,language='Spanish',voice_clone_prompt=pr[v],temperature=.9 if s==1 else 1.0,max_new_tokens=int(len(t)*1.15)+40)
            sf.write(o,w[0],sr);n+=1;print(o,round(len(w[0])/sr,1),'s; tarda',round(time.time()-a,1),flush=True)
    print('TOMA',s,'lista;',n,'frases en',round((time.time()-T0)/60,1),'min',flush=True)
