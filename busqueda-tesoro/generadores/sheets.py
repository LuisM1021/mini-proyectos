import sys, runpy, io, cairosvg
from pypdf import PdfWriter, PdfReader
ns = runpy.run_path('/home/user/gen/make.py', run_name='m') if False else None
sys_argv=sys.argv[:]; sys.argv=['make.py','/tmp/gen_out','/home/user/gen/tpl.html']
ns = runpy.run_path('/home/user/gen/make.py')
sys.argv=sys_argv
tile, card, INK, FONT = ns['tile'], ns['card'], ns['INK'], ns['FONT']
M={k:(n,p,c) for k,n,p,c in ns['meta']}
def T(k,marked=False): n,p,c=M[k]; return ('tile',k,n,p,c,marked)
import random
rng=random.Random(2026)
MK={'galleta':10,'baston':4,'esfera':4,'reno':2,'muneco':2,'duende':1,'santa':1}
NORMAL={'galleta':100,'baston':30,'esfera':30,'reno':15,'muneco':15,'duende':8,'santa':4,'travieso':3}
def run(k):
    xs=[T(k)]*NORMAL[k]+[T(k,True)]*MK.get(k,0)
    rng.shuffle(xs); return xs
S_items=run('galleta')
M_items=run('baston')+run('esfera')
L_items=run('reno')+run('muneco')+run('duende')
XL_items=run('santa')+run('travieso')
C_items=[('card',)]*10
classes=[ # name, items, cols, rows, cellw, cellh, label
 ('Galletas de jengibre (1 punto)',S_items,7,8,79.2,90,'s'),
 ('Bastones y esferas (3 puntos)',M_items,6,6,92.4,107.8,'m'),
 ('Renos, muñecos de nieve y duendes',L_items,5,5,110.88,129.36,'l'),
 ('Santas y duendes traviesos',XL_items,3,3,184.8,215.6,'xl'),
 ('Tarjetas de ruleta',C_items,4,3,138.6,196.35,'c'),
]
pages=[]
for label,items,cols,rows,w,h,key in classes:
    per=cols*rows
    chunks=[items[i:i+per] for i in range(0,len(items),per)]
    for ch in chunks: pages.append((label,ch,cols,rows,w,h))
N=len(pages)
def inner(svg):
    return svg[svg.index('>')+1:svg.rindex('</svg>')]
