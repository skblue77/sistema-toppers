"""Sonidos compartidos de los videos de enero (despues de corto_suena.py): exec de este archivo. ESC-50: solo grabaciones CC0."""
CC0.update(fireworks=('2-117615-A-48','2-117615-B-48','2-117615-C-48','2-117616-A-48'),laughing=('1-72695-A-26','4-164243-A-26'),cat=('3-146964-A-5','4-149940-A-5'),snoring=('2-52001-A-28','3-151557-A-28'),church_bells=('3-139109-A-46','4-125825-A-46'),clock_tick=('3-143933-A-38',),sea_waves=('4-182613-A-11',),keyboard=('3-125548-A-32',),door_wood_knock=('3-144510-A-30',))
def rayo_s(a,b,g,nombre='el rayo'):   # suave: un golpe grave corto y un zumbido parejo que se va
    golpe(a,g+1,g+3,nombre,52);aire(a+.02,.5,g-5,300,3600,0,71,'',.3);d=b-a;n=n_(d);q=np.arange(n)/SR;y=sum(np.sin(TAU*f*q+.35*np.sin(TAU*5.2*q*(1+.01*i)))*h for i,(f,h) in enumerate(((98,1),(98.7,.8),(196.3,.45),(392.5,.16))));cubre(a,b,[(a,0),(a+.05,1),(b-.5,.75),(b,0)],norm(filt(y+.10*R(72).standard_normal(n),70,2600)),g-4,'')
def carga_s(a,b,g,nombre='los ojos se encienden'):
    d=b-a;n=n_(d);q=np.arange(n)/SR;f=np.interp(q,[0,d],[120,330]);cubre(a,b,[(a,0),(b-.04,1),(b,0)],norm(np.sin(TAU*np.cumsum(f)/SR)+.4*np.sin(TAU*np.cumsum(f*1.5)/SR)+.15*filt(R(73).standard_normal(n),600,3000)),g,nombre)
def cohete(t,g,s=0,nombre='',pan=None):   # un fuego artificial lejano: golpe sordo y chisporroteo
    p=.5*np.sin(s*2.3) if pan is None else pan;golpe(t,g,g-1,nombre,70+8*(s%3));d=1.1;n=n_(d);z=R(80+s).standard_normal(n)*(R(90+s).random(n)>.985);A(norm(filt(z,1500,8000)*env(d,[(0,0),(.12,0),(.2,1),(.6,.5),(d,0)])),t,g-9,p,small=-10)
def copas(t,g,nombre='chocan las copas'):A(modal(np.array([2093,3140,4710,5870]),[.55,.42,.28,.18],[1,.7,.45,.25],1.2,.2,31),t,g,-.1,small=-6,name=nombre);A(modal(np.array([2349,3520,5100]),[.5,.38,.24],[.8,.6,.4],1.2,.2,32),t+.018,g-2,.12,small=-6)
def aviso(t,g,nombre='',k=1.):
    for i,(z,f) in enumerate(((0,1175*k),(.11,1568*k))):A(modal(np.array([f,f*2.01,f*3.02]),[.22,.10,.05],[1,.35,.15],.7,.2,i),t+z,g,.1,small=-8,name=nombre if i==0 else '')
def truena(t,g,k=1.,s=0):A(norm(filt(R(200+s).standard_normal(n_(.12)),700*k,5200)*env(.12,[(0,0),(.003,1),(.03,.3),(.12,0)])),t,g,.3*(-1)**s,small=-12)
