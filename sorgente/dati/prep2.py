import pickle,json,numpy as np,math,cv2
from scipy import ndimage as nd
from shapely.geometry import shape,LineString,Polygon,box
from shapely.ops import linemerge,unary_union
B=pickle.load(open('B.pkl','rb')); LON0,LAT0=12.4823,41.8958; KX=111320*math.cos(math.radians(LAT0)); KY=111132
X0,Y0,S=-24000.,-28000.,56000.
def loc(c): c=np.asarray(c,float)[:,:2]; return (c-[LON0,LAT0])*[KX,KY]
# --- DEM 512
n=512; g=S/n
cx=np.array([b[0][:-1].mean(0) for b in B]); base=np.array([b[3]-b[2] for b in B]); a=np.array([b[4] for b in B])
ok=(base>-3)&(base<340)&(a>20); ix=((cx[:,0]-X0)/g).astype(int); iy=((cx[:,1]-Y0)/g).astype(int); ok&=(ix>=0)&(ix<n)&(iy>=0)&(iy<n)
k=iy*n+ix; order=np.lexsort((base[ok],k[ok])); kk=k[ok][order]; bb=base[ok][order]
u,st,ct=np.unique(kk,return_index=True,return_counts=True); med=bb[st+ct//2]
G=np.full(n*n,np.nan); G[u]=med; G=G.reshape(n,n)
# coste e mare
co=[loc([(p['lon'],p['lat']) for p in e['geometry']]) for e in json.load(open('coast.json'))['elements'] if e['type']=='way' and e['tags'].get('place')!='islet']
L=linemerge([LineString(c) for c in co]); L=[L] if L.geom_type=='LineString' else list(L.geoms); L.sort(key=lambda l:-l.length); print('costa',[ (round(l.length),[round(v) for v in l.coords[0]],[round(v) for v in l.coords[-1]]) for l in L[:4]])
N=4096; sc=N/S
def ras(polys):
    im=np.zeros((N,N),np.uint8)
    for r in polys: cv2.fillPoly(im,[np.round((r-[X0,Y0])*sc*16).astype(np.int32)],255,shift=4)
    return im
m=L[0]; c=np.array(m.coords); 
if c[0][1]<c[-1][1]: c=c[::-1]
seaP=np.vstack([[c[0][0],60000],[c[0][0],c[0][1]],c,[c[-1][0],-90000],[-90000,-90000],[-90000,60000]]) if False else np.vstack([c,[c[-1][0]+3000,-90000],[-90000,-90000],[-90000,c[0][1]+9000]])
sea=ras([seaP])
def rings(f):
    s=shape(f['geometry']); P=[s] if s.geom_type=='Polygon' else list(s.geoms); return [loc(p.exterior.coords) for p in P]
idro=json.load(open('idro.json'))['features']; riv=ras([r for f in idro for r in rings(f)]); water=np.maximum(sea,riv)
par=json.load(open('parchi.json'))['features']; park=ras([r for f in par if f['geometry'] for r in rings(f)]); park[water>0]=0
bld=np.zeros((N,N),np.uint8); cv2.fillPoly
for b in B: cv2.fillPoly(bld,[np.round((b[0]-[X0,Y0])*sc*16).astype(np.int32)],255,shift=4)
def sdf(im,rng):
    i=im>127; d=nd.distance_transform_edt(i)-nd.distance_transform_edt(~i); d=cv2.resize(d.astype(np.float32),(N//2,N//2),interpolation=cv2.INTER_AREA)*S/N; return np.clip(d/rng*127+128,0,255).astype(np.uint8)
R=sdf(water,150); Gg=sdf(park,150)
den=cv2.GaussianBlur(cv2.resize(bld,(N//2,N//2),interpolation=cv2.INTER_AREA),(0,0),3.2); den=np.clip(den.astype(np.float32)*1.7,0,255).astype(np.uint8)
rgb=np.dstack([den,Gg,R])[::-1]   # cv2 BGR -> R=acqua G=verde B=densita, nord in alto
cv2.imwrite('out/mappa.png',rgb); import os; print('mappa',os.path.getsize('out/mappa.png')//1024,'KB')
w=cv2.imwrite('out/mappa.webp',rgb,[cv2.IMWRITE_WEBP_QUALITY,92]); print('webp',os.path.getsize('out/mappa.webp')//1024)
# DEM: riempimento multiscala, mare a 0
sd=cv2.resize(sea,(n,n),interpolation=cv2.INTER_AREA)>127; G[sd]=0
W=~np.isnan(G); F=np.where(W,G,0).astype(np.float64); num=np.zeros((n,n));den_=np.zeros((n,n))
for s,w in ((1.2,1),(3,.05),(8,.003),(25,.0001),(80,1e-6)):
    num+=w*nd.gaussian_filter(F,s); den_+=w*nd.gaussian_filter(W.astype(float),s)
Z=num/np.maximum(den_,1e-12); Z[sd]=0; Z=nd.gaussian_filter(Z,.8); Z=np.maximum(Z,0); print('quota',Z.min(),Z.max())
np.save('Z.npy',Z); (Z*50).clip(0,65535).astype('<u2').tofile('out/quota.bin'); pickle.dump((X0,Y0,S,n),open('dom.pkl','wb'))
cv2.imwrite('/tmp/dem.png',(Z[::-1]/Z.max()*255).astype(np.uint8)); cv2.imwrite('/tmp/mappa_s.png',cv2.resize(rgb,(900,900),interpolation=cv2.INTER_AREA))
