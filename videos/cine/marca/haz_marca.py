# PNG transparente con la marca: arriba a la izquierda y al centro. uso: haz_marca.py salida.png alfa_centro alfa_esquina tam_esquina [y_centro] [tam_centro] [ancho alto x_esquina y_esquina]
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
s,ac,ae,te=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
yc=float(sys.argv[5]) if len(sys.argv)>5 else .5
tc=int(sys.argv[6]) if len(sys.argv)>6 else 74
W,H,XE,YE=[int(v) for v in sys.argv[7:11]] if len(sys.argv)>10 else (1080,1920,52,286)
T='@loqueteibaacontar'
F='/home/user/obra/marca/m800.ttf'
def capa(tam,x,y,a,anc,borde,sombra):
    al=Image.new('L',(W,H),0);f=ImageFont.truetype(F,tam);ImageDraw.Draw(al).text((x,y),T,font=f,fill=255,anchor=anc)
    so=Image.new('L',(W,H),0);ImageDraw.Draw(so).text((x,y),T,font=f,fill=255,anchor=anc,stroke_width=borde);so=so.filter(ImageFilter.GaussianBlur(sombra))
    o=Image.new('RGBA',(W,H),(0,0,0,0));o.putalpha(so.point(lambda v:int(v*a*.55)))
    b=Image.new('RGBA',(W,H),(255,255,255,0));b.putalpha(al.point(lambda v:int(v*a)))
    return Image.alpha_composite(o,b)
im=Image.alpha_composite(capa(tc,W//2,int(H*yc),ac,'mm',2,4),capa(te,XE,YE,ae,'ls',1,4))
im.save(s)
