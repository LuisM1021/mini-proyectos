import cairosvg, sys, glob, os
d=sys.argv[1]; out=sys.argv[2]
files=sorted(glob.glob(d+'/pieza-*.svg'))+[d+'/tarjeta-ruleta.svg']
svgs=[open(f).read() for f in files]
# compose contact sheet
parts=''; x=0
for i,s in enumerate(svgs):
    inner=s[s.index('>')+1:s.rindex('</svg>')]
    vb='0 0 120 170' if 'tarjeta' in files[i] else '0 0 120 140'
    parts+=f'<svg x="{(i%5)*130}" y="{(i//5)*180}" width="120" height="{170 if "tarjeta" in files[i] else 140}" viewBox="{vb}">{inner}</svg>'
big=f'<svg xmlns="http://www.w3.org/2000/svg" width="650" height="360" style="background:#fff"><rect width="650" height="360" fill="#fff"/>{parts}</svg>'
cairosvg.svg2png(bytestring=big.encode(), write_to=out, scale=2)
