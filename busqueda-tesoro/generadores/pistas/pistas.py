"""Tarjetas de pistas para la búsqueda del tesoro.
Uso: python3 pistas.py pistas.json salida.pdf [carpeta_png]
Cada pista en el JSON: texto, firma (galleta, baston, esfera, reno, muneco, duende, santa, travieso),
opcional: cadena [n, total], falsa true, lugar y esconde (solo salen en la hoja de organizadores).
Necesita cairosvg, pypdf, Pillow y las fuentes Fredoka y Mountains of Christmas instaladas."""
import sys, os, io, json, runpy, subprocess, tempfile, html
import cairosvg
from pypdf import PdfWriter, PdfReader
from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
_argv = sys.argv[:]
sys.argv = ['make.py', tempfile.mkdtemp(), os.path.join(HERE, '..', 'tpl.html')]
NS = runpy.run_path(os.path.join(HERE, '..', 'make.py'))
sys.argv = _argv
chars, INK, RED, GREEN, DGREEN, GOLD, CREAM = (NS[k] for k in ['chars','INK','RED','GREEN','DGREEN','GOLD','CREAM'])
MUTED = '#7a5a52'; CHAIN = '#c98a12'
F = "Fredoka"; FT = "Mountains of Christmas"
NOMBRE = {'galleta':'la galleta de jengibre','baston':'el bastón de caramelo','esfera':'la esfera navideña',
          'reno':'el reno','muneco':'el muñeco de nieve','duende':'el duende','santa':'Santa','travieso':'el duende travieso'}

def fontfile(q):
    return subprocess.run(['fc-match','-f','%{file}',q],capture_output=True,text=True).stdout
MEASURE = {}
def width(t, size):
    if size not in MEASURE: MEASURE[size] = ImageFont.truetype(fontfile('Fredoka:weight=600'), size*10)
    return MEASURE[size].getlength(t)/10

def wrap(t, size, maxw):
    lines, cur = [], ''
    for w in t.split():
        c = (cur+' '+w).strip()
        if width(c, size) <= maxw or not cur: cur = c
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def fit(t, maxw, maxh):
    for size in [19,18,17,16,15,14,13,12,11]:
        L = wrap('“'+t+'”', size, maxw)
        if len(L)*size*1.22 <= maxh and all(width(l,size)<=maxw for l in L): return size, L
    return 11, wrap('“'+t+'”', 11, maxw)

def holly(x, y, s=1):
    leaf = f'M0,0 Q6,-7 14,-3 Q11,-1 13,3 Q6,5 0,0 Z'
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="{leaf}" transform="rotate(-25)" fill="{GREEN}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
            f'<path d="{leaf}" transform="scale(-1,1) rotate(-25)" fill="{GREEN}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
            + ''.join(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{RED}" stroke="{INK}" stroke-width="1"/>' for cx,cy in [(-2.5,1.5),(2.5,1.5),(0,-2)])
            + '</g>')

