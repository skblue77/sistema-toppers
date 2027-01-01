#!/bin/bash
# hoja.sh tema desde hasta salida : cuadros cada 8, 17 por fila
python3 - "$@" <<'P'
import sys,os;from PIL import Image
t,a,b,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];F=[f'/tmp/f2_{t}/{i:04d}.jpg' for i in range(a,b,8)];w,h=150,267;S=Image.new('RGB',(w*17,h*(-(-len(F)//17))))
for i,f in enumerate(F):
    if os.path.exists(f):im=Image.open(f);im.draft('RGB',(270,480));S.paste(im.resize((w,h)),(i%17*w,i//17*h))
S.save(o,quality=86)
P
