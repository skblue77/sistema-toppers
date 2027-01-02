#!/bin/bash
# cola.sh lista trabajador total
awk -v w=$2 -v n=$3 'NR%n==w' $1 | while read a b c d e f; do /home/user/obra/marca/pon.sh $2 "$a" "$b" "$c" "$d" "$e" "$f" </dev/null; done