def card(p, num, uid=''):
    k = p['firma']; chain = p.get('cadena')
    col = CHAIN if chain else RED
    o = [f'<rect x="3" y="3" width="264" height="174" rx="14" fill="{CREAM}" stroke="{col}" stroke-width="4"/>',
         f'<rect x="9" y="9" width="252" height="162" rx="10" fill="none" stroke="{col}" stroke-width="1" stroke-dasharray="3 3" opacity=".6"/>']
    o += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity=".18"/>' for x,y,r in [(20,20,2),(34,14,1.4),(250,160,1.8),(232,166,1.3),(90,164,1.5),(256,84,1.2)]]
    # medallón con el personaje que firma
    o.append(f'<circle cx="52" cy="84" r="38" fill="#fff" stroke="{col}" stroke-width="3"/>'
             f'<circle cx="52" cy="84" r="33" fill="none" stroke="{col}" stroke-width="1" stroke-dasharray="2 3" opacity=".7"/>')
    o.append(f'<g transform="translate(19,51) scale(.66)">{chars[k].replace("ESF","ESF_"+k+uid)}</g>')
    o.append(holly(52, 44, 1.05))
    o.append(f'<text x="52" y="146" text-anchor="middle" font-family="{F}" font-weight="500" font-size="8.5" fill="{MUTED}">N.º {num:02d}</text>')
    # título
    o.append(f'<text x="100" y="40" font-family="{FT}" font-weight="700" font-size="30" fill="{col if chain else RED}">Pista</text>')
    if chain:
        n, tot = chain
        lab = f'{n} de {tot}' if n < tot else f'¡Última! {n} de {tot}'
        wd = width(lab, 10)+24; x1 = 258-wd
        o.append(f'<path d="M{x1},20 L258,20 L253,29 L258,38 L{x1},38 L{x1+5},29 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
                 f'<text x="{x1+wd/2+1:.1f}" y="33" text-anchor="middle" font-family="{F}" font-weight="700" font-size="10" fill="{INK}">{lab}</text>')
        st = ''.join(f'<circle cx="{170+i*12 - (tot-1)*6 + 6}" cy="48" r="3.6" fill="{GOLD if i<n else "#fff"}" stroke="{INK}" stroke-width="1.2"/>' for i in range(tot))
        o.append(f'<g transform="translate({258-wd/2-176-6:.1f},0)">{st}</g>')
    else:
        o.append(holly(232, 28, 1.1))
    # mensaje
    size, L = fit(p['texto'], 148, 76)
    lh = size*1.22; y0 = 100 - (len(L)-1)*lh/2 + size*0.35
    for i, l in enumerate(L):
        o.append(f'<text x="178" y="{y0+i*lh:.1f}" text-anchor="middle" font-family="{F}" font-weight="600" font-size="{size}" fill="{INK}">{html.escape(l)}</text>')
    o.append(f'<line x1="118" y1="140" x2="238" y2="140" stroke="{col}" stroke-width="1" stroke-dasharray="1 3" stroke-linecap="round"/>')
    firma = p.get('firma_texto') or ('Firma: ' + NOMBRE[k])
    o.append(f'<text x="178" y="155" text-anchor="middle" font-family="{F}" font-weight="500" font-size="10" fill="{MUTED}">{html.escape(firma)}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 180">{"".join(o)}</svg>'

def inner(svg): return svg[svg.index('>')+1:svg.rindex('</svg>')]

COLS, ROWS, W, H = 2, 4, 270, 180
def sheet(cards, idx, total):
    x0 = (612-COLS*W)/2; y0 = 46
    o = ['<rect width="612" height="792" fill="#fff"/>',
         f'<text x="{x0}" y="32" font-family="{FT}" font-weight="bold" font-size="17" fill="#b81f30">Búsqueda del tesoro navideña</text>',
         f'<text x="{612-x0}" y="31" text-anchor="end" font-family="{F}" font-weight="600" font-size="9.5" fill="{INK}">Pistas · hoja {idx} de {total}</text>']
    for i, s in enumerate(cards):
        r, c = divmod(i, COLS); x = x0+c*W; y = y0+r*H; pad = 5
        o.append(f'<svg x="{x+pad}" y="{y+pad}" width="{W-2*pad}" height="{H-2*pad}" viewBox="0 0 270 180">{inner(s)}</svg>')
    rows = (len(cards)+COLS-1)//COLS
    dash = 'stroke="#9a8f8a" stroke-width="0.6" stroke-dasharray="3 2.5"'
    for c in range(COLS+1): o.append(f'<line x1="{x0+c*W}" y1="{y0-8}" x2="{x0+c*W}" y2="{y0+rows*H+8}" {dash}/>')
    for r in range(rows+1): o.append(f'<line x1="{x0-8}" y1="{y0+r*H}" x2="{x0+COLS*W+8}" y2="{y0+r*H}" {dash}/>')
    o.append(f'<text x="306" y="{min(y0+rows*H+24, 784)}" text-anchor="middle" font-family="{F}" font-weight="500" font-size="9" fill="{MUTED}">Corta por las líneas punteadas, primero las largas de lado a lado.</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="612pt" height="792pt" viewBox="0 0 612 792">{"".join(o)}</svg>'

def organizers(P):
    pages, o, y = [], None, 0
    def start():
        o = ['<rect width="612" height="792" fill="#fff"/>','<rect width="612" height="96" fill="#5a2d82"/>',
             f'<text x="306" y="48" text-anchor="middle" font-family="{FT}" font-weight="bold" font-size="30" fill="{GOLD}">Pistas · solo organizadores</text>',
             f'<text x="306" y="74" text-anchor="middle" font-family="{F}" font-weight="500" font-size="12" fill="#fff">Dónde va cada pista y qué hay al llegar. No la muestres a los jugadores.</text>']
        o += [f'<text x="{x}" y="126" font-family="{F}" font-weight="600" font-size="10" fill="{MUTED}">{t}</text>' for x,t in [(46,'N.º'),(82,'Pista'),(312,'Lugar'),(452,'Qué hay ahí')]]
        return o, 126
    o, y = start()
    for i, p in enumerate(P, 1):
        tag = 'Falsa' if p.get('falsa') else (f'Cadena {p["cadena"][0]} de {p["cadena"][1]}' if p.get('cadena') else '')
        L = wrap(p['texto'], 10.5, 214)
        LL = wrap(p.get('lugar',''), 10.5, 126); LE = wrap(p.get('esconde',''), 10.5, 112)
        h = max(len(L) + (1 if tag else 0), len(LL), len(LE))*14 + 10
        if y + h + 24 > 770:
            pages.append(o); o, y = start()
        o.append(f'<line x1="46" y1="{y+8}" x2="566" y2="{y+8}" stroke="#eadfd6" stroke-width="0.8"/>')
        yy = y + 24
        o.append(f'<text x="46" y="{yy}" font-family="{F}" font-weight="600" font-size="11" fill="#b81f30">{i:02d}</text>')
        for j, l in enumerate(L):
            o.append(f'<text x="82" y="{yy+j*14}" font-family="{F}" font-weight="500" font-size="10.5" fill="{INK}">{html.escape(l)}</text>')
        if tag:
            o.append(f'<text x="82" y="{yy+len(L)*14}" font-family="{F}" font-weight="600" font-size="9.5" fill="#5a2d82">{tag}</text>')
        for j, l in enumerate(LL): o.append(f'<text x="312" y="{yy+j*14}" font-family="{F}" font-weight="600" font-size="10.5" fill="{INK}">{html.escape(l)}</text>')
        for j, l in enumerate(LE): o.append(f'<text x="452" y="{yy+j*14}" font-family="{F}" font-weight="500" font-size="10.5" fill="{INK}">{html.escape(l)}</text>')
        y += h
    pages.append(o)
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="612pt" height="792pt" viewBox="0 0 612 792">{"".join(x)}</svg>' for x in pages]

if __name__ == '__main__':
    P = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]
    prev = sys.argv[3] if len(sys.argv) > 3 else None
    cards = [card(p, i+1, uid=f'c{i}') for i, p in enumerate(P)]
    per = COLS*ROWS; chunks = [cards[i:i+per] for i in range(0, len(cards), per)]
    pages = [sheet(ch, i+1, len(chunks)) for i, ch in enumerate(chunks)] + organizers(P)
    w = PdfWriter()
    for i, s in enumerate(pages):
        w.append(PdfReader(io.BytesIO(cairosvg.svg2pdf(bytestring=s.encode()))))
        if prev: os.makedirs(prev, exist_ok=True); cairosvg.svg2png(bytestring=s.encode(), write_to=f'{prev}/pag{i+1}.png', scale=1.5)
    if prev:
        for i, s in enumerate(cards): open(f'{prev}/pista-{i+1:02d}.svg','w').write(s)
    w.write(out); print('paginas', len(pages), 'pistas', len(P))
