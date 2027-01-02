"""disena.py : voces inventadas con una descripcion, para los personajes de los shorts de enero. No son copia de nadie."""
import sys,os;sys.path.insert(0,'/home/user/obra/voz4')
from lib4 import *
G={'senora':("Señora mayor de unos sesenta y cinco años, español latino neutro, voz cálida, un poco ronca y cansada, dulce y maternal. Atiende una ventanilla y habla bajito, con paciencia, de cerca. Muy natural, nada de actuación exagerada.","Pase, mijo. Siéntese un ratito... ¿y usted a quién anda buscando?"),
'joven':("Muchacho de unos veintidós años, español latino neutro, voz suave y clara, tímida, un poco triste pero amable. Habla bajito, de cerca, con pausas naturales. Nada de locutor.","No, no se preocupe... pase usted primero. Yo puedo esperar otro rato."),
'mama':("Mujer de unos cuarenta y ocho años, español latino neutro, voz tierna y tranquila, habla bajito a través de una puerta a su hijo, con cariño y un poco de preocupación. Muy natural.","Te dejé la comida aquí afuera... se te va a enfriar, mi amor."),
'papa':("Hombre de unos sesenta años, español latino neutro, voz grave, seca y cariñosa, pocas palabras, un poco ronco. Habla desde el sillón, natural, nada de locutor.","Ahí te guardé un plato... cómetelo antes de que se enfríe.")}
os.makedirs('voces',exist_ok=True);m=carga('VoiceDesign')
for k in sys.argv[1:] or G:
    d,t=G[k]
    for s in (1,2):
        o=f'voces/{k}_{s}.wav'
        if os.path.exists(o):continue
        torch.manual_seed(s);a=time.time();w,sr=m.generate_voice_design(text=t,language='Spanish',instruct=d,max_new_tokens=int(len(t)*1.2)+40);sf.write(o,w[0],sr);print(k,s,round(len(w[0])/sr,1),'s; tarda',round(time.time()-a),'tono',f0(w[0],sr),flush=True)
