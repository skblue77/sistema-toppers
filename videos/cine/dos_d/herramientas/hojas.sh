# hojas.sh tema N -> /tmp/h_TEMA_1.jpg y _2.jpg
n=$2; i=0; for a in $(seq 0 408 $((n-1))); do b=$((a+408)); [ $b -gt $((n+8)) ] && b=$((n+8)); /tmp/hoja.sh $1 $a $b /tmp/hp_$1_$i.jpg & i=$((i+1)); done; wait
python3 - $1 $i <<'P'
import sys;from PIL import Image
t,n=sys.argv[1],int(sys.argv[2]);F=[Image.open(f'/tmp/hp_{t}_{k}.jpg') for k in range(n)];S=Image.new('RGB',(F[0].width,sum(f.height for f in F)));y=0
for f in F:S.paste(f,(0,y));y+=f.height
h=S.height//267//2*267
S.crop((0,0,S.width,h)).save(f'/tmp/h_{t}_1.jpg',quality=85);S.crop((0,h,S.width,S.height)).save(f'/tmp/h_{t}_2.jpg',quality=85)
P
