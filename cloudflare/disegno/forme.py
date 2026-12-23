import json,numpy as np,pathops
from scipy.interpolate import CubicSpline
from segno import G,B,C,R,smooth_closed
from testo import testo,font
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.svgPathPen import SVGPathPen
N=100
ring=smooth_closed(G,7,1024)*[1,-1]            # y verso il basso
def anello(off,n=22):
    P=np.r_[ring,ring[:1]]; t=np.linspace(0,1,len(P)); s=CubicSpline(t,P,bc_type='periodic')
    # normali
    T=s(t,1); T/=np.hypot(*T.T)[:,None]; Nn=np.c_[T[:,1],-T[:,0]]
    if ((P+Nn*.1)[:, :]**2).sum()<(P**2).sum(): Nn=-Nn
    O=P+Nn*off; d=np.r_[0,np.cumsum(np.hypot(*np.diff(O,axis=0).T))]; so=CubicSpline(d/d[-1],O*N,bc_type='periodic') if np.allclose(O[0],O[-1]) else None
    O[-1]=O[0]; so=CubicSpline(d/d[-1],O*N,bc_type='periodic'); u=np.linspace(0,1,n+1); X=so(u); D=so(u,1)/n/3
    return X,D
def disegna(pen,X,D,rev=False):
    idx=range(len(X)-1)
    if not rev:
        pen.moveTo(tuple(X[0])); [pen.curveTo(tuple(X[i]+D[i]),tuple(X[i+1]-D[i+1]),tuple(X[i+1])) for i in idx]
    else:
        pen.moveTo(tuple(X[-1])); [pen.curveTo(tuple(X[i+1]-D[i+1]),tuple(X[i]+D[i]),tuple(X[i])) for i in reversed(idx)]
    pen.closePath()
def coda(pen,a,b,w):
    a,b=np.array(a)*N,np.array(b)*N; d=(b-a)/np.hypot(*(b-a)); n=np.array([-d[1],d[0]])*w*N/2
    q=[a+n,b+n,b-n,a-n]; pen.moveTo(tuple(q[0])); [pen.lineTo(tuple(p)) for p in q[1:]]; pen.closePath()
def Q(w=.36,end=(-.99,1.44),start=(-.075,.46),pezzi=False):
    p=pathops.Path(); pen=p.getPen(); disegna(pen,*anello(w/2)); disegna(pen,*anello(-w/2),rev=True)
    t=pathops.Path(); coda(t.getPen(),start,end,w)
    return pathops.op(p,t,pathops.PathOp.UNION,fix_winding=True)
def d(p,T=(1,0,0,1,0,0),k=1):
    pen=SVGPathPen(None,lambda v:(f'%.{k}f'%v).rstrip('0').rstrip('.') if '.' in f'%.{k}f'%v else str(int(v))); p.draw(TransformPen(pen,T)); return pen.getCommands()
if __name__=='__main__':
    q=Q(); print('Q',q.bounds,len(d(q))); qm=Q(end=(-1.357,1.854)); 
    out={'q':d(q),'qb':q.bounds,'qmare':d(qm),'qmb':qm.bounds}
    # capolettera: altezza anello = da cima maiuscole a base di News
    s=1.0; top=q.bounds[1]; bot=121.0*0+max(anello(.18)[0][:,1]); print('anello y',top,bot)
    H=bot-top; cap=H*.462; size=cap/.7; x0=q.bounds[2]+17
    a,w,b1=testo('bebas','UARTIERI',size,x0,top+cap+2)
    ns=size*.80; nb=bot-1; n,w2,b2=testo('iserif','News',ns,x0+2,nb)
    out['cap']={'u':a,'n':n,'box':[q.bounds[0],top,max(b1[2],b2[2]),q.bounds[3]]}
    # in riga: anello alto quanto le maiuscole +12%, stessa forza dell'asta
    size=250; cap=175; k=cap*1.13/H; yb=0; cy=-cap/2-(top+bot)/2*k
    u,w,b1=testo('bebas','UARTIERI',size,q.bounds[2]*k+10,0); nn,w2,b2=testo('iserif','News',size*.86,b1[2]+size*.17,0)
    out['riga']={'q':d(q,(k,0,0,k,0,cy)),'u':u,'n':nn,'box':[q.bounds[0]*k,cy+top*k,b2[2],cy+q.bounds[3]*k]}
    # mappa
    from shapely.geometry import LineString
    g=LineString(np.r_[G,G[:1]]*[100,-100]).simplify(.35); c=LineString(B*[100,-100]).simplify(.35)
    f=lambda L:'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in L.coords)
    out['gra']=f(g)+'Z'; out['col']=f(c)
    P=json.load(open('/home/claude/quartierinews/quartierinews.it/sorgente/dati/quartieri.json'))['p']
    out['p']=[[i,n,m,round((x-C[0])/R*100,1),round(-(y-C[1])/R*100,1),[z[0] for z in sub]] for i,n,m,x,y,sub in P]
    print(len(out['p']),'quartieri', 'larghezza GRA km',(np.ptp(np.array(json.load(open('geo.json'))['gra']),0)/1000).round(1)); from collections import Counter; print(Counter(m for _,_,m,*_ in out['p']))
    dentro=sum(1 for p in out['p'] if __import__('shapely').geometry.Polygon(G).contains(__import__('shapely').geometry.Point(p[3]/100,-p[4]/100))); print('dentro il Raccordo',dentro)
    json.dump(out,open('forme.json','w'),ensure_ascii=False)
    I,O='#1D2530','#F2C14E'
    b=out['cap']['box']; r=out['riga']['box']
    open('l1.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b[0]-40} {b[1]-40} {b[2]-b[0]+80} {b[3]-b[1]+80}" width="1100"><rect x="-999" y="-999" width="4999" height="4999" fill="{O}"/><g fill="{I}"><path d="{out["q"]}"/><path d="{out["cap"]["u"]}"/><path d="{out["cap"]["n"]}"/></g></svg>')
    open('l2.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{r[0]-40} {r[1]-40} {r[2]-r[0]+80} {r[3]-r[1]+80}" width="1100"><rect x="-999" y="-999" width="4999" height="4999" fill="{O}"/><g fill="{I}"><path d="{out["riga"]["q"]}"/><path d="{out["riga"]["u"]}"/><path d="{out["riga"]["n"]}"/></g></svg>')
