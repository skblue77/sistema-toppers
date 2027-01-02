#!/bin/bash
# obrero.sh n : toma el siguiente de orden.txt que nadie haya tomado
B=/home/user/obra/marca
while :; do
 l=$(flock $B/candado bash -c 'while read -r f c r; do grep -qx "$c" '$B'/tomados.txt && continue; grep -q "^${c}_MARCA |" '$B'/hechos.txt && continue; echo "$c" >> '$B'/tomados.txt; echo "$f $c $r"; break; done < '$B'/orden.txt')
 [ -z "$l" ] && break; set -- $1 $l; w=$1; shift; $B/pon.sh $w "$@" </dev/null; set -- $w
done
echo "FIN obrero $1"