uid=0
def sheet(idx,label,ch,cols,rows,w,h):
    global uid
    x0=(612-cols*w)/2; y0=46
    used_rows=(len(ch)+cols-1)//cols
    out=[f'<rect width="612" height="792" fill="#fff"/>']
    out.append(f'<text x="{x0}" y="32" font-family="Mountains of Christmas" font-weight="bold" font-size="17" fill="#b81f30">Búsqueda del tesoro navideña</text>')
    out.append(f'<text x="{612-x0}" y="31" text-anchor="end" font-family="Fredoka" font-weight="600" font-size="9.5" fill="{INK}">Hoja {idx} de {N} · {label}</text>')
    for i,it in enumerate(ch):
        r,c=divmod(i,cols); x=x0+c*w; y=y0+r*h
        uid+=1
        if it[0]=='tile':
            _,k,n,p,col,mk=it
            s=tile(k,n,p,col,mk,uid=f'u{uid}'); vb='0 0 120 140'
        else:
            s=card(); vb='0 0 120 170'
        pad=4
        out.append(f'<svg x="{x+pad:.2f}" y="{y+pad:.2f}" width="{w-2*pad:.2f}" height="{h-2*pad:.2f}" viewBox="{vb}" preserveAspectRatio="xMidYMid meet">{inner(s)}</svg>')
    # cut lines across used area
    gw=cols*w; gh=used_rows*h
    dash='stroke="#9a8f8a" stroke-width="0.6" stroke-dasharray="3 2.5"'
    for c in range(cols+1):
        out.append(f'<line x1="{x0+c*w:.2f}" y1="{y0-8}" x2="{x0+c*w:.2f}" y2="{y0+gh+8}" {dash}/>')
    for r in range(used_rows+1):
        out.append(f'<line x1="{x0-8}" y1="{y0+r*h:.2f}" x2="{x0+gw+8}" y2="{y0+r*h:.2f}" {dash}/>')
    if y0+gh+26<=770: out.append(f'<text x="306" y="{y0+gh+26}" text-anchor="middle" font-family="Fredoka" font-weight="500" font-size="9" fill="#7a5a52">Corta por las líneas punteadas, primero las largas de lado a lado.</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="612pt" height="792pt" viewBox="0 0 612 792">{"".join(out)}</svg>'

def cover():
    rows=[(M[k][0],str(M[k][1]),str(NORMAL[k]+MK.get(k,0))) for k in NORMAL]+[('Tarjetas de ruleta','1 giro','10')]
    o=['<rect width="612" height="792" fill="#fff"/>','<rect x="0" y="0" width="612" height="150" fill="#1b5e3b"/>']
    o+= [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".35"/>' for x,y,r in [(40,30,2),(90,110,1.6),(160,40,1.4),(470,30,2),(540,100,1.6),(580,50,1.3),(300,20,1.2)]]
    o.append(f'<text x="306" y="78" text-anchor="middle" font-family="Mountains of Christmas" font-weight="bold" font-size="40" fill="#f2b134">Búsqueda del tesoro navideña</text>')
    o.append(f'<text x="306" y="112" text-anchor="middle" font-family="Fredoka" font-weight="500" font-size="15" fill="#fff">Hojas para imprimir y recortar</text>')
    o.append('<rect x="0" y="150" width="612" height="10" fill="#d62839"/>')
    y=200
    o.append(f'<text x="72" y="{y}" font-family="Fredoka" font-weight="600" font-size="15" fill="{INK}">Qué trae este archivo</text>')
    y+=26
    o.append(f'<text x="72" y="{y}" font-family="Fredoka" font-weight="600" font-size="11" fill="#7a5a52">Pieza</text><text x="400" y="{y}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="11" fill="#7a5a52">Puntos</text><text x="520" y="{y}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="11" fill="#7a5a52">Cantidad</text>')
    for n,p,q in rows:
        y+=24
        o.append(f'<line x1="72" y1="{y-16}" x2="540" y2="{y-16}" stroke="#eadfd6" stroke-width="0.8"/>')
        o.append(f'<text x="72" y="{y}" font-family="Fredoka" font-weight="500" font-size="12.5" fill="{INK}">{n}</text><text x="400" y="{y}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="12.5" fill="#b81f30">{p}</text><text x="520" y="{y}" text-anchor="middle" font-family="Fredoka" font-weight="500" font-size="12.5" fill="{INK}">{q}</text>')
    y+=44
    o.append(f'<text x="72" y="{y}" font-family="Fredoka" font-weight="600" font-size="15" fill="{INK}">Antes de imprimir</text>')
    tips=['Imprime a tamaño real (100 %), sin "ajustar a la página".',
          'Si puedes, usa cartulina o papel grueso: aguanta mejor y no se transparenta.',
          f'Son {N} hojas de piezas, cada tamaño en sus propias hojas.',
          'La última hoja es solo para organizadores: guárdala aparte.',
          'Corta primero las líneas largas de lado a lado y luego cada tira.']
    for t in tips:
        y+=22
        o.append(f'<circle cx="78" cy="{y-4}" r="3" fill="#d62839"/><text x="90" y="{y}" font-family="Fredoka" font-weight="500" font-size="12" fill="{INK}">{t}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="612pt" height="792pt" viewBox="0 0 612 792">{"".join(o)}</svg>'

def organizers():
    MARK=ns['MARK']
    o=['<rect width="612" height="792" fill="#fff"/>','<rect x="0" y="0" width="612" height="104" fill="#5a2d82"/>']
    o.append(f'<text x="306" y="50" text-anchor="middle" font-family="Mountains of Christmas" font-weight="bold" font-size="30" fill="#f2b134">Solo organizadores</text>')
    o.append(f'<text x="306" y="78" text-anchor="middle" font-family="Fredoka" font-weight="500" font-size="12.5" fill="#fff">No la muestres a los jugadores. Explica cómo reconocer las piezas marcadas.</text>')
    y=130
    for t in ['Algunas piezas tienen un detalle en azul que las normales no tienen. Se ven casi iguales,',
              'así que nadie las evita al buscar. En el conteo, revisa cada pieza: cada marcada resta 5 puntos.']:
        o.append(f'<text x="56" y="{y}" font-family="Fredoka" font-weight="500" font-size="11.5" fill="{INK}">{t}</text>'); y+=17
    y+=8
    o.append(f'<text x="56" y="{y}" font-family="Fredoka" font-weight="600" font-size="10" fill="#7a5a52">Normal</text><text x="128" y="{y}" font-family="Fredoka" font-weight="600" font-size="10" fill="#7a5a52">Marcada</text><text x="210" y="{y}" font-family="Fredoka" font-weight="600" font-size="10" fill="#7a5a52">Cómo reconocerla</text><text x="556" y="{y}" text-anchor="end" font-family="Fredoka" font-weight="600" font-size="10" fill="#7a5a52">Cuántas</text>')
    y+=8
    total=0
    for k in ['galleta','baston','esfera','reno','muneco','duende','santa']:
        n,p,c=M[k]
        a=inner(tile(k,n,p,c,False,uid='on'+k)); b=inner(tile(k,n,p,c,True,uid='om'+k))
        o.append(f'<svg x="56" y="{y}" width="60" height="70" viewBox="0 0 120 140">{a}</svg><svg x="128" y="{y}" width="60" height="70" viewBox="0 0 120 140">{b}</svg>')
        o.append(f'<text x="210" y="{y+32}" font-family="Fredoka" font-weight="600" font-size="12.5" fill="{INK}">{n}</text><text x="210" y="{y+49}" font-family="Fredoka" font-weight="500" font-size="11.5" fill="#3b7fc4">{MARK[k][2][0].upper()+MARK[k][2][1:]}</text>')
        o.append(f'<text x="556" y="{y+40}" text-anchor="end" font-family="Fredoka" font-weight="600" font-size="13" fill="#b81f30">{MK[k]}</text>')
        o.append(f'<line x1="56" y1="{y+76}" x2="556" y2="{y+76}" stroke="#eadfd6" stroke-width="0.8"/>')
        total+=MK[k]; y+=82
    o.append(f'<text x="56" y="{y+12}" font-family="Fredoka" font-weight="600" font-size="12" fill="{INK}">Total: {total} piezas marcadas, mezcladas entre las normales de su tipo.</text><text x="56" y="{y+29}" font-family="Fredoka" font-weight="500" font-size="11.5" fill="{INK}">El duende travieso nunca va marcado.</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="612pt" height="792pt" viewBox="0 0 612 792">{"".join(o)}</svg>'

out=sys.argv[1]; prevdir=sys.argv[2] if len(sys.argv)>2 else None
w=PdfWriter()
svgs=[cover()]+[sheet(i+1,*pg) for i,pg in enumerate(pages)]+[organizers()]
for i,s in enumerate(svgs):
    w.append(PdfReader(io.BytesIO(cairosvg.svg2pdf(bytestring=s.encode()))))
    if prevdir: cairosvg.svg2png(bytestring=s.encode(), write_to=f'{prevdir}/p{i}.png', scale=1.4)
w.write(out); print('pages',len(svgs))
