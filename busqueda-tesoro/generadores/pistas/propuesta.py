"""Documento de propuesta de tarjetas de pistas para los organizadores.
Uso: python3 propuesta.py pistas.json salida.pdf [carpeta_png]"""
import sys, os, io, json, runpy, html
import cairosvg
from pypdf import PdfWriter, PdfReader
HERE=os.path.dirname(os.path.abspath(__file__))
ns=runpy.run_path(os.path.join(HERE,'pistas.py'))
card,inner,wrap,INK,RED,GOLD,GREEN,DGREEN,NOMBRE=(ns[k] for k in ['card','inner','wrap','INK','RED','GOLD','GREEN','DGREEN','NOMBRE'])
F='Fredoka'; FT='Mountains of Christmas'; MUTED='#7a5a52'; PURPLE='#5a2d82'
P=json.load(open(sys.argv[1],encoding='utf-8'))
def page(o): return f'<svg xmlns="http://www.w3.org/2000/svg" width="612pt" height="792pt" viewBox="0 0 612 792"><rect width="612" height="792" fill="#fff"/>{"".join(o)}</svg>'
def band(title, sub):
    o=[f'<rect width="612" height="108" fill="{DGREEN}"/>']
    o+= [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".35"/>' for x,y,r in [(30,20,1.6),(80,70,1.2),(150,30,1.4),(470,24,1.5),(540,80,1.2),(590,40,1.6),(250,90,1),(380,88,1.2)]]
    o.append(f'<text x="306" y="56" text-anchor="middle" font-family="{FT}" font-weight="bold" font-size="34" fill="{GOLD}">{title}</text>')
    o.append(f'<text x="306" y="86" text-anchor="middle" font-family="{F}" font-weight="500" font-size="13" fill="#fff">{sub}</text>')
    o.append('<rect y="108" width="612" height="8" fill="#d62839"/>'+''.join(f'<path d="M{x},108 l8,0 l-8,8 l-8,0 Z" fill="#fff"/>' for x in range(8,620,16)))
    return o
def T(x,y,t,size=12,w=500,fill=INK,anchor='start',fam=F):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{fill}">{html.escape(t)}</text>'
def tipo(p):
    if p.get('cadena'): return f'Cadena {p["cadena"][0]} de {p["cadena"][1]}'
    return 'Falsa' if p.get('falsa') else 'Verdadera'

# Página 1: cómo funcionan
o=band('Tarjetas de pistas','Propuesta para los organizadores de la búsqueda del tesoro')
y=150
o.append(T(56,y,'Cómo funcionan',17,600,RED))
pts=['Cada pista es una frase corta que apunta a un lugar de la casa sin nombrarlo.',
     'Van con las piezas que valen 10 puntos o más (duendes, Santas y premios).',
     'Cada tarjeta la “firma” un personaje del juego. Cualquier personaje puede firmar',
     'cualquier pista, verdadera o falsa, así que la firma no delata nada.',
     'Las pistas falsas llevan a un lugar donde solo hay una galleta.',
     'Solo los organizadores saben cuáles son falsas: lo dice su hoja aparte.',
     'La cadena de pistas lleva un listón dorado (“1 de 3”, “2 de 3”…) y la última',
     'lleva al premio mayor.']
bul=[0,1,2,4,5,6]
for i,t in enumerate(pts):
    y+=21
    if i in bul: o.append(f'<circle cx="62" cy="{y-4}" r="3.2" fill="{RED}"/>')
    o.append(T(74,y,t,12.5))
y+=36
o.append(T(56,y,'Los dos tipos de tarjeta',17,600,RED))
y+=14
for j,(i,lab,desc) in enumerate([(0,'Pista normal','Marco rojo. Verdadera o falsa.'),(4,'Pista de cadena','Marco dorado, numerada.')]):
    x=56+j*258
    o.append(f'<svg x="{x}" y="{y}" width="242" height="161.3" viewBox="0 0 270 180">{inner(card(P[i],i+1,uid=f"p{j}"))}</svg>')
    o.append(T(x+121,y+182,lab,13,600,INK,'middle')); o.append(T(x+121,y+199,desc,11.5,500,MUTED,'middle'))
y+=232
o.append(f'<rect x="56" y="{y}" width="500" height="92" rx="12" fill="#fbe3e5"/>')
o.append(T(74,y+26,'Qué necesitamos de ustedes',13.5,600,RED))
for k,t in enumerate(['En la última página hay una tabla con los ejemplos y filas en blanco.',
                      'Por cada pista: el mensaje, quién la firma, si es verdadera, falsa o de',
                      'cadena, el lugar donde se esconde y qué hay ahí.']):
    o.append(T(74,y+46+k*17,t,12))
o.append(T(306,770,'Tamaño real de cada tarjeta: 9.5 × 6.3 cm. Caben 8 por hoja carta.',10,500,MUTED,'middle'))
pages=[page(o)]

# Página 2: las 8 de ejemplo
o=band('Ejemplos','Así se verían impresas. Los mensajes son solo de ejemplo.')
CW=225; CH=150; x0=(612-2*CW-12)/2; y0=134
for i,p in enumerate(P[:8]):
    r,c=divmod(i,2); x=x0+c*(CW+12); y=y0+r*(CH+6)
    o.append(f'<svg x="{x}" y="{y}" width="{CW}" height="{CH}" viewBox="0 0 270 180">{inner(card(p,i+1,uid=f"e{i}"))}</svg>')
o.append(T(306,770,'La n.º 4 es falsa aunque la firma la galleta; la n.º 8 es verdadera aunque la firma el duende travieso.',10,500,MUTED,'middle'))
pages.append(page(o))

# Página 3: tabla
o=band('Mensajes propuestos','Completen las filas en blanco con sus ideas')
cols=[(40,'N.º'),(66,'Mensaje de la pista'),(256,'Firma'),(338,'Tipo'),(420,'Lugar'),(500,'Qué hay ahí')]
y=146
o.append(f'<rect x="34" y="{y-16}" width="544" height="24" rx="6" fill="{DGREEN}"/>')
o+= [T(x,y,t,10.5,600,'#fff') for x,t in cols]
y+=8
def row(vals, shade):
    global y
    L=wrap(vals[1],9.6,178) if vals[1] else ['']
    nl=max([len(L)]+[len(wrap(v,9.6,74)) for v in vals[2:] if v])
    h=max(30, nl*13+14)
    if shade: o.append(f'<rect x="34" y="{y}" width="544" height="{h}" fill="#fff7ea"/>')
    o.append(f'<line x1="34" y1="{y+h}" x2="578" y2="{y+h}" stroke="#e3d6cb" stroke-width="0.8"/>')
    for cx in [62,252,334,416,496]: o.append(f'<line x1="{cx}" y1="{y}" x2="{cx}" y2="{y+h}" stroke="#eadfd6" stroke-width="0.6"/>')
    o.append(T(40,y+19,vals[0],10,600,RED))
    for j,l in enumerate(L): o.append(T(66,y+19+j*13,l,9.6))
    for (x,_),v in zip(cols[2:],vals[2:]):
        for j,l in enumerate(wrap(v,9.6,74) if v else ['']): o.append(T(x,y+19+j*13,l,9.6,600 if x==338 else 500, PURPLE if x==338 else INK))
    y+=h
for i,p in enumerate(P,1):
    nm=NOMBRE[p['firma']]; nm=nm[0].upper()+nm[1:]
    row([f'{i:02d}',p['texto'],nm,tipo(p),p.get('lugar',''),p.get('esconde','')], i%2==0)
o.append(T(40,y+22,'Sus propuestas',12,600,RED)); y+=30
n=len(P)
while y+30<=752:
    n+=1; row([f'{n:02d}','','','','',''], n%2==0)
o.append(T(306,774,'Firma: galleta, bastón, esfera, reno, muñeco de nieve, duende, Santa o duende travieso. Tipo: verdadera, falsa o cadena.',9,500,MUTED,'middle'))
pages.append(page(o))

w=PdfWriter()
prev=sys.argv[3] if len(sys.argv)>3 else None
for i,s in enumerate(pages):
    w.append(PdfReader(io.BytesIO(cairosvg.svg2pdf(bytestring=s.encode()))))
    if prev: os.makedirs(prev,exist_ok=True); cairosvg.svg2png(bytestring=s.encode(),write_to=f'{prev}/prop{i+1}.png',scale=1.3)
w.write(sys.argv[2]); print('paginas',len(pages))
