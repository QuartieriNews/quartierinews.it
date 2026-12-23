import sys,json
from playwright.sync_api import sync_playwright
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8787'; VERA=len(sys.argv)>2
IG='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/22F76 Instagram 390.0.0.28.85 (iPhone15,2; iOS 18_5; it_IT; scale=3.00; 1179x2556)'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--ignore-certificate-errors'] if U.startswith('http://') else ['--no-sandbox'])
    def apri(w,h,via='/',tel=True,**k):
        x=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if tel else 1,is_mobile=tel,has_touch=tel,user_agent=IG if tel else None,locale='it-IT',**k); g=x.new_page(); g.er=[]
        g.on('pageerror',lambda e:g.er.append('ERR '+str(e))); g.on('console',lambda m:g.er.append(m.text) if m.type=='error' else None); g.on('requestfailed',lambda r:g.er.append('KO '+r.url)); g.goto(U+via); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500); return g
    for w,h in((390,660),(375,560),(360,560),(320,480),(430,740)):
        for v in('/','/ostia','/pigneto-torpignattara','/tor-bella-monaca'):
            g=apri(w,h,v); r=g.evaluate("""()=>{const q=s=>document.querySelector(s).getBoundingClientRect();return {email:Math.round(q('#email').bottom),pulsante:Math.round(q('.invio').bottom),largo:document.documentElement.scrollWidth}}""")
            print(f'{w}x{h} {v:24s} email {r["email"]:4d} pulsante {r["pulsante"]:4d} {"IN VISTA" if r["pulsante"]<=h else "sotto"} larghezza {r["largo"]} {g.er}')
            if w==390: g.screenshot(path=f'/tmp/v/s{v.strip("/") or "home"}.png')
            g.context.close()
    g=apri(390,660,'/'); g.locator('.invio').tap(); g.wait_for_timeout(200); print('vuoto →',g.locator('.avviso').inner_text())
    g.locator('#email').fill('mario'); g.locator('.invio').tap(); g.wait_for_timeout(200); print('sbagliata →',g.locator('.avviso').inner_text())
    if VERA or U.startswith('http://'):
        g=apri(390,660,'/ostia?da=prova'); g.locator('#email').fill('prova.sito@esempio.it'); g.screenshot(path='/tmp/v/s_pieno.png'); g.locator('.invio').tap(); g.wait_for_selector('text=Ti citofoniamo noi',timeout=15000); g.wait_for_timeout(400); print('iscritto →',g.locator('#cima').inner_text()[:220].replace('\n',' | ')); g.screenshot(path='/tmp/v/s_fatto.png'); print(g.er)
    g=apri(390,660,'/'); g.locator('button[aria-label="Prati"]').scroll_into_view_if_needed(); g.locator('button[aria-label="Prati"]').tap(force=True); g.wait_for_timeout(300); print('puntino →',g.url,g.title(),g.evaluate('scrollY'),g.locator('#quartiere').input_value())
    g.locator('#quartiere').fill('Trullo'); g.wait_for_timeout(200); print('scritto Trullo →',g.locator('h1:visible').inner_text().replace('\n',' '),'|',g.locator('.intro').inner_text()); g.get_by_role('button',name='Tutta Roma').tap(); g.wait_for_timeout(200); print(g.url,g.locator('h1:visible').inner_text().replace('\n',' '))
    g.get_by_role('button',name='Metti in ordine').tap(); g.get_by_role('button',name='OSTIA',exact=True).tap(); g.wait_for_timeout(1500); print(g.locator('#perche p[role=status]').inner_text(),'|',g.locator('#storia p[role=status]').inner_text(),g.er)
    g.evaluate('scrollTo(0,0)'); g.screenshot(path='/tmp/v/s_tutto.png',full_page=True)
    g=apri(1440,900,'/',False); g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(500); g.screenshot(path='/tmp/v/s_largo.png',full_page=True); print('computer',g.evaluate('[document.documentElement.scrollWidth,document.documentElement.scrollHeight]'),g.er)
    b.close()
