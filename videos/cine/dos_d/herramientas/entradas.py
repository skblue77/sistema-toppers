# entradas.py tema archivo.mp4 : hoja con dos fotos por entrada de escena (para ver brazos sueltos en los cambios)
import json,subprocess,sys
from PIL import Image
v,f=sys.argv[1:3];e=json.load(open(f'/home/user/sistema-toppers/videos/cine/dos_d/tiempos/{v}.json'))['esc']
T=[x+d for x in [0]+e[1:] for d in(.13,.42)];ims=[]
for t in T:
  subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf','scale=196:-2',f'/tmp/c_{v}.jpg']);ims.append(Image.open(f'/tmp/c_{v}.jpg').copy())
w,h=ims[0].size;n=(len(ims)+9)//10;b=Image.new('RGB',(w*10,h*n))
for i,m in enumerate(ims):b.paste(m,(i%10*w,i//10*h))
b.save(f'/tmp/ent_{v}.jpg');print(v,len(ims),b.size)
