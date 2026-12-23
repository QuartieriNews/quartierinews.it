import re,sys
from guarda import pagina
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w in (1440,1920,1024,768,390,360):
        g=b.new_page(viewport={'width':w,'height':900}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.on('console',lambda m:er.append(m.text) if m.type=='error' else None); g.set_content(pagina('Homepage')); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300)
        print(w,'altezza',g.evaluate('document.documentElement.scrollHeight'),'larghezza',g.evaluate('document.documentElement.scrollWidth'),er[:3])
        if w in(1440,390): print('  confini',g.evaluate("[...document.querySelectorAll('x-dc section,x-dc footer')].map(s=>[s.id||s.tagName,Math.round(s.getBoundingClientRect().bottom+scrollY)])"))
        if w in(1920,768,1024): g.screenshot(path=f'/tmp/v/w{w}.png',full_page=True)
        g.close()
    g=b.new_page(viewport={'width':1440,'height':900}); g.set_content(pagina('Homepage')); g.wait_for_timeout(300)
    T=lambda: g.evaluate("[...document.querySelectorAll('#cima h1,#cima p')].map(e=>e.textContent.trim()).filter(Boolean).slice(0,4)")
    def prova(e,q):
        g.evaluate("window.__c.setState({i:-1,zona:'',testo:'',email:'',avviso:'',fatto:false})")
        if q: g.locator('#quartiere').fill(q)
        if e: g.locator('#email').fill(e)
        g.locator('form button[type=submit]').click(); print((e,q),'→',T())
    prova('',''); prova('mario','Ostia'); prova('mario@esempio.it',''); prova('mario@esempio.it','Trullo'); prova('mario@esempio.it','torpigna'); prova('mario@esempio.it','Milano'); prova('mario@esempio.it','Acilia Nord')
    g.evaluate("window.__c.setState({i:-1,zona:'',testo:'',email:'',avviso:'',fatto:false})"); g.locator('button[aria-label="Acilia"]').click(force=True); print('puntino',T(), g.locator('#quartiere').input_value())
    for n in ('ROMA','OSTIA','ACILIA'): g.get_by_role('button',name=n,exact=True).click(); print(n, g.locator('#storia p[role=status]').inner_text())
    g.get_by_role('button',name='Metti in ordine').click(); print(g.locator('#perche p[role=status]').inner_text())
    b.close()
