import wave,sys
from piper_tts import PiperVoice,SynthesisConfig
import soundfile as sf,numpy as np
v=PiperVoice.load('vits-piper-es_ES-davefx-medium/es_ES-davefx-medium.onnx')
F=[("a","¿Sabías que las polillas... no aman la luz?"),
("b","Unos científicos las grabaron en cámara súper lenta,"),
("c","y descubrieron algo triste."),
("d","Durante millones de años, lo más brillante de la noche fue el cielo."),
("e","Por eso vuelan dándole la espalda a la luz: así saben dónde es arriba."),
("f","Hasta que aparece un foco."),
("g","Lo confunden con el cielo,"),
("h","y se quedan dando vueltas, sin poder salir."),
("i","No es amor. Es que perdieron el rumbo."),
("j","Igual que tú, con ella."),
("k","No la amabas tanto."),
("l","Estabas a oscuras,"),
("m","ella brilló un poquito,"),
("n","y creíste que era tu cielo.")]
tot=0
for k,t in F:
    best=None
    f=f'po/s_{k}.wav'
    with wave.open(f,'wb') as w: v.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=float(sys.argv[1]) if len(sys.argv)>1 else 1.05,noise_scale=.5,noise_w_scale=.6))
    x,sr=sf.read(f);e=np.convolve(abs(x),np.ones(400)/400,'same');i=np.where(e>.012)[0];x=x[max(0,i[0]-300):i[-1]+900];sf.write(f,x,sr);tot+=len(x)/sr;print(k,round(len(x)/sr,2),end=' ')
print('total',round(tot,2))
