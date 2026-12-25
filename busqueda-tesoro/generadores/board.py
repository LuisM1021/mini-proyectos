B={'galleta':'cad7ed1da4b49d903130a9b839f0b205','baston':'13981b32e9f8dba55fc4cb39add8f4d9','esfera':'b854bdc7f5bb299481d6da6e0953e404','reno':'17608102832035a5a7e572a62631740f','muneco':'6cac18cd6028842adbefd72a4989067c','duende':'616c29c922250ea3ef046dffe68e404f','santa':'eb9becd52c3c6dc3f14a9eb944ee5e04','travieso':'9fc49ea94056ba1da4cd02d424d902bd','marcado':'04586954190139a701d42c0cfcac1fba','rueda':'98e7da638fa2cca9a18d87aaae26c9e7'}
INK='#3d2622'
items=[
 ('galleta','Galleta de jengibre',1,'#b8692e','Galletita con glaseado, moño rojo y botones de dulce.'),
 ('baston','Bastón de caramelo',3,'#d62839','Bastón a rayas con moño verde y destellos dorados.'),
 ('esfera','Esfera navideña',3,'#c98a12','Esfera roja con carita, franja dorada y brillo.'),
 ('reno','Reno',5,'#8a5a34','Astas, bufanda roja y cascabel. Nariz café, no roja.'),
 ('muneco','Muñeco de nieve',5,'#3b7fc4','Gorro rojo, bufanda verde y nariz de zanahoria.'),
 ('duende','Duende',10,'#2a7f4f','Ayudante con gorro verde, orejas puntiagudas y cuello de picos.'),
 ('santa','Santa Claus',15,'#d62839','Sonriente, con barba grande y gorro con pompón.'),
 ('travieso','Duende travieso',20,'#5a2d82','Ladrón de regalos: antifaz, gorro morado remendado y costal.'),
]
def fig(n,i,img,name,pts,col,desc,ptxt,dark=False):
    badge_bg = '#2e2e33' if dark else '#f2b134'
    badge_fg = '#ffffff' if dark else INK
    return f'''<figure style="margin: 0; display: flex; flex-direction: column; gap: 12px">
<div style="position: relative; aspect-ratio: 120 / 140; border: 5px solid {col}; border-radius: 18px; background: #fff7ea; box-sizing: border-box; padding: 16px 16px 52px">
<img src="/_blob/{B[img]}" alt="{name}" style="display: block; width: 100%; height: 100%; object-fit: contain">
<div style="position: absolute; top: -8px; right: -8px; width: 60px; height: 60px; border-radius: 50%; background: {badge_bg}; border: 3px solid {INK}; box-sizing: border-box; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 26px; color: {badge_fg}">{pts}</div>
<div style="position: absolute; left: 12px; right: 12px; bottom: 12px; height: 34px; border-radius: 17px; background: {col}; border: 2px solid {INK}; box-sizing: border-box; display: flex; align-items: center; justify-content: center; color: #ffffff; font-weight: 600; font-size: 17px">{name}</div>
</div>
<figcaption style="display: flex; flex-direction: column; gap: 2px; font-size: 15px; line-height: 1.4; color: #6b4a42">
<b style="font-size: 20px; font-weight: 600; color: {INK}">{i}. {n}</b>
<span style="font-weight: 600; color: #b81f30">{ptxt}</span>
<span>{desc}</span>
</figcaption>
</figure>'''
figs=''.join(fig(n,i,k,n,p,c,d,f"{p} {'punto' if p==1 else 'puntos'}") for i,(k,n,p,c,d) in enumerate(items,1))
figs+=fig('Pieza marcada',9,'marcado','Santa Claus','−5','#d62839','Mancha de carbón y sello negro. Cualquier personaje puede ir marcado.','Resta 5 puntos',True)
figs+=f'''<figure style="margin: 0; display: flex; flex-direction: column; gap: 12px">
<div style="position: relative; aspect-ratio: 120 / 170; border: 5px solid #f2b134; border-radius: 18px; background: #1b5e3b; box-sizing: border-box; padding: 18px 16px; display: flex; flex-direction: column; align-items: center; gap: 8px">
<div style="text-align: center; color: #ffffff; font-weight: 700; font-size: 20px; line-height: 1.1">Tarjeta de<br><span style="color: #f2b134; font-size: 26px">RULETA</span></div>
<img src="/_blob/{B['rueda']}" alt="Ruleta" style="display: block; width: 78%; flex: 1 1 auto; min-height: 0; object-fit: contain">
<div style="width: 100%; height: 34px; border-radius: 17px; background: #d62839; border: 2px solid {INK}; box-sizing: border-box; display: flex; align-items: center; justify-content: center; color: #ffffff; font-weight: 700; font-size: 17px">¡Vale 1 giro!</div>
<div style="color: #ffffff; font-size: 13px">Guárdala para la ronda final</div>
</div>
<figcaption style="display: flex; flex-direction: column; gap: 2px; font-size: 15px; line-height: 1.4; color: #6b4a42">
<b style="font-size: 20px; font-weight: 600; color: {INK}">10. Tarjeta de ruleta</b>
<span style="font-weight: 600; color: #b81f30">1 giro</span>
<span>Se esconden 10 iguales. Cada una da un giro en la ronda final.</span>
</figcaption>
</figure>'''
html=f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Personajes para aprobar</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&amp;family=Mountains+of+Christmas:wght@700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#b81f30}}a:hover{{color:#8a1622}}
</style>
</helmet>
<div style="width: 1440px; min-height: 1380px; box-sizing: border-box; background: #fffaf2; font-family: Fredoka, 'Baloo 2', sans-serif; color: {INK}">
<header style="background: #1b5e3b; color: #ffffff; padding: 44px 56px 40px; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 10px">
<h1 style="margin: 0; font-family: 'Mountains of Christmas', Fredoka, serif; font-weight: 700; font-size: 60px; line-height: 1.05; color: #f2b134">Personajes de la búsqueda del tesoro</h1>
<p style="margin: 0; max-width: 900px; font-size: 19px; line-height: 1.4">Diseños para aprobar. Con estos mismos se arman las hojas para imprimir y recortar, la ruleta en pantalla y los resúmenes.</p>
</header>
<div style="height: 14px; background: repeating-linear-gradient(-45deg, #d62839 0 14px, #ffffff 14px 28px)"></div>
<main style="padding: 44px 56px; display: flex; flex-direction: column; gap: 32px">
<div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 40px 28px; align-items: start">
{figs}
</div>
<p style="margin: 0; padding: 16px 20px; border-radius: 14px; background: #fbe3e5; font-size: 17px; line-height: 1.45"><b style="color: #b81f30">Todos son diseños propios.</b> El duende travieso no se parece a ningún personaje conocido, y el reno lleva nariz café para no copiar a ninguno famoso.</p>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1380}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('/home/user/canvas/project/Main.dc.html','w').write(html)
import json
json.dump({"v":3,"createdOnFiles":{"v":1,"at":"2026-12-23T23:40:00Z"},"title":"Personajes de la búsqueda del tesoro","launch":{"view":"canvas"},"pages":[],"boards":{"Main.dc.html":{"x":0,"y":0,"w":1440,"h":1380,"title":"Personajes para aprobar"}},"order":["Main.dc.html"],"notes":{},"designSystems":[]},open('/home/user/canvas/project/canvas.json','w'),ensure_ascii=False)
print(len(html))
