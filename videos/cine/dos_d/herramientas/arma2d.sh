#!/bin/sh
# arma2d.sh tema vN SALIDA
set -e
D=/tmp/f2_$1; A=/home/user/obra/ocho/$2/mezcla.wav; S=$3
ffmpeg -v error -y -framerate 30 -i $D/%04d.jpg -i $A -map 0:v -map 1:a -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 20M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$S"
ffprobe -v error -show_entries stream=codec_type,nb_frames,duration,width,height -of csv=p=0 "$S"; ls -l "$S"
ffmpeg -hide_banner -i "$S" -vf "scale=270:-2,blackdetect=d=0.1:pix_th=0.06,freezedetect=n=0.0008:d=0.5" -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "black_start|freeze_|I:|Peak:" | tail -12 | tr -s ' \n' ' '; echo
