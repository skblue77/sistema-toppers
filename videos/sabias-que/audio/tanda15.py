"""Sonidos de la tanda 15: tijeras, ritmo de rap, multitud que abraza, avion y la nave."""
from tanda14 import *
def tijera(t,g=-13,p=0,n='tijeras'):
    """un tijeretazo: las hojas rozan y cierran"""
    roce(t-.12,.12,g-6,2600,9000,p,3);clon(t,g,1.7,p,n);toque(t+.03,g-3,p,1.9,'',2)
def ritmo(a,b,bpm=92,g=-15,n='ritmo de rap'):
    """bombo y caja, como para rapear"""
    q=60/bpm;i=0
    while a+i*q/2<b-.05:
        t=a+i*q/2
        if i%8 in(0,3,4):golpe(t,g,nombre=n if i==0 else '')
        if i%4==2:toque(t,g-1,.1,.8,'',i)
        tic(t,g-9,1.3,.25);i+=1
def avion15(a,b,g=-19,p0=-.6,p1=.6,n='avión'):
    """un avion que pasa"""
    viaja14(a,b-a,g,p0,p1,4,n);motor14(a,b,g-8,0,'',3,60)
def nave15(a,b,g=-20,n='nave'):
    """bips de la nave cada medio segundo"""
    t=a+.1;i=0
    while t<b-.1:bip(t,g,.3*(-1)**i,n if i==0 else '');t+=.42;i+=1
def abrazo(t,g=-17,n='abrazo'):
    """ropa que se junta y un acorde calido"""
    roce(t,.3,g,300,2200,0,8,n);lat(t+.35,-12);lat(t+.95,-14)
