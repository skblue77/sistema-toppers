#!/bin/bash
# lleva.sh SALIDA NUM : original a entregados/enero, texto y piezas (24 MB) a con-marca para pasarlas a la PC
set -e
cd /home/user/obra/ene; D=/mnt/project-files/estilo-cine/entregados/enero; P=/mnt/project-files/publicar/con-marca
cp listos/$1.mp4 $D/; mkdir -p /tmp/pz; split -b 24000000 -d -a 1 listos/$1.mp4 /tmp/pz/${1}_M2__; for f in /tmp/pz/${1}_M2__*; do cp $f $P/; done; sleep 10
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 listos/$1.mp4 | cut -d. -f1); python3 entrega.py $2 $d | head -5
a=$(stat -c %s listos/$1.mp4); b=$(stat -c %s $D/$1.mp4); echo "original $a -> $b (+5875 esperado)"; stat -c '%n %s' $P/${1}_M2__* | sed 's|.*/||'; rm -r /tmp/pz
