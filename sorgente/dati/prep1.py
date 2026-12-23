# edifici unici in metri locali + quota del terreno
import json,gzip,glob,numpy as np,pickle,math
LON0,LAT0=12.4823,41.8958   # piazza Venezia
KX=111320*math.cos(math.radians(LAT0)); KY=111132
seen=set(); B=[]
for f in glob.glob('ed/*.json.gz'):
    for x in json.load(gzip.open(f))['features']:
        if x['id'] in seen or not x['geometry']: continue
        seen.add(x['id']); p=x['properties']; h=p.get('un_vol_av') or 0; q=p.get('un_vol_qe') or 0
        for poly in x['geometry']['coordinates']:
            r=np.array([c[:2] for c in poly[0]],float); r=(r-[LON0,LAT0])*[KX,KY]
            holes=[(np.array([c[:2] for c in h_],float)-[LON0,LAT0])*[KX,KY] for h_ in poly[1:]]
            a=.5*abs(np.dot(r[:-1,0],r[1:,1])-np.dot(r[1:,0],r[:-1,1]))
            B.append((r.astype(np.float32),[h_.astype(np.float32) for h_ in holes],float(h),float(q),a))
print(len(seen),len(B)); pickle.dump(B,open('B.pkl','wb'),4)
A=np.array([b[4] for b in B]);H=np.array([b[2] for b in B]);Q=np.array([b[3] for b in B])
print('area pct',np.percentile(A,[1,5,10,25,50,75,90,99,100]).round(1));print('h pct',np.percentile(H,[0,1,5,25,50,75,95,99,99.9,100]).round(1));print('base pct',np.percentile(Q-H,[0,1,5,50,95,99,100]).round(1))
for t in (20,40,60,80,120): print(t,(A>t).sum())
