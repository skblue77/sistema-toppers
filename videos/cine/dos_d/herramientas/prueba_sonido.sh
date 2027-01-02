#!/bin/bash
# ps.sh tema... : prueba el sonido con una voz de mentira
for v in "$@"; do J=/home/user/sistema-toppers/videos/cine/dos_d/tiempos/$v.json; D=$(python3 -c "import json;print(json.load(open('$J'))['fin'])"); ffmpeg -v error -y -f lavfi -i "sine=f=150:d=$D" -af volume=0.05 -ar 44100 -ac 1 /tmp/voz_$v.wav; echo "== $v $D"; CANCION=1 ESC50=/home/user/obra/ESC-50-master/audio/ python3 /home/user/sistema-toppers/videos/cine/${v}_suena.py /tmp/voz_$v.wav $J /tmp/s_$v.wav sin 2>&1 | tail -${N:-4}; done
