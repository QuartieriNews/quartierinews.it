"""Anteprima locale: python3 guarda.py Nome [larghezza] -> /tmp/v/Nome.png (mini-interprete di sc-for, sc-if e {{buchi}})"""
import sys,re,os,base64
from playwright.sync_api import sync_playwright
R='/home/claude/marchio/tela/project/'; os.makedirs('/tmp/v',exist_ok=True)
N='/home/claude/marchio/node_modules/'
f=lambda p:'data:font/woff2;base64,'+base64.b64encode(open(N+p,'rb').read()).decode()
CSS=f"""<style>@font-face{{font-family:'Bebas Neue';src:url({f('@fontsource/bebas-neue/files/bebas-neue-latin-400-normal.woff2')})}}
@font-face{{font-family:'Instrument Serif';font-style:italic;src:url({f('@fontsource/instrument-serif/files/instrument-serif-latin-400-italic.woff2')})}}
@font-face{{font-family:'Oswald';font-weight:700;src:url({f('@fontsource/oswald/files/oswald-latin-700-normal.woff2')})}}
@font-face{{font-family:'Inter';font-weight:100 900;src:url({f('@fontsource-variable/inter/files/inter-latin-wght-normal.woff2')})}}</style>"""
SHIM=r"""
class DCLogic{constructor(p){this.props=p||{};this.state=this.state||{}}setState(s,cb){this.state={...this.state,...(typeof s==='function'?s(this.state):s)};window.__draw();cb&&cb()}forceUpdate(){window.__draw()}}
window.__boot=()=>{const x=document.querySelector('x-dc');const h=x.querySelector('helmet');if(h){[...h.childNodes].forEach(n=>document.head.append(n));h.remove()}
const tpl=x.cloneNode(true);const src=document.querySelector('script[data-dc-script]').textContent;const C=new Function('DCLogic',src+';return Component')(DCLogic);const c=new C({});window.__c=c;
const get=(s,p)=>{p=p.trim();if(p==='true')return true;if(p==='false')return false;return p.split('.').reduce((o,k)=>o==null?o:o[k],s)};
const fill=(t,s)=>{const m=t.match(/^\{\{([^}]*)\}\}$/);if(m)return get(s,m[1]);return t.replace(/\{\{([^}]*)\}\}/g,(_,p)=>get(s,p)??'')};
const walk=(n,s,out)=>{if(n.nodeType===3){out.append(document.createTextNode(String(fill(n.data,s)??'')));return}if(n.nodeType!==1)return;const t=n.localName;
if(t==='sc-for'){(get(s,n.getAttribute('list').slice(2,-2))||[]).forEach((v,i)=>{const s2={...s,[n.getAttribute('as')]:v,$index:i};n.childNodes.forEach(k=>walk(k,s2,out))});return}
if(t==='sc-if'){if(get(s,n.getAttribute('value').slice(2,-2)))n.childNodes.forEach(k=>walk(k,s,out));return}
const e=document.createElementNS(n.namespaceURI,n.localName);for(const a of n.attributes){const v=fill(a.value,s);if(/^on[a-z]/i.test(a.name)){if(typeof v==='function'){const ev=a.name.slice(2).toLowerCase();e.addEventListener(ev==='change'?'input':ev,v)}else if(a.value.includes('{{'))console.error('handler assente',a.value)}else if(v===false||v==null){if(v==null)console.error('buco vuoto',a.name,a.value)}else if(a.name==='value'&&'value'in e){e.setAttribute('value',v);e.value=v}else e.setAttribute(a.name,v===true?'':v)}
n.childNodes.forEach(k=>walk(k,s,e));out.append(e)};
window.__draw=()=>{const f=document.createElement('div');tpl.childNodes.forEach(k=>walk(k,c.renderVals(),f));x.replaceChildren(...f.childNodes)};__draw();c.componentDidMount&&c.componentDidMount()};
"""
def pagina(n):
    s=open(R+n+'.dc.html').read(); s=s.replace('<script src="./support.js"></script>',CSS+'<style>x-dc{display:block}</style><script>'+SHIM+'</script>'); s=re.sub(r'<link rel="stylesheet"[^>]*>','',s)
    BLOB='data:image/webp;base64,'+base64.b64encode(open('/home/claude/marchio/asset/puntini.webp','rb').read()).decode(); s=s.replace('/_blob/2d3dfce4f53a8858660f4ee789519ecc',BLOB)
    return s.replace('</body>','<script>__boot()</script></body>')
if __name__=='__main__':
    n=sys.argv[1]; m=re.search(r'"width":(\d+),"height":(\d+)',open(R+n+'.dc.html').read()); w=int(sys.argv[2]) if len(sys.argv)>2 else int(m[1]); h=int(m[2]); js=sys.argv[3] if len(sys.argv)>3 else ''
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':w,'height':h}); g.on('console',lambda m:print('·',m.text)); g.on('pageerror',lambda e:print('ERR',e)); g.set_content(pagina(n)); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
        if js: g.evaluate(js); g.wait_for_timeout(500)
        H=g.evaluate('document.documentElement.scrollHeight'); W=g.evaluate('document.documentElement.scrollWidth'); print(n,'contenuto',W,'x',H,'tavola',w,'x',h)
        print(g.evaluate("""()=>{const r=[];document.querySelectorAll('x-dc *').forEach(e=>{if(e.closest('svg'))return;const b=e.getBoundingClientRect();if(b.right>innerWidth+1&&b.width)r.push(e.localName+':'+(e.textContent||'').trim().slice(0,30)+' →'+Math.round(b.right));if(e.scrollWidth>e.clientWidth+2&&e.clientWidth&&getComputedStyle(e).overflow!=='visible')r.push('tagliato '+(e.textContent||'').trim().slice(0,30))});return r.slice(0,12)}"""))
        g.screenshot(path=f'/tmp/v/{n}.png',full_page=True); b.close()
