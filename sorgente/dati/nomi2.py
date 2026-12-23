import json,re,time,urllib.parse,urllib.request
src=open('nomi.py').read().split("todo=")[0]; exec(src.replace("pos=json.load(open('pos1.json')); out={}","pos=json.load(open('pos1.json')); out={}"))
out=json.load(open('pos2.json')); err=0
def q(s):
    global err
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(dict(q=s,format='jsonv2',limit=8,viewbox='12.2,42.15,12.87,41.64',bounded=1))
    time.sleep(2.5)
    try: r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'QuartieriNews/1.0 (info@quartierinews.it)'}),timeout=25)); err=0; return r
    except Exception as e: err+=1; print('ERR',s,e,flush=True); return []
for n in N:
    i=n['neighbourhood_id']
    if i in out: continue
    if err>=4: print('mi fermo: troppi rifiuti'); break
    nm=n['name_display'].split(' - ')[0]
    for s in [nm+', Roma','Via '+nm+', Roma']:
        R=[r for r in q(s) if okm(n,float(r['lon']),float(r['lat']))]
        R.sort(key=lambda r:(r['category'] not in('place','boundary'), r['category'] not in('leisure','railway','landuse','natural','historic'), -r['importance']))
        if R:
            r=R[0]; out[i]=['nom:'+r['category']+'/'+r['type'],float(r['lon']),float(r['lat']),r['display_name'][:60]]; print('OK',n['name_display'],'<-',r['display_name'][:70],flush=True); break
    else: print('NO',n['name_display'],flush=True)
    json.dump(out,open('pos3.json','w'))
print('FATTO',len(out))
