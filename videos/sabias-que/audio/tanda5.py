"""Efectos que comparten los videos de la quinta tanda (encima de tanda4.py)."""
from tanda4 import *
def amb(n,a,b,g,lo=120,hi=8000,s0=0.,nombre='',e=.2):cama(n,a,b,[(a,0),(a+e,1),(b-e,1),(b,0)],g,lo,hi,s0,nombre)   # ambiente que entra y sale suave
def noche(a,b,g=-34,s=0,nombre=''):grillos(a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g,s,nombre)
def vacio(a,b,g=-33,m=(38,45,50),nombre=''):espacio(a,b,[(a,0),(a+.25,1),(b-.25,1),(b,0)],g,m,nombre)
def amores(t,n=4,g=-24,m0=76,nombre='',paso=.22):   # corazoncitos que suben
    for i in range(n):camp(t+paso*i,m0+(0,3,7,12,15,19)[i%6],g-.6*i,-.2+.12*i,.5,nombre if i==0 else '')
def bur(t,g=-21,p=0,a=.1,b=.8,nombre=''):A(B('q_burbujas',a=a,b=b),t,g,p,small=-14,name=nombre)
def hoja(t,g=-17,p=0,nombre=''):A(B('q_pagina'),t,g,p,small=-14,name=nombre)
def teclas(t,n=8,g=-20,paso=.10,nombre=''):
    for i in range(n):A(tomar('q_control',.0,.06,1.3,900,9000,.002,.02),t+paso*i,g,.1*(-1)**i,small=-15,name=nombre if i==0 else '')
def sube_num(a,b,n,g=-22,nombre=''):   # numeros que suben
    for i in range(n):tic(a+(b-a)*i/max(1,n-1),g,1+.05*i)
    camp(b+.02,84,g+4,0,.7,nombre)
def pasos(a,b,cada=.39,g=-20,p0=-.3,p1=.3,nombre='',s=0):
    k=int((b-a)/cada)
    for i in range(k):pasito(a+cada*i,g,p0+(p1-p0)*i/max(1,k-1),i+s,nombre if i==0 else '')
def triste(t,d=1.,g=-24,nombre=''):tono(t,d,330,196,g,.3,nombre)
def alegre(t,g=-20,nombre='',m=(72,76,79,84)):
    for i,k in enumerate(m):camp(t+.08*i,k,g,-.15+.1*i,.7,nombre if i==0 else '')
