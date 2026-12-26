"""Sonidos de la tanda 18: hielo que se forma, señal que salta, autobus, palillos, porra del gimnasio, tenis que rechinan y burbujas del corazon."""
from tanda17 import *
def congela(t,g=-14,p=0,n='se congela'):
    """hielo que cruje y brilla"""
    [crac13(t+.07*i,g-3-i,p-.2+.1*i,n if i==0 else '',i,3) for i in range(4)];cristal13(t+.1,6,g-5,86);brilla(t+.35,g-2,p)
def salta18(a,b,cada=.385,g=-15,n='la señal salta',s=0):
    """pitidos que brincan de una nota a otra, uno por canal"""
    M=[72,79,84,74,86,76,81];t=a;i=s
    while t<b-.05:
        f=440*2**((M[i%7]-69)/12);tono(t,.13,f,f*1.06,g,.25,n if i==s else '',-.6+.2*[0,3,5,1,6,2,4][i%7]);tic(t,g-4,1.2,0);t+=cada;i+=1
def aplasta(a,b,cada=.385,g=-15,n='no la atrapan'):
    """prensa que cae tarde, donde ya no esta la señal"""
    t=a;i=0
    while t<b-.1:golpe(t+cada*.42,g,nombre=n if i==0 else '');t+=cada;i+=1
def bus18(a,b,g=-17,n='se va el autobús'):
    """autobus que arranca y se aleja"""
    motor14(a,b,g,.1,n,3,34);viaja(a+.1,b-a-.1,g-3,220,420,-.3,.9);roce(a,.3,g-2,2500,9000,-.2,3)
def palillos(a,b,g=-19,n='comiendo arroz'):
    """palillos en el cuenco"""
    t=a;i=0
    while t<b-.1:madera(t,g,.2,2.6+.2*(i%2),n if i==0 else '',i);madera(t+.07,g-3,.25,2.9,'',i+3);t+=.36;i+=1
def tenis18(t,g=-20,p=0,s=0,n=''):
    """suela que rechina en la duela"""
    k=1+.12*(s%3);tono(t,.09,1500*k,2300*k,g,.5,n,p);roce(t,.06,g-3,1800,6000,p,s)
def dribla(a,b,cada=.42,g=-11,p=.2,n='bota el balón'):
    """balon de baloncesto en la duela"""
    t=a;i=0
    while t<b-.06:A(sub(.22,150,62,.02,.09,2.1,.6),t,g,p,name=n if i==0 else '');madera(t,g-7,p,.7,'',i);t+=cada;i+=1
def latidos(a,b,cada=.78,g=-10,n='corazón'):
    """corazon que bombea"""
    t=a;i=0
    while t<b-.2:lat(t,g,n if i==0 else '');t+=cada;i+=1
