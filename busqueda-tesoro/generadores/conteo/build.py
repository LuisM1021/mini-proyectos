import re,sys
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../personajes/')
ks=['galleta','baston','esfera','reno','muneco','duende','santa','travieso']
out=[]
def sym(path,sid):
    s=open(path).read()
    s=re.sub(r'<metadata>.*?</metadata>','',s,flags=re.S)
    inner=re.sub(r'^.*?<svg[^>]*>','',s,flags=re.S).rsplit('</svg>',1)[0]
    inner=inner.replace('ESF_',sid+'_ESF_')
    return f'<symbol id="{sid}" viewBox="0 0 100 100">{inner}</symbol>'
for k in ks:
    out.append(sym(D+f'personaje-{k}.svg','p-'+k))
    if k!='travieso': out.append(sym(D+f'personaje-{k}-marcado.svg','m-'+k))
t=open(sys.argv[1]).read().replace('/*SYMBOLS*/','\n'.join(out))
open(sys.argv[2],'w').write(t)
