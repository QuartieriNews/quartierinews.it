import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont
F={}
def font(k):
    if k not in F:
        t=TTFont(f'/home/claude/marchio/font/{k}.ttf'); b=hb.Blob.from_file_path(f'/home/claude/marchio/font/{k}.ttf'); F[k]=(t,hb.Font(hb.Face(b)),t.getGlyphSet(),t['head'].unitsPerEm)
    return F[k]
def testo(k,s,size,x=0,y=0,track=0,mirror=()):
    """tracciato SVG del testo; (x,y)=linea di base a sinistra. Ritorna d, larghezza, (x0,y0,x1,y1)"""
    t,hf,gs,u=font(k); buf=hb.Buffer(); buf.add_str(s); buf.guess_segment_properties(); hb.shape(hf,buf,{'kern':True,'liga':False})
    q=size/u; pen=SVGPathPen(gs,lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')); bp=BoundsPen(gs); cx=x; n=t.getGlyphOrder()
    for i,(g,p) in enumerate(zip(buf.glyph_infos,buf.glyph_positions)):
        T=(q,0,0,-q,cx+p.x_offset*q,y-p.y_offset*q)
        if g.cluster in mirror: T=(-q,0,0,-q,cx+p.x_advance*q,y)
        for pp in (pen,bp): gs[n[g.codepoint]].draw(TransformPen(pp,T))
        cx+=p.x_advance*q+track*size
    return pen.getCommands(),cx-x-track*size,bp.bounds
