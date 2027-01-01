#!/bin/sh
# voznueva.sh carpeta tema voz_vieja : une la voz, saca los tiempos y los deja en dos_d/tiempos
U=/home/user/sistema-toppers/videos/cine; cd /home/user/obra/ocho
python3 $U/corto_une.py $1 $3 > $1/une.log 2>&1; head -2 $1/une.log
F=$(python3 -c "import soundfile as sf;print(round(sf.info('$1/voz.wav').duration,2))"); python3 $U/corto_ritmo.py $1/frases.txt $1/palabras.json $F $1/tiempos.json | grep -v "^   "; cp $1/tiempos.json $U/dos_d/tiempos/$2.json
