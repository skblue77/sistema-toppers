#!/bin/bash
# primera pasada chica: los cuadros de este mismo video que se ven dentro del editor (clips/mini y clips/mini.jpg)
cd "$(dirname "$0")"; mkdir -p clips/mini; for k in 0 1 2 3; do node render.js $((k*360)) $((k*360+360)) 1 clips/mini .5 1 & done; wait
python3 - <<'P'
import cv2,numpy as np
A=np.zeros((9*160,24*90,3),np.uint8)
for k in range(9*24):
    x=cv2.imread(f'clips/mini/{min(k*8,1439):04d}.jpg');A[k//24*160:k//24*160+160,k%24*90:k%24*90+90]=cv2.resize(x,(90,160),interpolation=3)
cv2.imwrite('clips/mini.jpg',A,[1,94])
P
