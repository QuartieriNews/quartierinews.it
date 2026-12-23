import base64,json,os,shutil,sys
A='/home/claude/roma/'; F='/home/claude/qn-comingsoon/fonts/node_modules/'; G='/home/claude/geo/out/'
b=lambda f: base64.b64encode(open(F+f,'rb').read()).decode(); r=lambda f: open(f,encoding='utf-8').read()
s=r(A+'src/pagina.html')
for k,v in {'__EARCUT__':r(A+'node_modules/earcut/dist/earcut.min.js'),'__MOTORE__':r(A+'src/motore.js'),'__DATI__':r(G+'quartieri.json'),'__PAGINA__':r(A+'src/pagina.js'),'__BEBAS__':b('@fontsource/bebas-neue/files/bebas-neue-latin-400-normal.woff2'),'__ISERIF__':b('@fontsource/instrument-serif/files/instrument-serif-latin-400-italic.woff2'),'__INTER__':b('@fontsource-variable/inter/files/inter-latin-wght-normal.woff2')}.items(): s=s.replace(k,v)
open(A+'sito/index.html','w',encoding='utf-8').write(s); print('index',len(s)//1024,'KB')
if '-d' in sys.argv:
    D=A+'sito/roma/'; an={f:open(D+f,'rb').read() for f in ('anteprima.jpg','sfondo.jpg') if os.path.exists(D+f)}
    shutil.rmtree(D,ignore_errors=True); shutil.copytree(G,D); os.remove(D+'quartieri.json')
    json.dump(sorted(f[:-4] for f in os.listdir(D+'t')),open(D+'tessere.json','w'),separators=(',',':'))
    for f,x in an.items(): open(D+f,'wb').write(x)
    os.system(f'du -sh {A}sito; ls {D}')

if '-a' in sys.argv:
    import struct,glob
    R=A+'arte/'; shutil.rmtree(R,ignore_errors=True); os.makedirs(R+'roma'); D=A+'sito/roma/'
    for f in os.listdir(D):
        if os.path.isfile(D+f): shutil.copy(D+f,R+'roma/'+f)
    righe={}
    for f in os.listdir(D+'t'): x,y=f[:-4].split('_'); righe.setdefault(int(y),[]).append((int(x),open(D+'t/'+f,'rb').read()))
    for y,l in righe.items():
        l.sort(); off=4+12*len(l); h=struct.pack('<I',len(l)); c=b''
        for x,d in l:
            pad=(-len(d))%4; h+=struct.pack('<3I',x,off+len(c),len(d)); c+=d+b'\0'*pad
        open(R+f'roma/r{y}.bin','wb').write(h+c)
    t=s0=open(A+'sito/index.html',encoding='utf-8').read()
    t=t.replace('<title>Quartieri News · Tutta Roma da vicino</title>','<title>Quartieri News · Tutta Roma da vicino</title>\n<meta name="claude:search" content="Pagina coming soon di Quartieri News: Roma in 3D con gli edifici veri della città, sotto la luce dell\'ora vera. Si scrive il nome di un quartiere e la vista ci vola dentro. Sotto, l\'elenco di tutti i quartieri per municipio.">').replace('<script>\nconst DATI=','<script>\nwindow.QN_RIGHE=1;\nconst DATI=')
    assert t!=s0 and 'QN_RIGHE=1' in t; open(R+'index.html','w',encoding='utf-8').write(t); os.system(f'du -sh {R}; ls -la {R}roma | awk \'{{print $5,$9}}\' | sort -n | tail -4; ls {R}roma | wc -l')
