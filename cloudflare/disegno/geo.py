import json,math,numpy as np
LON0,LAT0=12.4823,41.8958; KX=111320*math.cos(math.radians(LAT0)); KY=111132
P=[]
for f in ('nom.json','nom2.json'):
    for x in json.load(open(f)):
        if 'Colombo' in x['display_name'] and x['geojson']['type']=='LineString':
            P+=[((lo-LON0)*KX,(la-LAT0)*KY) for lo,la in x['geojson']['coordinates']]
P=np.array(P); d=np.array([-.62,-.785]); d/=np.hypot(*d); s=P@d
o=np.argsort(s); P=P[o]; s=s[o]
B=[]; 
for a in np.arange(s.min(),s.max()+300,300):
    m=(s>=a)&(s<a+300)
    if m.any(): B.append(P[m].mean(0))
B=np.array(B); print(len(P),'punti',len(B),'nodi'); print((B/1000).round(2).tolist())
G=np.array(json.load(open('/home/claude/quartierinews/quartierinews.it/roma/gra.json')) if False else json.load(open('/home/claude/quartierinews/quartierinews.it/roma/gra.json')),float)
c=G.mean(0); r=np.hypot(*(G-c).T); 
A=np.c_[2*G,np.ones(len(G))]; sol=np.linalg.lstsq(A,(G**2).sum(1),rcond=None)[0]; cc=sol[:2]; R=math.sqrt(sol[2]+cc@cc); rr=np.hypot(*(G-cc).T)
print('GRA centro',cc.round(),'raggio',round(R),'min/max',rr.min().round(),rr.max().round(), 'chiuso',np.hypot(*(G[0]-G[-1])))
v,_,_,_=np.linalg.lstsq(np.c_[B[:,0],np.ones(len(B))],B[:,1],rcond=None); print('pendenza Colombo',v, 'angolo',math.degrees(math.atan(v[0])))
json.dump({'gra':G.tolist(),'colombo':B.tolist(),'c':cc.tolist(),'R':R},open('geo.json','w'))
