"""python texto_posts.py carpeta_renders carpeta_salida    pone la frase, una sombra suave y @loqueteibaacontar"""
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FU=os.environ.get('FUENTE','/home/user/f/M.ttf')
# nombre: (lineas blancas, lineas del remate, color del remate, color del oscurecido de arriba)
T={'pared':([],[],None,None),
'pinguino':(['¿Por qué te proyectas','si yo hablaba'],['de un pingüino?'],'#ffe27a','#3a2f6e'),
'lagartija':(['La lagartija suelta la cola','para seguir viva.'],['Tú no sueltas ni el chat.'],'#ffc46b','#0b1030'),
'luna':(['La Luna se aleja de ti','3.8 cm por año.'],['Esa persona, en una semana.'],'#ffe2a0','#0a1030'),
'anio':(['Ya casi es 2027.'],['No te lleves a alguien','que se quedó en 2025.'],'#ffc46b','#0b0c28')}
F=lambda t,g:(lambda q:(q.set_variation_by_axes([g]),q)[1])(ImageFont.truetype(FU,t))
def hace(n,a,b):
    im=Image.open(a).convert('RGB').resize((1080,1350),Image.LANCZOS);l1,l2,c,o=T[n]
    if l1:
        def ta(L,g,mx):   # el tamano mas grande que cabe
            t=mx
            while max(F(t,g).getlength(x) for x in L)>960:t-=1
            return t
        t1=ta(l1,800,66);t2=ta(l2,900,82);y=84;P=[]
        for x in l1:P.append((x,t1,800,'#ffffff',y));y+=int(t1*1.2)
        y+=16
        for x in l2:P.append((x,t2,900,c,y));y+=int(t2*1.16)
        g=Image.new('L',(1,1350));g.putdata([int(165*max(0,1-(q/(y+170))**1.6)) for q in range(1350)]);im.paste(Image.new('RGB',im.size,o),(0,0),g.resize(im.size))
        s=Image.new('L',im.size,0);d=ImageDraw.Draw(s)
        for x,t,w,k,yy in P:d.text((60,yy+4),x,font=F(t,w),fill=150)
        im.paste(Image.new('RGB',im.size,o),(0,0),s.filter(ImageFilter.GaussianBlur(9)));d=ImageDraw.Draw(im)
        for x,t,w,k,yy in P:d.text((60,yy),x,font=F(t,w),fill=k)
    v=Image.new('L',im.size,0);d=ImageDraw.Draw(v);f=F(27,700);x='@loqueteibaacontar';d.text((1080-48-f.getlength(x),1350-72),x,font=f,fill=125);im.paste(Image.new('RGB',im.size,'#ffffff'),(0,0),v);im.save(b,quality=95,subsampling=0)
if __name__=='__main__':
    os.makedirs(sys.argv[2],exist_ok=True)
    for i,n in enumerate(T):
        a=os.path.join(sys.argv[1],n+'.png')
        if os.path.exists(a):hace(n,a,os.path.join(sys.argv[2],'%d_%s.jpg'%(i+1,n)))
