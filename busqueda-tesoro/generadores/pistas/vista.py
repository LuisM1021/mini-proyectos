import sys, json, runpy, os
HERE=os.path.dirname(os.path.abspath(__file__))
ns=runpy.run_path(os.path.join(HERE,'pistas.py'))
card=ns['card']; inner=ns['inner']
P=json.load(open(os.path.join(HERE,'pistas.json'),encoding='utf-8'))
def svg(i): return card(P[i], i+1, uid=f'v{i}').replace('<svg ','<svg role="img" ',1)
variantes=[(0,'Pista normal','Marco rojo. La firma cualquier personaje, y puede ser verdadera o falsa: en la tarjeta no se nota. Solo la hoja de organizadores dice cuáles son falsas.'),
           (4,'Pista de cadena','Marco dorado, listón con “1 de 3” y bolitas que se van llenando. La última dice “¡Última!” y lleva al premio mayor.')]
top=''.join(f'<figure class="v"><div class="art">{svg(i)}</div><figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for i,t,d in variantes)
todas=''.join(f'<div class="art">{svg(i)}</div>' for i in range(len(P)))
html=open(os.path.join(HERE,'vista_tpl.html'),encoding='utf-8').read().replace('%%TOP%%',top).replace('%%ALL%%',todas)
open(os.path.join(HERE,'vista','index.html'),'w',encoding='utf-8').write(html); print('ok vista')
