"""El reloj de WHO REACHES THE TOP? (ver ../motor/tiempos.mjs). P(n) = pulsos de la competencia, V(n) = pulsos de la vuelta."""
import os,json
Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tiempos.json')))
E,X,FIN,PULSO,V0=Z['E'],Z['X'],Z['FIN'],Z['PULSO'],Z['V0'];P=lambda n:Z['G0']+PULSO*n;V=lambda n:V0+PULSO*n
