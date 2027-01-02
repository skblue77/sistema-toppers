#!/bin/bash
# pon.sh TRABAJADOR entrada CODIGO tam_esquina preset crf [nombre_entero] : pone la marca, conserva el audio, comprueba, corta en piezas de 24 MB y (si hay nombre) deja el entero
in="$2"; c="$3"; t="$4"; pr="$5"; q="$6"; ent="$7"; B=/home/user/obra/marca; D=/mnt/project-files/publicar/con-marca; G=/mnt/project-files/estilo-cine/entregados/con-marca; o="$B/s/trabajo$1.mp4"; t0=$SECONDS
mkdir -p $D $G
grep -q "^${c}_MARCA |" $B/hechos.txt 2>/dev/null && exit 0
[ -s "$in" ] || { echo "NO EXISTE $in"; exit 1; }
ffmpeg -v error -y -i "$in" -i $B/marca$t.png -filter_complex "[1]format=rgba,scale=out_color_matrix=bt709:out_range=tv,format=yuva444p[m];[0:v][m]overlay=format=yuv420:eof_action=repeat,format=yuv420p[v]" -map "[v]" -map 0:a -c:a copy -fps_mode passthrough -enc_time_base demux -c:v libx264 -preset $pr -crf $q -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart "$o" || { echo "FALLO $c"; exit 1; }
cu(){ ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$1"; }
e=$(ffmpeg -v error -i "$o" -fps_mode passthrough -enc_time_base demux -f null - 2>&1 | head -3); a=$(cu "$in"); b=$(cu "$o")
m1=$(ffmpeg -v error -i "$in" -map 0:a -c copy -f md5 -); m2=$(ffmpeg -v error -i "$o" -map 0:a -c copy -f md5 -)
[ -z "$e" ] && [ "$a" = "$b" ] && [ "$m1" = "$m2" ] || { echo "REVISAR $c err=[$e] cuadros $a/$b audio $m1 $m2"; exit 1; }
n=$(( ($(stat -c %s "$o")+23999999)/24000000 )); split -b 24000000 -d -a 1 "$o" $D/${c}_MARCA__
L=""; for i in $(seq 0 $((n-1))); do L="$L $D/${c}_MARCA__$i"; done
h1=$(md5sum < "$o"); h2=$(cat $L | md5sum); [ "$h1" = "$h2" ] || { echo "PIEZAS DISTINTAS $c"; exit 1; }
if [ -n "$ent" ]; then f=$G/$ent.mp4; cp "$o" "$f"; x=$(ffmpeg -v error -i "$o" -map 0 -c copy -f md5 -); y=$(ffmpeg -v error -i "$f" -map 0 -c copy -f md5 -); [ "$x" = "$y" ] || { echo "ENTERO DISTINTO $c"; exit 1; }; fi
for s in 4 22; do ffmpeg -v error -y -ss $s -i "$o" -frames:v 1 -vf scale=270:-1 $B/v/m_${c}_$s.jpg; done
echo "${c}_MARCA | $(stat -c %s "$o") | $n" >> $B/hechos.txt; echo "LISTO $c $((SECONDS-t0))s"
