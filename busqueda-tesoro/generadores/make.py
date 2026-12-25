import os, sys
OUT = sys.argv[1]
INK="#3d2622"; RED="#d62839"; GREEN="#2a7f4f"; DGREEN="#1b5e3b"; GOLD="#f2b134"
CREAM="#fff7ea"; SKIN="#f7c9a3"; CHEEK="#f29a9a"; BROWN="#b8692e"; SNOW="#f6fafd"; WHITE="#ffffff"
def eye(x,y,r=2.8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/><circle cx="{x+0.9}" cy="{y-0.9}" r="{r*0.33:.2f}" fill="#fff"/>'
def cheeks(x1,x2,y,r=2.8):
    return f'<circle cx="{x1}" cy="{y}" r="{r}" fill="{CHEEK}" opacity=".85"/><circle cx="{x2}" cy="{y}" r="{r}" fill="{CHEEK}" opacity=".85"/>'
def star(cx,cy,s,fill=GOLD):
    return f'<path d="M{cx},{cy-s} Q{cx+s*0.18},{cy-s*0.18} {cx+s},{cy} Q{cx+s*0.18},{cy+s*0.18} {cx},{cy+s} Q{cx-s*0.18},{cy+s*0.18} {cx-s},{cy} Q{cx-s*0.18},{cy-s*0.18} {cx},{cy-s} Z" fill="{fill}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
S=f'stroke="{INK}" stroke-linejoin="round" stroke-linecap="round"'

chars = {}

# 1 Galleta de jengibre
lines=[(24,50,76,50),(43,66,35,88),(57,66,65,88)]
g=''
for c,w,er,ex,ey,hr in [(INK,19,0,17,20,19),(BROWN,14,1,14.5,17.5,16.5)]:
    for x1,y1,x2,y2 in lines: g+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    g+=f'<ellipse cx="50" cy="58" rx="{ex}" ry="{ey}" fill="{c}"/><circle cx="50" cy="28" r="{hr}" fill="{c}"/>'
ic=f'fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
g+=f'<path d="M27,44 l3,3 l-3,3 l3,3 l-3,3" {ic}/><path d="M73,44 l-3,3 l3,3 l-3,3 l3,3" {ic}/>'
g+=f'<path d="M30,80 l2.5,2.5 l2.5,-2.5 l2.5,2.5 l2.5,-2.5" {ic}/><path d="M60,80 l2.5,2.5 l2.5,-2.5 l2.5,2.5 l2.5,-2.5" {ic}/>'
g+=f'<path d="M37,17 Q50,10 63,17" {ic}/>'
g+=eye(44,26,2.6)+eye(56,26,2.6)+cheeks(39.5,60.5,31,2.5)
g+=f'<path d="M43.5,32 Q50,37.5 56.5,32" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
g+=f'<path d="M50,45 L42,40.5 L42,49.5 Z M50,45 L58,40.5 L58,49.5 Z" fill="{RED}" {S} stroke-width="1.6"/><circle cx="50" cy="45" r="2.4" fill="{RED}" {S} stroke-width="1.6"/>'
g+=f'<circle cx="50" cy="56" r="3" fill="{GREEN}" {S} stroke-width="1.3"/><circle cx="50" cy="65" r="3" fill="{RED}" {S} stroke-width="1.3"/>'
chars['galleta']=g

# 2 Bastón de caramelo
d="M60,90 L60,40 A14,14 0 0 0 32,40 L32,46"
g=f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="19" stroke-linecap="round"/>'
g+=f'<path d="{d}" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/>'
g+=f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="14" stroke-dasharray="6 6"/>'
g+=f'<path d="M37,30 A9,9 0 0 1 49,28" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
g+=f'<path d="M58,57 L53,69 L56.5,67.5 L58.5,70.5 Z M62,57 L67,69 L63.5,67.5 L61.5,70.5 Z" fill="{GREEN}" {S} stroke-width="1.8"/>'
g+=f'<ellipse cx="52" cy="54" rx="7.5" ry="4.5" transform="rotate(-20 52 54)" fill="{GREEN}" {S} stroke-width="2"/>'
g+=f'<ellipse cx="68" cy="54" rx="7.5" ry="4.5" transform="rotate(20 68 54)" fill="{GREEN}" {S} stroke-width="2"/>'
g+=f'<circle cx="60" cy="56" r="3.6" fill="{DGREEN}" {S} stroke-width="1.8"/>'
g+=star(18,30,5)+star(20,72,4.5)+star(82,74,3.5)
chars['baston']=g

# 3 Esfera navideña
g=f'<circle cx="50" cy="15" r="5" fill="none" stroke="{INK}" stroke-width="2.5"/>'
g+=f'<rect x="42" y="19" width="16" height="10" rx="2" fill="{GOLD}" {S} stroke-width="2.5"/>'
g+=''.join(f'<line x1="{x}" y1="21.5" x2="{x}" y2="26.5" stroke="{INK}" stroke-width="1.1"/>' for x in (46,50,54))
g+=f'<clipPath id="ESF"><circle cx="50" cy="60" r="31"/></clipPath><circle cx="50" cy="60" r="31" fill="{RED}"/>'
zz='M19,76 '+''.join(f'l4,-3.5 l4,3.5 ' for _ in range(8))
g+=f'<g clip-path="url(#ESF)"><rect x="17" y="70" width="66" height="11" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="{zz}" fill="none" stroke="{GREEN}" stroke-width="2" stroke-linejoin="round"/>'
g+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".9"/>' for x,y,r in [(66,38,1.7),(73,46,1.2),(28,62,1.3),(40,87,1.4),(62,88,1.2),(76,62,1.4)])+'</g>'
g+=f'<circle cx="50" cy="60" r="31" fill="none" stroke="{INK}" stroke-width="3"/>'
g+=f'<ellipse cx="37" cy="43" rx="7" ry="3.8" transform="rotate(-35 37 43)" fill="#fff" opacity=".55"/>'
g+=eye(42,54)+eye(58,54)+cheeks(37,63,60)
g+=f'<path d="M44.5,61 Q50,66 55.5,61" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
chars['esfera']=g

# 4 Reno
RB="#a0673a"; TAN="#e2ad72"
g=''
for c,w in [(INK,7),(TAN,3.6)]:
    g+=f'<path d="M39,40 C35,30 31,24 27,13 M31,26 L21,24 M29,19 L34,11 M61,40 C65,30 69,24 73,13 M69,26 L79,24 M71,19 L66,11" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
for cx,rot in [(27,-25),(73,25)]:
    g+=f'<ellipse cx="{cx}" cy="50" rx="10" ry="5.2" transform="rotate({rot} {cx} 50)" fill="{RB}" {S} stroke-width="2.5"/><ellipse cx="{cx}" cy="50" rx="5.5" ry="2.4" transform="rotate({rot} {cx} 50)" fill="#f2b3a0"/>'
g+=f'<ellipse cx="50" cy="57" rx="20" ry="23" fill="{RB}" {S} stroke-width="3"/>'
g+=f'<path d="M44,36 Q50,31 56,36" fill="none" stroke="{TAN}" stroke-width="2.5" stroke-linecap="round"/>'
g+=f'<ellipse cx="50" cy="68" rx="13" ry="10" fill="#ecc9a0" {S} stroke-width="2"/>'
g+=f'<ellipse cx="50" cy="63.5" rx="5.5" ry="4" fill="{INK}"/><ellipse cx="48.4" cy="62.5" rx="1.6" ry="1" fill="#fff"/>'
g+=f'<path d="M46,70.5 Q50,74.5 54,70.5" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
g+=eye(42,51)+eye(58,51)+cheeks(37.5,62.5,59)
g+=f'<path d="M31,77 Q50,87 69,77 L69,85 Q50,95 31,85 Z" fill="{RED}" {S} stroke-width="2.5"/>'
g+=f'<path d="M59,86 L64,98 L71,96 L67,84 Z" fill="{RED}" {S} stroke-width="2.2"/><line x1="61" y1="90" x2="68.5" y2="88" stroke="#fff" stroke-width="1.8"/><line x1="62.6" y1="94" x2="70" y2="92" stroke="#fff" stroke-width="1.8"/>'
g+=f'<circle cx="46" cy="90" r="4.5" fill="{GOLD}" {S} stroke-width="2"/><line x1="44" y1="91.5" x2="48" y2="91.5" stroke="{INK}" stroke-width="1.2"/>'
chars['reno']=g

# 5 Muñeco de nieve
g=f'<circle cx="50" cy="78" r="20" fill="{SNOW}" {S} stroke-width="3"/>'
g+=f'<circle cx="50" cy="75" r="2.6" fill="{INK}"/><circle cx="50" cy="85" r="2.6" fill="{INK}"/>'
g+=f'<circle cx="50" cy="44" r="19" fill="{SNOW}" {S} stroke-width="3"/>'
g+=f'<path d="M34,52 Q40,58 48,58" fill="none" stroke="#c9dbe8" stroke-width="2" stroke-linecap="round"/>'
g+=f'<path d="M32,58 Q50,66 68,58 L68,64 Q50,72 32,64 Z" fill="{GREEN}" {S} stroke-width="2.5"/>'
g+=f'<path d="M59,64 L62,79 L68.5,78 L66,63 Z" fill="{GREEN}" {S} stroke-width="2.2"/><line x1="60" y1="69" x2="66.8" y2="68" stroke="{RED}" stroke-width="2"/><line x1="61" y1="74" x2="67.6" y2="73" stroke="{RED}" stroke-width="2"/>'
g+=f'<path d="M32,32 Q32,12 50,12 Q68,12 68,32 Z" fill="{RED}" {S} stroke-width="3"/>'
g+=f'<rect x="29" y="28" width="42" height="8" rx="4" fill="#fff" {S} stroke-width="2.5"/><circle cx="50" cy="10" r="6" fill="#fff" {S} stroke-width="2.5"/>'
g+=eye(43,42)+eye(57,42)+cheeks(38.5,61.5,50)
g+=f'<path d="M50,46 L64,49 L50,52 Z" fill="#f28c28" {S} stroke-width="1.8"/>'
g+=f'<path d="M43,54.5 Q50,58.5 57,54.5" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
g+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#b9cfe0" stroke-width=".8"/>' for x,y,r in [(16,22,2.2),(84,30,2.6),(14,64,1.8),(86,70,2)])
chars['muneco']=g

# 6 Duende
g=''
for d in ["M31,54 L13,44 L30,68 Z","M69,54 L87,44 L70,68 Z"]:
    g+=f'<path d="{d}" fill="{SKIN}" {S} stroke-width="2.5"/>'
g+=f'<path d="M28,78 L72,78 L73,80 L66,93 L60,83 L54,95 L50,85 L46,95 L40,83 L34,93 L27,80 Z" fill="{RED}" {S} stroke-width="2.5"/>'
g+=f'<circle cx="50" cy="60" r="20" fill="{SKIN}" {S} stroke-width="3"/>'
g+=f'<path d="M28,50 Q33,23 55,14 Q71,8 82,18 Q71,16 64,24 Q70,36 72,50 Z" fill="{GREEN}" {S} stroke-width="3"/>'
g+=f'<circle cx="82" cy="18" r="5" fill="{GOLD}" {S} stroke-width="2.2"/>'
g+=f'<rect x="26" y="44" width="48" height="9" rx="4.5" fill="#fff" {S} stroke-width="2.5"/>'
g+=eye(43,62)+eye(57,62)+cheeks(38,68,2.8 if False else 67.5)
g+=''.join(f'<circle cx="{x}" cy="{y}" r=".8" fill="#c47a4a"/>' for x,y in [(36.5,64),(39,66),(61,64),(63.5,66)])
g+=f'<path d="M44,69 Q50,74.5 56,69" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
g+=f'<circle cx="50" cy="83" r="2.6" fill="{GOLD}" {S} stroke-width="1.4"/>'
chars['duende']=g

# 7 Santa Claus
g=f'<circle cx="50" cy="52" r="17" fill="{SKIN}" {S} stroke-width="3"/>'
g+=f'<path d="M31,53 Q36,62 50,62 Q64,62 69,53 Q75,67 69,78 Q65,90 55,90 Q50,97 45,90 Q35,90 31,78 Q25,67 31,53 Z" fill="#fff" {S} stroke-width="3"/>'
g+=f'<path d="M40,74 Q44,79 42,84 M58,74 Q56,79 58,84 M50,77 L50,86" fill="none" stroke="#d9e3ea" stroke-width="1.8" stroke-linecap="round"/>'
g+=f'<ellipse cx="50" cy="66.5" rx="2.6" ry="1.8" fill="#8a2b2b"/>'
g+=f'<ellipse cx="44" cy="61.5" rx="7" ry="3.6" transform="rotate(12 44 61.5)" fill="#fff" {S} stroke-width="2"/><ellipse cx="56" cy="61.5" rx="7" ry="3.6" transform="rotate(-12 56 61.5)" fill="#fff" {S} stroke-width="2"/>'
g+=f'<circle cx="50" cy="57" r="3.6" fill="#f08a7a" {S} stroke-width="1.8"/>'
g+=f'<path d="M40,51.5 Q43,48 46,51.5 M54,51.5 Q57,48 60,51.5" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
g+=cheeks(38.5,61.5,56,2.6)
g+=f'<path d="M30,42 Q36,16 58,14 Q76,14 80,30 Q72,24 64,26 Q70,34 70,42 Z" fill="{RED}" {S} stroke-width="3"/>'
g+=f'<rect x="27" y="37" width="46" height="9" rx="4.5" fill="#fff" {S} stroke-width="2.5"/><circle cx="80" cy="31" r="6" fill="#fff" {S} stroke-width="2.5"/>'
chars['santa']=g

# 8 Duende travieso (personaje propio)
PUR="#5a2d82"; ORG="#f28c28"
g=f'<rect x="64" y="50" width="13" height="11" rx="1" fill="{GREEN}" {S} stroke-width="2"/><line x1="70.5" y1="50" x2="70.5" y2="61" stroke="{GOLD}" stroke-width="2.2"/>'
g+=f'<path d="M70.5,50 q-5,-5 -6,-1 q1,3 6,1 q5,-5 6,-1 q-1,3 -6,1" fill="{GOLD}" {S} stroke-width="1.3"/>'
g+=f'<path d="M60,64 Q62,58 74,58 Q88,58 90,72 Q92,90 74,91 Q58,91 59,76 Z" fill="#b08452" {S} stroke-width="3"/>'
g+=f'<path d="M64,62 Q74,66 84,62" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/><path d="M70,76 l3,3 M78,70 l2,3 M66,84 l3,2" stroke="#8a6238" stroke-width="1.6" stroke-linecap="round"/>'
for d in ["M32,54 L9,40 L30,68 Z","M68,54 L91,40 L70,68 Z"]:
    g+=f'<path d="{d}" fill="#f3c19b" {S} stroke-width="2.5"/>'
g+=f'<circle cx="50" cy="58" r="20" fill="#f3c19b" {S} stroke-width="3"/>'
g+=f'<path d="M29,43 Q30,22 44,13 Q52,6 42,4 Q62,1 60,16 Q68,28 71,43 Z" fill="{PUR}" {S} stroke-width="3"/>'
g+=f'<rect x="51" y="24" width="8" height="7" fill="#8457b5" {S} stroke-width="1.6" transform="rotate(10 55 27.5)"/>'
g+=f'<circle cx="42" cy="4.5" r="4.5" fill="{ORG}" {S} stroke-width="2"/>'
g+=f'<rect x="27" y="38" width="46" height="8" rx="4" fill="{ORG}" {S} stroke-width="2.5"/>'
g+=f'<path d="M37,47.5 L46,50.5 M63,47.5 L54,50.5" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
g+=f'<path d="M29,55 Q50,49 71,55 L70,64 Q50,59 30,64 Z" fill="#2b2140" {S} stroke-width="2"/>'
g+=f'<path d="M30,57 L22,53 L24,62 Z" fill="#2b2140" {S} stroke-width="1.6"/>'
g+=f'<ellipse cx="42" cy="58" rx="4.6" ry="3.4" fill="#fff"/><ellipse cx="58" cy="58" rx="4.6" ry="3.4" fill="#fff"/><circle cx="44.2" cy="58.4" r="1.9" fill="{INK}"/><circle cx="60.2" cy="58.4" r="1.9" fill="{INK}"/>'
g+=cheeks(37,63,67,2.6)
g+=f'<path d="M42,68.5 Q52,75 60,66.5" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/><path d="M49.5,71.4 L53,71 L52.4,74.2 L50.2,74.2 Z" fill="#fff" {S} stroke-width="1"/>'
chars['travieso']=g

BLUE="#3b7fc4"
MARK = {
 'galleta': (f'<circle cx="50" cy="56" r="3" fill="{GREEN}"', f'<circle cx="50" cy="56" r="3" fill="{BLUE}"', 'el botón de arriba es azul (normal: verde)'),
 'baston': (star(20,72,4.5), star(20,72,4.5,BLUE), 'la estrellita de abajo a la izquierda es azul (normal: dorada)'),
 'esfera': (f'fill="none" stroke="{GREEN}" stroke-width="2" stroke-linejoin="round"', f'fill="none" stroke="{BLUE}" stroke-width="2" stroke-linejoin="round"', 'el zigzag de la franja es azul (normal: verde)'),
 'reno': (f'<circle cx="46" cy="90" r="4.5" fill="{GOLD}"', f'<circle cx="46" cy="90" r="4.5" fill="{BLUE}"', 'el cascabel es azul (normal: dorado)'),
 'muneco': (f'<circle cx="50" cy="85" r="2.6" fill="{INK}"/>', f'<circle cx="50" cy="85" r="2.6" fill="{BLUE}"/>', 'el botón de abajo es azul (normal: negro)'),
 'duende': (f'<circle cx="50" cy="83" r="2.6" fill="{GOLD}"', f'<circle cx="50" cy="83" r="2.6" fill="{BLUE}"', 'el botón del cuello es azul (normal: dorado)'),
 'santa': ('fill="none" stroke="#d9e3ea" stroke-width="1.8"', f'fill="none" stroke="{BLUE}" stroke-width="1.8"', 'las rayitas de la barba son azules (normal: gris claro)'),
}
mchars = {}
for _k,(_a,_b,_t) in MARK.items():
    assert chars[_k].count(_a)==1, _k
    mchars[_k] = chars[_k].replace(_a,_b)

meta = [  # key, nombre, puntos, color marco
 ('galleta','Galleta de jengibre',1,'#b8692e'),
 ('baston','Bastón de caramelo',3,'#d62839'),
 ('esfera','Esfera navideña',3,'#c98a12'),
 ('reno','Reno',5,'#8a5a34'),
 ('muneco','Muñeco de nieve',5,'#3b7fc4'),
 ('duende','Duende',10,'#2a7f4f'),
 ('santa','Santa Claus',15,'#d62839'),
 ('travieso','Duende travieso',20,'#5a2d82'),
]
FONT="Fredoka, 'Baloo 2', 'Arial Rounded MT Bold', Arial, sans-serif"
def charsvg(k):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{chars[k].replace("ESF","ESF_"+k)}</svg>'
COAL='<path d="M30,62 Q26,52 36,50 Q42,42 50,50 Q60,48 58,58 Q66,64 56,70 Q50,78 42,72 Q32,74 30,62 Z" fill="#2e2e33" opacity=".88"/><circle cx="62" cy="72" r="3" fill="#2e2e33" opacity=".85"/><circle cx="27" cy="74" r="2.2" fill="#2e2e33" opacity=".85"/><circle cx="66" cy="54" r="1.6" fill="#2e2e33" opacity=".8"/>'
def tile(k, name, pts, col, marked=False, uid=''):
    bg = f'<rect x="3" y="3" width="114" height="134" rx="12" fill="{CREAM}" stroke="{col}" stroke-width="4"/>'
    bg += f'<rect x="8" y="8" width="104" height="124" rx="8" fill="none" stroke="{col}" stroke-width="1" stroke-dasharray="3 3" opacity=".6"/>'
    bg += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity=".18"/>' for x,y,r in [(18,22,2),(30,14,1.4),(100,108,1.8),(16,100,1.5),(106,60,1.3)])
    body = (mchars if marked else chars)[k].replace('ESF','ESF_'+k+uid)
    ch = f'<g transform="translate(13,12) scale(.94)">{body}</g>'
    if True:
        badge = f'<circle cx="97" cy="21" r="15" fill="{GOLD}" stroke="{INK}" stroke-width="2.5"/><text x="97" y="27" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="{17 if pts<10 else 15}" fill="{INK}">{pts}</text>'
    fs = 10.5 if len(name)<=15 else 8.6
    rib = f'<path d="M10,113 L110,113 L106,120.5 L110,128 L10,128 L14,120.5 Z" fill="{col}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><text x="60" y="124.2" text-anchor="middle" font-family="{FONT}" font-weight="600" font-size="{fs}" fill="#fff">{name}</text>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 140">{bg}{ch}{badge}{rib}</svg>'

def card():
    cx,cy,r=60,84,28
    import math
    cols=[RED,GOLD,"#fff","#3fa56b"]*2
    w=''
    for i in range(8):
        a0=math.radians(-90+i*45); a1=math.radians(-90+(i+1)*45)
        x0,y0=cx+r*math.cos(a0),cy+r*math.sin(a0); x1,y1=cx+r*math.cos(a1),cy+r*math.sin(a1)
        w+=f'<path d="M{cx},{cy} L{x0:.2f},{y0:.2f} A{r},{r} 0 0 1 {x1:.2f},{y1:.2f} Z" fill="{cols[i]}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    w+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>'
    w+=''.join(f'<circle cx="{cx+(r+4.5)*math.cos(math.radians(i*30)):.2f}" cy="{cy+(r+4.5)*math.sin(math.radians(i*30)):.2f}" r="1.8" fill="{GOLD}"/>' for i in range(12))
    w+=f'<circle cx="{cx}" cy="{cy}" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>'
    w+=f'<path d="M{cx-7},{cy-r-11} L{cx+7},{cy-r-11} L{cx},{cy-r+5} Z" fill="{RED}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    bg=f'<rect x="3" y="3" width="114" height="164" rx="12" fill="{DGREEN}" stroke="{GOLD}" stroke-width="4"/><rect x="9" y="9" width="102" height="152" rx="8" fill="none" stroke="{GOLD}" stroke-width="1.2" stroke-dasharray="3 3"/>'
    bg+=''.join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#fff" opacity=".7"/>' for x,y,rr in [(18,20,1.6),(102,22,1.4),(20,140,1.3),(100,146,1.7),(24,92,1.1),(98,100,1.2)])
    t=f'<text x="60" y="27" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="13" fill="#fff">Tarjeta de</text><text x="60" y="42" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="15" fill="{GOLD}">RULETA</text>'
    t+=f'<path d="M22,122 L98,122 L94,130 L98,138 L22,138 L26,130 Z" fill="{RED}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><text x="60" y="134" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="11.5" fill="#fff">¡Vale 1 giro!</text>'
    t+=f'<text x="60" y="153" text-anchor="middle" font-family="{FONT}" font-weight="500" font-size="7.4" fill="#fff">Guárdala para la ronda final</text>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 170">{bg}{t}{w}</svg>'

os.makedirs(OUT, exist_ok=True)
for k,n,p,c in meta:
    open(f'{OUT}/personaje-{k}.svg','w').write(charsvg(k))
    open(f'{OUT}/pieza-{k}.svg','w').write(tile(k,n,p,c))
for k,n,p,c in meta:
    if k in mchars:
        open(f'{OUT}/personaje-{k}-marcado.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mchars[k].replace("ESF","ESF_m"+k)}</svg>')
        open(f'{OUT}/pieza-{k}-marcada.svg','w').write(tile(k,n,p,c,True,'m'))
open(f'{OUT}/pieza-marcada-santa.svg','w').write(tile('santa','Santa Claus',15,'#d62839',True,'m'))
open(f'{OUT}/tarjeta-ruleta.svg','w').write(card())

# preview html
desc = {
 'galleta':'Galletita con glaseado, moño rojo y botones de dulce.',
 'baston':'Bastón a rayas con moño verde y destellos.',
 'esfera':'Esfera roja con carita, franja dorada y brillo.',
 'reno':'Reno con astas, bufanda roja y cascabel. Nariz café, no roja.',
 'muneco':'Muñeco con gorro rojo, bufanda verde y nariz de zanahoria.',
 'duende':'Duende ayudante con gorro verde y cuello de picos.',
 'santa':'Santa sonriente con barba grande y gorro con pompón.',
 'travieso':'Ladrón de regalos con antifaz, gorro morado remendado y costal con un regalo.',
}
cards=''
for i,(k,n,p,c) in enumerate(meta,1):
    cards+=f'<figure class="pz"><div class="art">{tile(k,n,p,c,uid="p")}</div><figcaption><b>{i}. {n}</b><span class="pts">{p} {"punto" if p==1 else "puntos"}</span><span>{desc[k]}</span></figcaption></figure>'
cards+=f'<figure class="pz"><div class="art">{tile("santa","Santa Claus",15,"#d62839",True,"q")}</div><figcaption><b>9. Pieza marcada</b><span class="pts neg">resta 5 puntos</span><span>Mancha de carbón y sello negro de −5. Se puede marcar cualquier personaje; aquí, un Santa.</span></figcaption></figure>'
cards+=f'<figure class="pz card"><div class="art">{card()}</div><figcaption><b>10. Tarjeta de ruleta</b><span class="pts">1 giro</span><span>Se esconden 10 iguales. Cada una da un giro en la ruleta final.</span></figcaption></figure>'
html=open(sys.argv[2]).read().replace('%%CARDS%%',cards)
open(f'{OUT}/index.html','w').write(html)
print('ok')


c=card()
import re
wheel=c[c.index('<path d="M60,84'):c.index('</svg>')]
open(f'{OUT}/rueda.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="26 43 68 76">{wheel}</svg>')
