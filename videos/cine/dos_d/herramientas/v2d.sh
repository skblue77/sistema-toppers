#!/bin/bash
# v2d.sh tema cols "t1,t2,.." salida.jpg [ancho]
cd /home/user/sistema-toppers/videos/cine/dos_d; D=/tmp/v2_$1; rm -rf $D; mkdir -p $D
python3 - "$3" $D <<'P'
import sys;T=sys.argv[1].split(',');n=4
for i in range(n):open(f'{sys.argv[2]}/l{i}','w').write('='+','.join(T[i::n]))
P
for i in 0 1 2 3; do [ $(wc -c < $D/l$i) -gt 1 ] && (timeout 100 node filma_corto.cjs $1 $D "$(cat $D/l$i)" 2>&1 | sort | uniq -c | head -4)& done; wait
python3 - $D $2 $4 ${5:-300} <<'P'
import sys,glob;from PIL import Image,ImageDraw
D,c,o,w=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]);F=sorted(glob.glob(D+'/*.jpg'));h=w*16//9
S=Image.new('RGB',(w*c,h*(-(-len(F)//c))))
for i,f in enumerate(F):im=Image.open(f).resize((w,h));ImageDraw.Draw(im).text((4,4),'%.2f'%(int(f[-8:-4])/30),fill='yellow');S.paste(im,((i%c)*w,i//c*h))
S.save(o,quality=88);print(len(F),S.size)
P
