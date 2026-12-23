import subprocess,os,time,sys,json,gzip
B='https://geoportale.comune.roma.it/geoserver/ows?service=WFS&version=1.0.0&request=GetFeature&srsName=EPSG:4326&typeName=DIPPC:100_Edifici_Volumi_2020&outputFormat=application/json&propertyName=geometry,un_vol_av,un_vol_qe&BBOX='
x0,y0,x1,y1=12.217,41.650,12.846,42.135; s=.035
t=time.time(); nx=int((x1-x0)/s)+1; ny=int((y1-y0)/s)+1
def get(a,b,c,d,name):
    f=f'ed/{name}.json.gz'
    if os.path.exists(f): return
    for k in range(3):
        r=subprocess.run(['curl','-sS','-m','150','--compressed','-A','QuartieriNews/1.0 (info@quartierinews.it)',B+f'{a:.4f},{b:.4f},{c:.4f},{d:.4f},EPSG:4326','-o',f+'.p','-w','%{http_code}'],capture_output=True,text=True)
        raw=open(f+'.p','rb').read() if os.path.exists(f+'.p') else b''
        try: dd=json.loads(gzip.decompress(raw) if raw[:2]==b'\x1f\x8b' else raw)
        except Exception as e: print('ERR',name,r.stdout,r.stderr[:80],raw[:100]);time.sleep(4);continue
        gzip.open(f,'wt',compresslevel=3).write(json.dumps(dd)); os.remove(f+'.p')
        print(name,len(dd['features']),dd.get('totalFeatures'),round(time.time()-t),flush=True); time.sleep(.4); return
for j in range(ny):
    for i in range(nx): get(x0+i*s,y0+j*s,x0+(i+1)*s,y0+(j+1)*s,f'{i}_{j}')
print('FATTO')
