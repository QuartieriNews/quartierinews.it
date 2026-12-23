import json,re,math,numpy as np,cv2,os
g=json.load(open('/home/claude/quartierinews/qn/gazetteer/gazetteer.json')); N=[n for n in g['neighbourhoods'] if n['name_display']!='Other']; P=[p for p in g['publication_zones'] if p['is_page']]
pos=json.load(open('pos3.json')); LON0,LAT0=12.4823,41.8958; KX=111320*math.cos(math.radians(LAT0)); KY=111132
# coordinate messe a mano dove la ricerca non risponde o e' imprecisa
H={'Vigna Clara':(12.4635,41.9455),'Colli Albani':(12.5215,41.8690),'Monteverde Vecchio':(12.4605,41.8800),'Ostia Nord':(12.2680,41.7385),'Ostia Sud':(12.2990,41.7225),'Ostia':(12.2790,41.7320),'Villa Bonelli':(12.4550,41.8565),'Collina Fleming':(12.4700,41.9435),'Grotta Perfetta':(12.5040,41.8470),'Prati Fiscali':(12.5160,41.9480),'Pisana':(12.4080,41.8640),'Casal Brunori':(12.4480,41.7960),'Colle di Mezzo':(12.4950,41.8190),'Pineta Sacchetti':(12.4260,41.9160),'Vigna Pia':(12.4590,41.8610)}
def loc(lo,la): return ((lo-LON0)*KX,(la-LAT0)*KY)
XY={}
for n in N:
    nm=n['name_display']; i=n['neighbourhood_id']
    if nm in H: XY[i]=loc(*H[nm])
    elif i in pos: XY[i]=loc(*pos[i][1:3])
json.dump(XY,open('xy.json','w'))
from collections import defaultdict
by=defaultdict(list)
for n in N: by[n['publication_zone_id']].append(n)
print('senza posizione',len([n for n in N if n['neighbourhood_id'] not in XY]))
for p in P:
    same=[n for n in by[p['publication_zone_id']] if n['neighbourhood_id'] in XY and n['name_display'].split(' - ')[0].lower()==p['name_display'].lower()]
    pts=[XY[n['neighbourhood_id']] for n in by[p['publication_zone_id']] if n['neighbourhood_id'] in XY]
    c=np.median(np.array(pts),0) if pts else None
    a=XY[same[0]['neighbourhood_id']] if same else None
    print(p['primary_municipality'],p['name_display'],'esatto' if same else 'MEDIA', [round(v/1000,1) for v in (a if a else c)] if pts else None, 'scarto max km',round(max(np.hypot(*(np.array(pts)-(a if a else c)).T))/1000,1) if pts else '')
print('-----')
HP={'aurelio':(12.4290,41.8985),'laurentino':(12.4830,41.8090),'magliana':(12.4420,41.8470),'appia-antica':(12.5170,41.8570),'cassia':(12.4440,41.9620),'fidene-settebagni':(12.5200,41.9690),'la-giustiniana':(12.4050,41.9900),'monte-mario':(12.4260,41.9390),'montesacro':(12.5330,41.9430),'portuense':(12.4580,41.8640),'prenestino':(12.5440,41.8930),'roma-nord':(12.4670,41.9365),'centro-storico':(12.4745,41.8990),'torrino':(12.4440,41.8170),'ostia':(12.2790,41.7320),'vigna-clara':(12.4635,41.9455)}
LIM={'castel-di-leva':8,'la-storta':6.5,'pisana':6.5,'la-giustiniana':6.3,'cesano':6,'settecamini':5,'ostia':7,'appia-antica':6,'ponte-galeria':6}
den=cv2.imread('out/densita.webp',0).astype(float); den=cv2.GaussianBlur(den,(0,0),2.2); D=den.shape[0]; S=56000;X0=-24000;Y0=-28000
def snap(x,y,r):
    px=S/D; best=None; i0,j0=(x-X0)/px,(S-(y-Y0))/px; R=int(r/px)+1
    for j in range(int(j0)-R,int(j0)+R+1):
        for i in range(int(i0)-R,int(i0)+R+1):
            d=math.hypot(i-i0,j-j0)*px
            if d<=r and 0<=i<D and 0<=j<D:
                v=den[j,i]*(1-.45*d/r)
                if best is None or v>best[0]: best=(v,(i+.5)*px+X0,S-(j+.5)*px+Y0)
    return best[1],best[2]
out=[];drop=[]
for p in P:
    pid=p['publication_zone_id']; ns=by[pid]
    same=[n for n in ns if n['neighbourhood_id'] in XY and n['name_display'].split(' - ')[0].lower()==p['name_display'].lower()]
    if pid in HP: c=loc(*HP[pid])
    elif same: c=XY[same[0]['neighbourhood_id']]
    else: c=tuple(np.median(np.array([XY[n['neighbourhood_id']] for n in ns if n['neighbourhood_id'] in XY]),0))
    c=snap(*c,420); sub=[]
    for n in sorted(ns,key=lambda n:n['name_display']):
        nm=n['name_display'].split(' - ')[0].strip(); nm={'Eur':'EUR','Monte Sacro':'Monte Sacro','Appio San Giovanni':'Appio'}.get(nm,nm); nm=re.sub(r' \((Prenestino|Pisana)\)','',nm)
        if nm.lower().replace(' ','')==p['name_display'].lower().replace(' ',''): continue
        q=XY.get(n['neighbourhood_id'])
        if q and math.hypot(q[0]-c[0],q[1]-c[1])>LIM.get(pid,5.0)*1000: drop.append((nm,p['name_display'],round(math.hypot(q[0]-c[0],q[1]-c[1])/1000,1))); q=None
        if q: q=snap(*q,230); sub.append([nm,round(q[0]),round(q[1])])
        else: sub.append([nm])
    out.append([pid,p['name_display'],p['primary_municipality'],round(c[0]),round(c[1]),sub])
agro=[]
for n in by['agro-romano']:
    if n['neighbourhood_id'] in XY: q=snap(*XY[n['neighbourhood_id']],230); agro.append([n['name_display'],n['municipality_code'],round(q[0]),round(q[1])])
json.dump({'p':out,'agro':agro},open('out/quartieri.json','w'),ensure_ascii=False,separators=(',',':'))
print('scartati',drop); print(len(out),sum(len(o[5]) for o in out),len(agro),os.path.getsize('out/quartieri.json')); print([a[0] for a in agro])
