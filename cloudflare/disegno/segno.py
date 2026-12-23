import json,math,numpy as np
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
g=json.load(open('geo.json')); C=np.array(g['c']); R=g['R']
G=(np.array(g['gra'])-C)/R; B=(np.array(g['colombo'])-C)/R
def smooth_closed(P,k,n=240):
    # ricampiona per lunghezza e tiene le prime k armoniche
    P=np.r_[P,P[:1]]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,d[-1],1024,endpoint=False)
    z=np.interp(t,d,P[:,0])+1j*np.interp(t,d,P[:,1]); F=np.fft.fft(z); f=np.fft.fftfreq(1024,1/1024); F[np.abs(f)>k]=0; z=np.fft.ifft(F)
    z=z[::1024//n] if 1024%n==0 else np.fft.ifft(F)[np.linspace(0,1023,n).astype(int)]
    return np.c_[z.real,z.imag]
def path(poly):
    out=''
    for ring in [poly.exterior,*poly.interiors]:
        c=np.array(ring.coords); out+='M'+'L'.join(f'{x:.4f} {-y:.4f}' for x,y in c[:-1])+'Z'
    return out
def segno(k=6,w=.27,wt=None,start=(-.075,-.46),end=None,vera=True,cap='flat'):
    wt=wt or w
    ring=smooth_closed(G,k) if vera else np.c_[np.cos(np.linspace(0,2*np.pi,240,endpoint=False)),np.sin(np.linspace(0,2*np.pi,240,endpoint=False))]
    L=LineString(np.r_[ring,ring[:1]]).buffer(w/2,join_style='round')
    end=end or (-.98,-1.42)
    T=LineString([start,end]).buffer(wt/2,cap_style=cap)
    return unary_union([L,T]).simplify(.0012)
if __name__=='__main__':
    V=[('vero k5 .27',dict(k=5)),('vero k9 .27',dict(k=9)),('vero k9 .34',dict(k=9,w=.34)),('geom .27',dict(vera=False)),('geom .34',dict(vera=False,w=.34)),
       ('vero k7 .40',dict(k=7,w=.40)),('vero k7 .34 tondo',dict(k=7,w=.34,cap='round')),('vero fino al mare',dict(k=7,w=.30,end=(-1.357,-1.854))),('vero k3 .36',dict(k=3,w=.36)),('vero k7 .44',dict(k=7,w=.44,end=(-1.02,-1.44)))]
    s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2000 900" width="2000" height="900"><rect width="2000" height="900" fill="#F2C14E"/>'
    for i,(n,a) in enumerate(V):
        x=200+400*(i%5); y=190+440*(i//5)
        s+=f'<g transform="translate({x} {y}) scale(118)"><path d="{path(segno(**a))}" fill="#1D2530" fill-rule="evenodd"/></g><g transform="translate({x+150} {y+190}) scale(11)"><path d="{path(segno(**a))}" fill="#1D2530" fill-rule="evenodd"/></g><text x="{x-150}" y="{y-150}" font-size="17" font-family="Inter">{n}</text>'
    open('prove.svg','w').write(s+'</svg>')
