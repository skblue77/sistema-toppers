#!/bin/bash
# cola_ene.sh tema... : filma y arma uno tras otro; borra los cuadros cuando el video quedo armado. tema:SALIDA
R=/home/user/sistema-toppers/videos/cine/dos_d; O=/home/user/obra/ene/listos; mkdir -p $O; cd $R
for q in "$@"; do v=${q%%:*}; s=${q##*:}; t0=$(date +%s)
  while [ ! -f /home/user/obra/ene/$v/APROBADO ]; do sleep 3; done
  bash herramientas/filma2d.sh $v > /tmp/cola_$v.log 2>&1; n=$(ls /tmp/f2_$v/*.jpg | wc -l)
  if [ "$n" != "$(cat /tmp/f2_$v/total)" ]; then echo "$v FALLO cuadros $n" | tee -a /tmp/cola_ene.log; continue; fi
  ln -sfn /home/user/obra/ene/$v /home/user/obra/ocho/e_$v
  sh herramientas/arma2d.sh $v e_$v $O/$s.mp4 >> /tmp/cola_$v.log 2>&1 && echo "$v LISTO $(( $(date +%s)-t0 )) s $(tail -3 /tmp/cola_$v.log | tr '\n' ' ')" | tee -a /tmp/cola_ene.log
  # fotos sueltas para revisar sin volver a filmar y fuera los cuadros
  mkdir -p /tmp/mues_$v; i=0; for f in /tmp/f2_$v/*.jpg; do [ $((i%15)) = 0 ] && cp $f /tmp/mues_$v/; i=$((i+1)); done
  rm -r /tmp/f2_$v
done; echo FIN | tee -a /tmp/cola_ene.log
