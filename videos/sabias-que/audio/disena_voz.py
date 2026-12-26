from lib4 import *
m=carga('VoiceDesign');T="¿Sabías que hay arañas... que regalan paquetes vacíos? El macho atrapa un insecto, lo envuelve en seda... y se lo lleva a ella. Pero algunos no cazan nada. No era amor. Era un paquete bonito... sin nada adentro."
D={'a':"Male narrator in his early forties, native neutral Latin American Spanish accent. Deep, warm, smooth baritone, low pitch, resonant chest voice. Calm, confident and intimate, like a documentary storyteller speaking close to the microphone. Natural conversational pace with short pauses, clear diction, never shouting.",
'b':"Middle-aged man, deep and resonant voice, comforting and warm, speaking neutral Latin American Spanish. Smooth, confident, relaxed storytelling tone with subtle emotion, low pitch, studio quality recording, close microphone.",
'e':"Male narrator, late thirties, neutral Latin American Spanish. Warm, smooth, confident medium-low voice, resonant and slightly bright, friendly and captivating. Expressive natural intonation that rises and falls like someone telling a surprising story to a friend, then turns softer and more emotional. Conversational pace, close microphone, studio quality.",
'c':"Voz masculina de unos cuarenta años, grave, cálida y suave, español latino neutro. Narrador de documental tranquilo y seguro, cercano, con pausas naturales y emoción contenida. Tono bajo, dicción clara, grabación de estudio."}
for k in sys.argv[1:] or D:
    for s in (1,2):
        torch.manual_seed(s);a=time.time();w,sr=m.generate_voice_design(text=T,language='Spanish',instruct=D[k],max_new_tokens=400);x=w[0];sf.write(f'd_{k}{s}.wav',x,sr);print(k,s,round(len(x)/sr,1),'s audio; tarda',round(time.time()-a,1),f0(x,sr),flush=True)
