#!/bin/bash
# cola: filma en orden los temas de /tmp/cola.txt cuando nadie filma
while true; do T=$(head -1 /tmp/cola.txt 2>/dev/null); [ -z "$T" ] && { sleep 5; continue; }; [ "$T" = fin ] && break; while pgrep -f "filma2d.sh" >/dev/null; do sleep 3; done; sed -i 1d /tmp/cola.txt; bash /home/user/obra/filma2d.sh $T > /tmp/f2_$T.out 2>&1; done
