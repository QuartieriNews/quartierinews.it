"""L'immagine che si vede quando il link viene condiviso: 1200 x 630"""
import sys,os,base64; sys.path.insert(0,'/home/claude/marchio'); O=os.path.dirname(os.path.abspath(__file__)); os.chdir('/home/claude/marchio')
from dati import *; from guarda import CSS
from playwright.sync_api import sync_playwright
pt=''.join(f'<circle cx="{p[2]}" cy="{p[3]}" r="2.5" fill="{ORO if SU[p[0]] else INK}"/>' for p in P)
h=f'''{CSS}<body style="margin:0"><div style="width:1200px;height:630px;background:{ORO};color:{INK};position:relative;overflow:hidden"><svg style="position:absolute;right:20px;top:-20px" width="560" height="669" viewBox="-190 -218 360 430">{q(INK)}{pt}</svg>
<div style="position:absolute;left:64px;top:52px">{riga(INK,54)}</div><div style="position:absolute;left:60px;top:158px;{BB};font-size:150px;line-height:.87">Di che<br>quartiere<br>sei?</div><div style="position:absolute;left:64px;bottom:34px;{IS};font-size:44px">Apriamo presto.</div></div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':1200,'height':630}); g.set_content(h); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300); g.screenshot(path=O+'/anteprima.jpg',type='jpeg',quality=86); b.close()
