import re,sys
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../busqueda-tesoro/personajes/')
ks=['galleta','baston','esfera','reno','muneco','duende','santa','travieso']
out=[]
for k in ks:
    s=open(D+f'personaje-{k}.svg').read()
    s=re.sub(r'<metadata>.*?</metadata>','',s,flags=re.S)
    inner=re.sub(r'^.*?<svg[^>]*>','',s,flags=re.S).rsplit('</svg>',1)[0]
    out.append(f'<symbol id="p-{k}" viewBox="0 0 100 100">{inner}</symbol>')
t=open(sys.argv[1]).read().replace('/*SYMBOLS*/','\n'.join(out))
open(sys.argv[2],'w').write(t)
