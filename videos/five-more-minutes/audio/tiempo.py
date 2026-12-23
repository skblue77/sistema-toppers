"""El reloj de FIVE MORE MINUTES (ver ../motor/tiempos.mjs). P(n) = pulsos de la practica, V(n) = vuelve la luz, R(n) = desde el gol."""
import os,json
Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tiempos.json')))
E,X,FIN,PULSO,S0,V0,R0=(Z[k] for k in('E','X','FIN','PULSO','S0','V0','R0'));P=lambda n:Z['G0']+PULSO*n;V=lambda n:V0+PULSO*n;R=lambda n:R0+PULSO*n
