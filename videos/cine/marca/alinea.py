# busca tamano y posicion de la marca vieja (arriba a la izquierda) promediando cuadros
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
def busca(f):
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    A=0;n=0
    for k in range(14):
        r=subprocess.run(['ffmpeg','-v','error','-ss',str(2+k*(d-5)/14),'-i',f,'-frames:v','1','-vf','crop=440:90:30:230,format=gray','-f','rawvideo','-'],capture_output=True).stdout
        a=np.frombuffer(r,np.uint8).reshape(90,440).astype(float);a=a-gaussian_filter(a,6);A=A+np.clip(a,-25,25);n+=1
    A/=n;best=(-1,)
    for t2 in range(54,72):
        t=t2/2;fo=ImageFont.truetype('m800.ttf',t)
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                m=Image.new('L',(440,90),0);ImageDraw.Draw(m).text((52-30+dx,286-230+dy),'@loqueteibaacontar',font=fo,fill=255,anchor='ls')
                b=np.asarray(m).astype(float);b=b-gaussian_filter(b,6);c=(A*b).sum()/np.sqrt((A*A).sum()*(b*b).sum())
                if c>best[0]:best=(round(c,3),t,dx,dy)
    return best
for f in sys.argv[1:]:print(busca(f),f.split('/')[-1],flush=True)
