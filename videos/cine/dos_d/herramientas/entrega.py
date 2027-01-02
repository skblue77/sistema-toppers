# python3 entrega.py NUM : copia el bloque "## NUM." de textos/resto.md a TEXTOS.md (una vez), con la duracion y el K de la cancion
import sys,re,json
n=sys.argv[1];T='/mnt/project-files/estilo-cine/entregados/enero/TEXTOS.md';s=open('/home/user/obra/ene/textos/resto.md').read();b=re.search(rf'^## {n}\. .*?(?=^## |\Z)',s,re.S|re.M).group(0).strip();d=sys.argv[2];b=b.replace('.mp4`.','.mp4` ('+d+' s).',1)
t=open(T).read().rstrip()
if f'## {n}. ' not in t:open(T,'w').write(t+'\n\n'+b+'\n')
print(b)
