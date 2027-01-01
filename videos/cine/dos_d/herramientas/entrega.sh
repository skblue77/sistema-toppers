#!/bin/sh
# entrega.sh archivo : copia a la carpeta de entrega y compara el contenido
D=/mnt/project-files/estilo-cine/entregados/ocho-de-1-minuto; B=$(basename "$1"); N=${2:-$B}
cp "$1" "$D/$N"; sleep 10
m(){ ffmpeg -v error -i "$1" -map 0:v -map 0:a -c copy -f md5 -; }
A=$(m "$1"); C=$(m "$D/$N"); echo "$N $A $C"; [ "$A" = "$C" ] && echo IGUAL || echo DISTINTO
