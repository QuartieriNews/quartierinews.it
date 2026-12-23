import json,re,time,urllib.parse,urllib.request
from shapely.geometry import shape,Point
from shapely.ops import unary_union
g=json.load(open('/home/claude/quartierinews/qn/gazetteer/gazetteer.json'))
N=[n for n in g['neighbourhoods'] if n['name_display']!='Other']
M={f['properties']['numero_rom']:shape(f['geometry']).buffer(.006) for f in json.load(open('mun.json'))['features']}
pos=json.load(open('pos1.json')); out={}
def okm(n,x,y):
    cs=[n['municipality_code']]+[c for c in re.split('[;,]',n['spans_municipalities'] or '') if c]
    return any(c in M and M[c].contains(Point(x,y)) for c in cs)
bad=[]
for n in N:
    h=pos.get(n['neighbourhood_id'])
    if h and okm(n,h[1],h[2]): out[n['neighbourhood_id']]=h
    elif h: bad.append(n['name_display'])
print('fuori municipio',bad)
todo=[n for n in N if n['neighbourhood_id'] not in out]
def q(s):
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(dict(q=s,format='jsonv2',limit=6,viewbox='12.2,42.15,12.87,41.64',bounded=1))
    r=urllib.request.Request(u,headers={'User-Agent':'QuartieriNews/1.0 (info@quartierinews.it)'})
    time.sleep(1.1)
    try: return json.load(urllib.request.urlopen(r,timeout=25))
    except Exception as e: print('ERR',s,e); return []
for n in todo:
    al=[a.strip() for a in re.split('[;,|]',n['aliases'] or '') if a.strip()][:1]
    for s in [n['name_display']+', Roma']+[a+', Roma' for a in al]:
        R=[r for r in q(s) if okm(n,float(r['lon']),float(r['lat']))]
        R.sort(key=lambda r:(r['category'] not in('place','boundary'), r['category'] not in('leisure','railway','landuse','natural','historic'), -r['importance']))
        if R:
            r=R[0]; out[n['neighbourhood_id']]=['nom:'+r['category']+'/'+r['type'],float(r['lon']),float(r['lat']),r['display_name'][:60]]; break
    else: print('NO',n['name_display'],n['publication_zone_id'],n['municipality_code'],flush=True)
    json.dump(out,open('pos2.json','w'))
print('FATTO',len(out))
