import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-gl=angle'])
        pg=await b.new_page(viewport={'width':1200,'height':630},device_scale_factor=1)
        await pg.goto('http://localhost:8123/index.html'); await pg.wait_for_function('window.qn&&qn.R&&qn.R.pronta',timeout=60000); await pg.wait_for_timeout(1500)
        await pg.evaluate('''async()=>{qn.ferma();const R=qn.R;R.ferma();R.minuti=600;const l=qn.per['trastevere'];await R.prepara(l.x,l.y);
          document.querySelectorAll('#basso,#ora,#targhe,#attesa').forEach(e=>e.style.display='none');document.querySelector('.marca span').textContent='Il giornale di ogni quartiere di Roma. Apre presto.';
          Object.assign(R.cam,{...R.LONT(),d:20,x:-3.4,y:-3.6});R.orologio(30);for(let i=0;i<4;i++)qn.passo(.5);for(let i=0;i<10;i++)qn.passo(.001);qn.sorgi();await new Promise(r=>setTimeout(r,2500))}''')
        await pg.screenshot(path='sito/roma/anteprima.jpg',type='jpeg',quality=84)
        pg=await b.new_page(viewport={'width':1500,'height':1000},device_scale_factor=1)
        await pg.goto('http://localhost:8123/index.html'); await pg.wait_for_function('window.qn&&qn.R&&qn.R.pronta',timeout=60000); await pg.wait_for_timeout(1500)
        await pg.evaluate('''async()=>{qn.ferma();const R=qn.R;R.ferma();R.minuti=600;document.querySelectorAll('#basso,#alto,#targhe,#attesa,#nome').forEach(e=>e.style.display='none');Object.assign(R.cam,R.LONT());R.orologio(30);for(let i=0;i<4;i++)qn.passo(.5);for(let i=0;i<10;i++)qn.passo(.001)}''')
        await pg.screenshot(path='sito/roma/sfondo.jpg',type='jpeg',quality=76); await b.close()
asyncio.run(main())
