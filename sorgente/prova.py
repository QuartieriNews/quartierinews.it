import asyncio,sys,json,time
from playwright.async_api import async_playwright
# uso: prova.py nome larg alt dpr luogo minuti [yaw] [d] [p]
async def main(casi):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-gl=angle'])
        for c in casi:
            pg=await b.new_page(viewport={'width':c['w'],'height':c['h']},device_scale_factor=c.get('dpr',1))
            err=[]; pg.on('pageerror',lambda e: err.append(str(e)[:600])); pg.on('console',lambda m: err.append(m.text[:600]) if m.type in('error','warning') else None)
            t=time.time(); await pg.goto('http://localhost:8123/index.html'+c.get('hash',''))
            try: await pg.wait_for_function('window.qn&&qn.R&&qn.R.pronta',timeout=60000)
            except Exception as e: print('NON PRONTA',err); await pg.screenshot(path=c['n']); continue
            await pg.wait_for_timeout(c.get('att',400))
            r=await pg.evaluate('''async c=>{qn.ferma();await new Promise(r=>setTimeout(r,300));const R=qn.R;R.ferma();if(c.min!=null)R.minuti=c.min;
              if(c.l){const l=qn.per[c.l];qn.vai(c.l);await R.prepara(l.x,l.y);await new Promise(r=>setTimeout(r,1500));R.ferma();Object.assign(R.cam,{x:l.x,y:l.y,...R.VIC()});if(c.yaw!=null)R.cam.yaw=c.yaw}else{Object.assign(R.cam,R.LONT());if(c.yaw!=null)R.cam.yaw=c.yaw}
              if(c.d)R.cam.d=c.d;if(c.p)R.cam.p=c.p;R.orologio(30);const t=performance.now();for(let i=0;i<(c.passi||4);i++)qn.passo(.9);const g=R.gl;g.finish();for(let i=0;i<13;i++)0;if(c.min!=null){document.getElementById('minuti').value=c.min;document.getElementById('minuti').dispatchEvent(new Event('input'))}for(let i=0;i<12;i++)qn.passo(i?.001:.02);qn.sorgi();await new Promise(r=>setTimeout(r,3800));
              return {ms:Math.round(performance.now()-t),or:R.V.oriz,e:R.V.e,d:R.V.d,al:R.V.al,tess:[...R.tess.values()].filter(t=>t.vM).map(t=>[t.edifici,t.nM,t.nT/3|0,t.nP]),err:R.gl.getError()}}''',c)
            await pg.screenshot(path=c['n'],type='png',full_page=c.get('full',False)); print(c['n'],round(time.time()-t,1),'s',json.dumps(r),err[:3]); await pg.close()
        await b.close()
asyncio.run(main(json.loads(sys.argv[1])))
