#!/bin/bash
# filma2d.sh tema : filma todo en /tmp/f2_tema (4 procesos, pedazos de 60)
cd /home/user/sistema-toppers/videos/cine/dos_d; D=/tmp/f2_$1; mkdir -p $D
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('tiempos/$1.json'))['fin']*30))"); echo $N > $D/total
for ((a=0;a<N;a+=60)); do b=$((a+60)); [ $b -gt $N ] && b=$N; echo $1 $D $a $b; done | xargs -P 4 -L 1 node filma_corto.cjs > $D/log 2>&1
ls $D/*.jpg | wc -l; grep -m3 ERROR $D/log
