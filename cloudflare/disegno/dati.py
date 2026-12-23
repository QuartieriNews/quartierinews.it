import json
from segno import G
from shapely.geometry import Polygon,Point
F=json.load(open('/home/claude/marchio/forme.json')); PG=Polygon(G)
COL={'I':'#8E3B46','II':'#2F5D8A','III':'#4F6B3A','IV':'#A1462F','V':'#6A4C8C','VI':'#A05520','VII':'#23434F','VIII':'#84406F','IX':'#3B7366','X':'#1F6E9C','XI':'#7E5A2E','XII':'#2F6B45','XIII':'#7F6219','XIV':'#9C3F5E','XV':'#4B4F7A'}
ORD=list(COL)
P=sorted([(n,m,x,y,0 if PG.contains(Point(x/100,-y/100)) else 1,i) for i,n,m,x,y,_ in F['p']],key=lambda p:(ORD.index(p[1]),p[0]))
INK,ORO,CR='#1D2530','#F2C14E','#FBF6EC'
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&amp;family=Instrument+Serif:ital@1&amp;family=Inter:wght@400;500;600;700&amp;family=Oswald:wght@700&amp;display=swap">'
BB="font-family: 'Bebas Neue', Impact, sans-serif; font-weight: 400"
IS="font-family: 'Instrument Serif', Georgia, serif; font-style: italic; font-weight: 400"
def q(col=INK,extra=''): return f'<path d="{F["q"]}" fill="{col}"{extra}></path>'
def cap(col=INK,w=None,h=None,style='display: block'):
    b=F['cap']['box']; vb=f'{b[0]-1:.1f} {b[1]-1:.1f} {b[2]-b[0]+2:.1f} {b[3]-b[1]+2:.1f}'; w=w or round(h*(b[2]-b[0])/(b[3]-b[1])); h=h or round(w*(b[3]-b[1])/(b[2]-b[0]))
    return f'<svg width="{w}" height="{h}" viewBox="{vb}" role="img" aria-label="Quartieri News" style="{style}"><g fill="{col}"><path d="{F["q"]}"></path><path d="{F["cap"]["u"]}"></path><path d="{F["cap"]["n"]}"></path></g></svg>'
def riga(col=INK,h=60,style='display: block; flex: none'):
    b=F['riga']['box']; vb=f'{b[0]-1:.1f} {b[1]-1:.1f} {b[2]-b[0]+2:.1f} {b[3]-b[1]+2:.1f}'; w=round(h*(b[2]-b[0])/(b[3]-b[1]))
    return f'<svg width="{w}" height="{h}" viewBox="{vb}" role="img" aria-label="Quartieri News" style="{style}"><g fill="{col}"><path d="{F["riga"]["q"]}"></path><path d="{F["riga"]["u"]}"></path><path d="{F["riga"]["n"]}"></path></g></svg>'
def segno(col=INK,h=120,punto=None,pc=ORO,bg=None,style='display: block; flex: none',r=19,campo=False):
    b=[-190,-218,360,430] if campo else [-116,-125,237,285]
    w=round(h*b[2]/b[3]); dot=''
    if punto:
        dot=(f'<circle cx="{punto[0]}" cy="{punto[1]}" r="{r+8}" fill="{bg}"></circle>' if bg else '')+f'<circle cx="{punto[0]}" cy="{punto[1]}" r="{r}" fill="{pc}"></circle>'
    return f'<svg width="{w}" height="{h}" viewBox="{b[0]} {b[1]} {b[2]} {b[3]}" aria-hidden="true" style="{style}">{q(col)}{dot}</svg>'
def tavola(nome,titolo,w,h,corpo,script='',stile=''):
    open(f'/home/claude/marchio/tela/project/{nome}.dc.html','w').write(f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>{titolo}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONT}
<style>
body{{margin:0}}
a{{color:#1D2530}}a:hover{{color:#1F6E9C}}{stile}
</style>
</helmet>
{corpo}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
{script or "renderVals() { return {}; }"}
}}
</script>
</body>
</html>
''')

def PUNT(z=''): return f'<img src="/_blob/2d3dfce4f53a8858660f4ee789519ecc" alt="" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; pointer-events: none; {z}">'
from shapely.geometry import LineString
from segno import smooth_closed
_r=smooth_closed(G,7,512); _L=LineString(__import__("numpy").r_[_r,_r[:1]]).buffer(.18).union(LineString([(-.075,-.46),(-.99,-1.44)]).buffer(.18,cap_style='flat'))
SU={p[0]:1 if _L.buffer(-.01).contains(Point(p[2]/100,-p[3]/100)) else 0 for p in P}
