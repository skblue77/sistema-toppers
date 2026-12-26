"""Efectos que comparten los videos de la decima tanda (encima de tanda9.py)."""
from tanda9 import *
def negro(k,g=-12):   # frase en pantalla negra (los cortos): un golpe sordo por cada linea
    for i,z in enumerate(q for q in SUBS if FR[k][0]-.02<=q[0]<=FR[k][1]):golpe(z[0]-.02,g-1.5*i,nombre='frase en negro' if i==0 else '')
