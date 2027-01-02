#!/bin/bash
# mezcla.sh carpeta tema K : efectos + cancion de siempre. Deja carpeta/mezcla.wav
cd /home/user/obra/ene; U=/home/user/sistema-toppers/videos/cine; C=/home/user/obra/ene/california.wav
[ -f $C ] || ffmpeg -v error -y -i /mnt/project-files/material-serie/cancion_completa.mp4 -vn -ac 2 -ar 44100 $C
CANCION=1 ESC50=/home/user/obra/ESC-50-master/audio/ python3 $U/$2_suena.py $1/voz.wav $U/dos_d/tiempos/$2.json $1/base.wav sin > $1/suena.log 2>&1 || { tail -5 $1/suena.log; exit 1; }
head -1 $1/suena.log; python3 $U/pon_cancion.py $1/base.wav $1/voz.wav $C $3 $1/con.wav; ffmpeg -hide_banner -nostats -i $1/con.wav -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "I:|Peak:" | tr -s ' \n' ' '; echo; cp $1/con.wav $1/mezcla.wav
