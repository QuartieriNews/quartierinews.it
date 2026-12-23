"""Costruisce il sito dal disegno della tela: python3 costruisci.py -> ../pubblico e ../src/luoghi.json
Il disegno (tela/project/Homepage.dc.html) resta l'unica fonte: qui diventa HTML fermo piu' un piccolo script."""
import sys,json,re,os,hashlib,shutil,subprocess,html
sys.path.insert(0,'/home/claude/marchio')
from playwright.sync_api import sync_playwright
M='/home/claude/marchio/'; Q=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(Q,'../pubblico/'); SRC=os.path.join(Q,'../src/')
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'f'); os.makedirs(SRC,exist_ok=True)
s=open(M+'tela/project/Homepage.dc.html').read()
corpo=re.search(r'</helmet>(.*)</x-dc>',s,re.S)[1]; stile=re.search(r'<helmet>.*?<style>(.*?)</style>',s,re.S)[1]; logica=re.search(r'data-dc-script[^>]*>(.*?)</script>',s,re.S)[1]
VETRO=r"""(corpo,logica)=>{
class DCLogic{setState(){}}; const c=new (new Function('DCLogic',logica+';return Component')(DCLogic))(), V=c.renderVals();
const get=(s,p)=>p.trim().split('.').reduce((o,k)=>o==null?o:o[k],s), fill=(t,s)=>t.replace(/\{\{([^}]*)\}\}/g,(_,p)=>get(s,p)??'');
const T=document.createElement('template'); T.innerHTML=corpo; const B=[]; let k=0;
const lega=(e,a,t,l,out,i)=>{let b=B.find(b=>b.src===l.id+a&&b.t===t);if(!b){b={src:l.id+a,k:++k,a,t,l:l.nome||0,s:l.alias||0};B.push(b)}out.setAttribute('data-b',((out.getAttribute('data-b')||'')+' '+b.k).trim());if(l.nome)out.setAttribute('data-i',i)};
let id=0; const ids=new WeakMap(); const nid=n=>{if(!ids.has(n))ids.set(n,'n'+(++id)+':');return ids.get(n)};
const walk=(n,s,out,L,i)=>{
 if(n.nodeType===3){const t=n.data;if(!t.includes('{{')){out.append(t);return}let e=out;if(n.parentNode.childNodes.length>1||n.parentNode.localName?.startsWith('sc-')){e=document.createElement('span');out.append(e)}e.textContent=fill(t,s);lega(n,'testo',t,{...L,id:nid(n)},e,i);return}
 if(n.nodeType!==1)return; const t=n.localName;
 if(t==='sc-for'){const nome=n.getAttribute('list').slice(2,-2),al=n.getAttribute('as');get(s,nome).forEach((v,j)=>n.childNodes.forEach(q=>walk(q,{...s,[al]:v},out,{nome,alias:al},j)));return}
 if(t==='sc-if'){const p=n.getAttribute('value').slice(2,-2),e=document.createElement('div');e.className='se';e.setAttribute('data-se',p);if(!get(s,p))e.hidden=true;n.childNodes.forEach(q=>walk(q,s,e,L,i));out.append(e);return}
 const e=document.createElementNS(n.namespaceURI,n.localName);
 for(const a of n.attributes){const v=a.value;if(/^on[a-z]/i.test(a.name)){lega(n,'@'+a.name.slice(2).toLowerCase(),v.slice(2,-2),{...L,id:nid(n)},e,i)}else if(v.includes('{{')){e.setAttribute(a.name,fill(v,s));lega(n,a.name,v,{...L,id:nid(n)},e,i)}else e.setAttribute(a.name,v)}
 n.childNodes.forEach(q=>walk(q,s,e,L,i));out.append(e)};
const D=document.createElement('div');T.content.childNodes.forEach(n=>walk(n,V,D,{},0));
const nomi=[...c.Q.map(q=>[c.slug(q[0]),q[0],q[0],q[1]]),...c.Z.map(z=>[c.slug(z[0]),z[0],c.Q[z[1]][0],c.Q[z[1]][1]])];
return {h:D.innerHTML,B:B.map(({src,...b})=>b),nomi}}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(); g.set_content('<!doctype html><body>'); r=g.evaluate('([a,b])=>('+VETRO+')(a,b)',[corpo,logica]); b.close()
h=r['h']; luoghi={}
for sl,n,pag,m in r['nomi']: luoghi.setdefault(sl,[n,pag,m])
json.dump(luoghi,open(SRC+'luoghi.json','w'),ensure_ascii=False,separators=(',',':'))
def impronta(nome,dati):
    a,e=os.path.splitext(nome); f=f"{a}.{hashlib.sha256(dati).hexdigest()[:10]}{e}"; open(OUT+'f/'+f,'wb').write(dati); return '/f/'+f
N=M+'node_modules/'
FN={k:impronta(k+'.woff2',open(N+v,'rb').read()) for k,v in {'bebas':'@fontsource/bebas-neue/files/bebas-neue-latin-400-normal.woff2','serif':'@fontsource/instrument-serif/files/instrument-serif-latin-400-italic.woff2','inter':'@fontsource-variable/inter/files/inter-latin-wght-normal.woff2'}.items()}
from PIL import Image; import io
im=Image.open(M+'asset/puntini.webp').convert('RGBA').resize((720,450),Image.LANCZOS); bio=io.BytesIO(); im.save(bio,'WEBP',quality=30,alpha_quality=40,method=6); punt=impronta('puntini.webp',bio.getvalue()); print('puntini',len(bio.getvalue())//1024,'KB')
h=re.sub(r'<img src="/_blob/[^"]+"',f'<img src="{punt}" loading="lazy" decoding="async"',h)
h=h.replace('href="#privacy"','href="/privacy"').replace('© 2026 Quartieri News, Roma.','© 2026 Quartieri News, Roma. <a href="/privacy" style="color: inherit">Privacy</a>.')
# i nomi dei quartieri diventano link veri: quartierinews.it/ostia
def link(m):
    nome=html.unescape(m[3]); sl=next(k for k,v in luoghi.items() if v[0]==nome); return m[1]+f'href="/{sl}"'+m[2]+m[3]+'</a>'
h,nl=re.subn(r'(<a )href="#cima"([^>]*data-b="[^"]*"[^>]*data-i="\d+"[^>]*>)([^<]+)</a>',link,h); print('link ai quartieri',nl)
# trappola per i robot: un campo che le persone non vedono
h=h.replace('<div style="flex: 1 0 100%; display: flex; flex-wrap: wrap; align-items: center; gap: 10px 20px"><button type="submit"','<div class="sr" aria-hidden="true"><label>Non scrivere qui <input name="sito" tabindex="-1" autocomplete="off"></label></div><div style="flex: 1 0 100%; display: flex; flex-wrap: wrap; align-items: center; gap: 10px 20px"><button type="submit"'); assert 'name="sito"' in h
BASE=f"""@font-face{{font-family:'Bebas Neue';src:url({FN['bebas']}) format('woff2');font-display:swap}}@font-face{{font-family:'Instrument Serif';font-style:italic;src:url({FN['serif']}) format('woff2');font-display:swap}}@font-face{{font-family:'Inter';font-weight:100 900;src:url({FN['inter']}) format('woff2');font-display:swap}}
html{{-webkit-text-size-adjust:100%;scroll-behavior:smooth}}@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
.se{{display:contents}}.se[hidden]{{display:none}}input{{border-radius:0;-webkit-appearance:none;appearance:none}}button{{border-radius:0;-webkit-tap-highlight-color:transparent}}
:focus-visible{{outline:3px solid #1F6E9C;outline-offset:3px}}"""
app=open(Q+'/app.js').read().replace('/*LOGICA*/',logica).replace('/*LEGAMI*/[]',json.dumps(r['B'],ensure_ascii=False,separators=(',',':')))
open('/tmp/app.js','w').write(app)
mini=subprocess.run(['npx','esbuild','/tmp/app.js','--minify','--target=es2020','--charset=utf8'],cwd=Q+'/..',capture_output=True,text=True); assert mini.returncode==0,mini.stderr
js=impronta('app.js',mini.stdout.encode())
DESC='Le notizie, gli eventi e le storie di ogni quartiere di Roma, anche fuori dal Raccordo. Apriamo presto: lascia l’email e ti avvisiamo.'
def testa(tit,desc,extra='',css=''): return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{tit}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#F2C14E">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="alternate icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="{FN['bebas']}" as="font" type="font/woff2" crossorigin><link rel="preload" href="{FN['inter']}" as="font" type="font/woff2" crossorigin>
{extra}<style>{BASE}{css}</style>
</head>
"""
og=f"""<link rel="canonical" href="https://quartierinews.it/">
<meta property="og:type" content="website"><meta property="og:site_name" content="Quartieri News"><meta property="og:locale" content="it_IT"><meta property="og:url" content="https://quartierinews.it/">
<meta property="og:title" content="Di che quartiere sei?"><meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://quartierinews.it/anteprima.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Di che quartiere sei? Quartieri News apre presto."><meta name="twitter:card" content="summary_large_image">
"""
stile=stile.replace('x-dc *,','')+'input::placeholder{color:#555c66;opacity:1}'
open(OUT+'index.html','w').write(testa('Quartieri News · Di che quartiere sei?',DESC,og,stile)+f'<body>\n{h}\n<script src="{js}"></script>\n</body>\n</html>\n')
# ---- pagine piccole
sys.argv=['x']; os.chdir(M); from dati import riga,cap,INK,ORO,CR,BB,IS
LOGO='<a href="/" aria-label="Quartieri News, torna alla prima pagina" style="display:inline-block">'+riga(INK,36)+'</a>'
CSS=f"""body{{margin:0;background:{CR};color:{INK};font:400 18px/1.6 Inter,sans-serif}}main{{max-width:680px;margin:0 auto;padding:24px 20px 64px}}h1{{{BB};font-size:clamp(60px,15vw,112px);line-height:.9;margin:36px 0 18px}}h2{{font-size:19px;margin:30px 0 6px}}p{{margin:0 0 14px}}a{{color:{INK}}}.i{{{IS};font-size:clamp(34px,8vw,54px);line-height:1.05;margin:0 0 22px}}.b{{display:inline-block;background:{INK};color:{CR};padding:16px 24px;font-weight:600;text-decoration:none}}.o{{background:{ORO};min-height:100vh}}"""
def pagina(f,tit,corpo,oro=False): open(OUT+f,'w').write(testa(tit+' · Quartieri News',tit,'<meta name="robots" content="noindex">\n',CSS)+f'<body{" class=o" if oro else ""}>\n<main>{LOGO}\n{corpo}\n</main>\n</body>\n</html>\n')
pagina('404.html','Strada chiusa','<h1>Strada chiusa</h1><p class="i">Si torna indietro.</p><p>Questa pagina non c’è, o non c’è ancora.</p><p><a class="b" href="/">Torna su Roma</a></p>',True)
pagina('fatto.html','Fatto','<h1>Fatto</h1><p class="i">Ti citofoniamo noi.</p><p>Ti scriviamo una volta sola, il giorno che apriamo.</p><p><a class="b" href="/">Torna alla pagina</a></p>',True)
pagina('privacy.html','Privacy',open(Q+'/privacy.html').read())
shutil.copy(Q+'/anteprima.jpg',OUT+'anteprima.jpg')
for f in ('favicon.ico','favicon.svg','apple-touch-icon.png'): shutil.copy(M+'consegna/Quartieri News - loghi/4 Icone/'+f,OUT+f)
open(OUT+'robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://quartierinews.it/sitemap.txt\n'); open(OUT+'sitemap.txt','w').write('\n'.join(['https://quartierinews.it/']+[f'https://quartierinews.it/{k}' for k,v in luoghi.items() if v[0]==v[1]])+'\n')
CSP="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'"
open(OUT+'_headers','w').write(f"/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  Content-Security-Policy: {CSP}\n/f/*\n  Cache-Control: public, max-age=31536000, immutable\nhttps://quartierinews.riccardobenvenuti.workers.dev/*\n  X-Robots-Tag: noindex\n")
print('pagina',os.path.getsize(OUT+'index.html')//1024,'KB','script',os.path.getsize(OUT+js[1:])//1024,'KB','luoghi',len(luoghi),'legami',len(r['B']))
