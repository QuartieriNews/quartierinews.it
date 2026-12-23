import pickle,json,numpy as np,math,cv2,os,shutil
from shapely.geometry import Polygon,LineString
from shapely.ops import linemerge
B=pickle.load(open('B.pkl','rb')); X0,Y0,S,_=pickle.load(open('dom.pkl','rb')); LON0,LAT0=12.4823,41.8958; KX=111320*math.cos(math.radians(LAT0)); KY=111132
rng=np.random.default_rng(5)
# --- scatole
sel=[i for i,b in enumerate(B) if b[4]>55]
imp=np.array([B[i][4]*max(B[i][2],3)*rng.uniform(.25,1.6) for i in sel]); sel=np.array(sel)[np.argsort(-imp)][:200000]
R=np.zeros(len(sel),dtype=[('x','<u2'),('y','<u2'),('w','u1'),('l','u1'),('a','u1'),('h','u1')])
fill=[]
for j,i in enumerate(sel):
    r=B[i][0]; (cx,cy),(w,l),an=cv2.minAreaRect(r[:-1]); f=B[i][4]/max(w*l,1); fill.append(f)
    k=math.sqrt(min(1,max(f,.35))); w*=k; l*=k
    an=an%180
    if an>=90: an-=90; w,l=l,w
    R[j]=(np.clip((cx-X0)/S*65535,0,65535),np.clip((cy-Y0)/S*65535,0,65535),np.clip(math.sqrt(w/400)*255,2,255),np.clip(math.sqrt(l/400)*255,2,255),an/90*255,np.clip(B[i][2]*2,2,255))
shutil.rmtree('out/t',ignore_errors=True); os.makedirs('out/t')
for c in range(4): R[c*50000:(c+1)*50000].tofile(f'out/citta{c}.bin')
print('scatole',R.nbytes, 'riempimento',np.mean(fill))
# --- tessere di dettaglio 2 km: u32 n edifici, poi per edificio: u8 anelli, u8 altezza*2, [u8 nvert] , poi vertici u16 (tutti in fondo)
NT=28; T=S/NT; tiles={}
for b in B:
    if b[4]<14 : continue
    r=b[0]; c=r[:-1].mean(0); tx=int((c[0]-X0)/T); ty=int((c[1]-Y0)/T)
    if not(0<=tx<NT and 0<=ty<NT): continue
    P=Polygon(r,[h for h in b[1] if len(h)>3]).buffer(0)
    if P.is_empty: continue
    if P.geom_type!='Polygon': P=max(P.geoms,key=lambda g:g.area)
    P=P.simplify(.55 if b[4]>60 else .9)
    if P.is_empty or P.geom_type!='Polygon': continue
    rings=[np.array(P.exterior.coords)[:-1]]+[np.array(h.coords)[:-1] for h in P.interiors if Polygon(h).area>12]
    if len(rings[0])<3 : continue
    if len(rings[0])>250: rings[0]=rings[0][::2]
    if Polygon(rings[0]).exterior.is_ccw is False: rings[0]=rings[0][::-1]
    rings[1:]=[ (h if not Polygon(h).exterior.is_ccw else h[::-1]) for h in rings[1:] if len(h)<250][:20]
    tiles.setdefault((tx,ty),[]).append((rings,b[2],b[4]))
tot=0;mx=[];cnt=np.zeros((NT,NT),int)
for (tx,ty),L in tiles.items():
    L.sort(key=lambda t:-t[2]*max(t[1],3)); h=bytearray(); V=[]
    for rings,H,a in L:
        h+=bytes([len(rings),int(np.clip(H*2,4,255))]+[len(r) for r in rings]); V+=[(r-[X0+tx*T,Y0+ty*T])/T*32768+16384 for r in rings]   # margine di mezza tessera
    V=np.vstack(V).clip(0,65535).astype('<u2'); 
    if len(h)%2: h+=b'\0'
    data=np.array([len(L),len(h),len(V)],'<u4').tobytes()+bytes(h)+V.tobytes(); open(f'out/t/{tx}_{ty}.bin','wb').write(data); tot+=len(data); mx.append((len(data)//1024,len(L),len(V),tx,ty)); cnt[ty,tx]=len(L)
print('tessere',len(tiles),'tot MB',tot/1e6,'max',sorted(mx)[-5:]); np.save('cnt.npy',cnt)
# --- GRA
W=[e for e in json.load(open('gra.json'))['elements'] if e['tags'].get('name')=='Grande Raccordo Anulare']
L=[LineString([((p['lon']-LON0)*KX,(p['lat']-LAT0)*KY) for p in e['geometry']]) for e in W]
M=linemerge(L); M=[M] if M.geom_type=='LineString' else list(M.geoms); M.sort(key=lambda l:-l.length); print('gra',[(round(l.length),l.is_ring) for l in M[:5]])
l=M[0]; K=720; P=np.array([l.interpolate(i/K,normalized=True).coords[0] for i in range(K)]); json.dump([[round(v) for v in p] for p in P],open('out/gra.json','w')); print(P[0],P[-1],np.hypot(*(P[0]-P[-1])))
# maschere separate in grigio
m=cv2.imread('out/mappa.png'); 
for i,nm,q,sz in ((2,'acqua',88,2048),(1,'verde',80,2048),(0,'densita',80,1024)):
    im=m[:,:,i]; im=cv2.resize(im,(sz,sz),interpolation=cv2.INTER_AREA) if sz!=2048 else im
    cv2.imwrite(f'out/{nm}.webp',cv2.merge([im,im,im]),[cv2.IMWRITE_WEBP_QUALITY,q]); print(nm,os.path.getsize(f'out/{nm}.webp')//1024,'KB')
os.remove('out/mappa.png'); os.remove('out/mappa.webp'); os.system('du -sh out; ls out')
