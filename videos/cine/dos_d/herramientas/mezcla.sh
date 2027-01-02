#!/bin/bash
# mezcla.sh carpeta tema K : efectos + cancion de siempre. Deja carpeta/mezcla.wav
cd /home/user/obra/ene; U=/home/user/sistema-toppers/videos/cine; C=/home/user/obra/ene/california.wav
[ -f $C ] || ffmpeg -v error -y -i /mnt/project-files/material-serie/cancion_completa.mp4 -vn -ac 2 -ar 44100 $C
K=$(python3 - "$2" "$3" <<'Q'
import sys,json
T,k=sys.argv[1:3]
try:print(float(k))
except ValueError:   # escena, o escena:palabra
    j=json.load(open(f'/home/user/sistema-toppers/videos/cine/dos_d/tiempos/{T}.json'));e,_,w=k.partition(':');a=j['esc'][j['nom'].index(e)];print(next(t for t,x in j['pal'] if x==w and t>=a-.15) if w else a)
Q
)
CANCION=1 ESC50=/home/user/obra/ESC-50-master/audio/ python3 $U/$2_suena.py $1/voz.wav $U/dos_d/tiempos/$2.json $1/base.wav sin > $1/suena.log 2>&1 || { tail -5 $1/suena.log; exit 1; }
head -1 $1/suena.log; python3 $U/pon_cancion.py $1/base.wav $1/voz.wav $C $K $1/con.wav; # PAREJO: todos a -14.6 LUFS (sube con tope en -1.5 dB, nunca baja)
I=$(ffmpeg -hide_banner -nostats -i $1/con.wav -af ebur128=framelog=quiet -f null - 2>&1 | awk '/I:/{print $2}')
G=$(python3 -c "print(max(0,round(-14.6-($I),2)))")
if [ "$G" != 0 ] && [ "$G" != 0.0 ]; then ffmpeg -v error -y -i $1/con.wav -af "volume=${G}dB,alimiter=limit=0.841:level=disabled:attack=4:release=60" -c:a pcm_s24le -ar 44100 $1/con2.wav && mv $1/con2.wav $1/con.wav; echo "  parejo +$G dB"; fi
ffmpeg -hide_banner -nostats -i $1/con.wav -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "I:|Peak:" | tr -s ' \n' ' '; echo; cp $1/con.wav $1/mezcla.wav
