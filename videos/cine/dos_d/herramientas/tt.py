import json,sys
j=json.load(open('tiempos/'+sys.argv[1]+'.json'));E=j['esc']+[j['fin']];T=[]
for a,b in zip(E,E[1:]):T+=[a+(b-a)*.3,a+(b-a)*.85]
print(','.join('%.2f'%x for x in T))
